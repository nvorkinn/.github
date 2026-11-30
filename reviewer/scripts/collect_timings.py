#!/usr/bin/env python3
"""Collect GitHub Actions timing data for the Estate Reviewer.

Facts first, agent second: this script measures, the agent only reads the
result. For every repo in repos.yml it writes ``<out-dir>/<repo-name>.json``
holding the workflow runs created in the last ``timings.retention_days`` days,
with job and step timings for the most recent
``timings.job_detail_runs_per_workflow`` completed runs of each workflow.

The collection is incremental: the existing file is loaded, only runs that are
new (or were not completed last time) are fetched, jobs are fetched only for
runs that lack them, and expired runs are dropped. Output is deterministic
(sorted runs, fixed key order) so nightly commits produce small diffs.

Usage:
    collect_timings.py --config reviewer/config.yml --repos reviewer/repos.yml \
        --out-dir <state-dir>/timings [--repo nvorkinn/x]

The token is read from GH_TOKEN or GITHUB_TOKEN. Dependencies: stdlib + PyYAML.
"""

from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

import yaml

API_ROOT = "https://api.github.com"
PER_PAGE = 100
# When listing runs incrementally, re-read this far back past the newest run we
# already have, to catch runs created just before the last collection finished.
INCREMENTAL_OVERLAP = timedelta(hours=1)


# --------------------------------------------------------------------------
# API layer (injected in tests)
# --------------------------------------------------------------------------

class GitHubAPI:
    """Minimal GitHub REST client: GET JSON, count calls, respect rate limits."""

    def __init__(self, token, root=API_ROOT, sleep=time.sleep, max_retries=5,
                 min_remaining=50, max_wait_s=900):
        self.token = token
        self.root = root
        self.sleep = sleep
        self.max_retries = max_retries
        self.min_remaining = min_remaining
        self.max_wait_s = max_wait_s
        self.calls = 0

    def get(self, path, params=None):
        url = f"{self.root}/{path.lstrip('/')}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "estate-reviewer-collect-timings",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        for attempt in range(self.max_retries + 1):
            self.calls += 1
            req = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    body = json.load(resp)
                    self._pace(resp.headers)
                    return body
            except urllib.error.HTTPError as err:
                wait = self._retry_wait(err, attempt)
                if wait is None:
                    raise
                log(f"  HTTP {err.code} on {path}; waiting {wait:.0f}s")
                self.sleep(wait)
            except (urllib.error.URLError, TimeoutError) as err:
                if attempt >= self.max_retries:
                    raise
                log(f"  network error on {path} ({err}); retrying")
                self.sleep(2 ** attempt)
        raise RuntimeError(f"giving up on {path}")

    def _pace(self, headers):
        """Sleep until reset when the primary rate limit is nearly spent."""
        remaining = headers.get("X-RateLimit-Remaining")
        reset = headers.get("X-RateLimit-Reset")
        if remaining is not None and reset and int(remaining) < self.min_remaining:
            wait = min(max(int(reset) - time.time(), 0) + 1, self.max_wait_s)
            log(f"  rate limit low ({remaining} left); sleeping {wait:.0f}s")
            self.sleep(wait)

    def _retry_wait(self, err, attempt):
        if attempt >= self.max_retries:
            return None
        if err.code in (403, 429):
            retry_after = err.headers.get("Retry-After")
            if retry_after:
                return min(float(retry_after), self.max_wait_s)
            if err.headers.get("X-RateLimit-Remaining") == "0":
                reset = int(err.headers.get("X-RateLimit-Reset", "0"))
                return min(max(reset - time.time(), 0) + 1, self.max_wait_s)
            if err.code == 429:
                return 60
            return None  # a real permission error
        if err.code >= 500:
            return 2 ** attempt
        return None


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def log(msg):
    print(msg, file=sys.stderr, flush=True)


def parse_ts(value):
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def fmt_ts(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def seconds_between(start, end):
    a, b = parse_ts(start), parse_ts(end)
    if a is None or b is None:
        return None
    return max(int((b - a).total_seconds()), 0)


# --------------------------------------------------------------------------
# Classification: the one place the ci/release/other heuristic lives.
# --------------------------------------------------------------------------

# Matched at the start of a word, so "stage" is not "tag" and "images" is "image".
RELEASE_WORDS = re.compile(
    r"(?<![a-z])(release|deploy|publish|image|pi-gen|docker|container|tag|ship|cd(?![a-z]))",
    re.IGNORECASE)
CI_EVENTS = {"pull_request", "pull_request_target", "merge_group"}


# Workflows triggered by workflow_run only count as release on these words.
STRONG_RELEASE_WORDS = re.compile(r"(?<![a-z])(release|deploy|publish)", re.IGNORECASE)


def classify_workflow(path, name, runs, default_branch, overrides, followed=()):
    """Return 'ci', 'release' or 'other' for one workflow.

    1. repos.yml ``ci_workflows`` / ``release_workflows`` win.
    2. Dynamic workflows (Dependabot, Pages, Copilot: path ``dynamic/...``)
       are 'other'.
    3. Follow-up workflows (every run triggered by ``workflow_run``, e.g.
       reports or "All checks" gates) are 'release' only if their path or name
       says release/deploy/publish; otherwise 'ci' if a workflow they follow
       is CI, else 'other'. ``followed`` holds the categories of the runs they
       followed (see ``followed_categories``).
    4. A release/deploy/image word in the file name or workflow name, or any
       run triggered by a ``release`` event, makes it 'release'.
    5. Any run on a PR/merge-queue event, or a push to the default branch,
       makes it 'ci'.
    6. Everything else (schedule-only, workflow_dispatch) is 'other'.
    """
    if path in overrides.get("ci", ()):
        return "ci"
    if path in overrides.get("release", ()):
        return "release"
    if path.startswith("dynamic/"):
        return "other"
    events = {r.get("event") for r in runs}
    filename = path.rsplit("/", 1)[-1]
    if events == {"workflow_run"}:
        if STRONG_RELEASE_WORDS.search(filename) or STRONG_RELEASE_WORDS.search(name or ""):
            return "release"
        return "ci" if "ci" in followed else "other"
    if RELEASE_WORDS.search(filename) or RELEASE_WORDS.search(name or "") \
            or "release" in events:
        return "release"
    if events & CI_EVENTS or any(
            r.get("event") == "push" and r.get("head_branch") == default_branch
            for r in runs):
        return "ci"
    return "other"


FOLLOW_WINDOW = timedelta(minutes=2)


class FollowIndex:
    """Finds the run a ``workflow_run`` run followed, in O(log n) per lookup.

    The runs list doesn't say which run triggered a workflow_run run, and its
    head_sha is the default branch's when the trigger was a PR run. So take
    the non-workflow_run runs that finished within FOLLOW_WINDOW before it was
    created, prefer one on the same head_sha, else the latest to finish.
    Candidates are sorted by finish time once; each lookup bisects the window.
    Build it after the non-follow-up workflows have their categories.
    """

    def __init__(self, all_runs):
        candidates = []
        for run in all_runs:
            if run.get("event") == "workflow_run" or not run.get("category"):
                continue
            finished = parse_ts(run.get("updated_at"))
            if finished is not None:
                candidates.append((finished, run))
        candidates.sort(key=lambda c: c[0])
        self.times = [c[0] for c in candidates]
        self.runs = [c[1] for c in candidates]

    def followed(self, run):
        """The run ``run`` most likely followed, or None."""
        created = parse_ts(run.get("created_at"))
        if created is None:
            return None
        lo = bisect.bisect_left(self.times, created - FOLLOW_WINDOW)
        hi = bisect.bisect_right(self.times, created)
        if lo >= hi:
            return None
        sha = run.get("head_sha")
        return max(self.runs[lo:hi],
                   key=lambda r: (r.get("head_sha") == sha, r["updated_at"], r["id"]))


def followed_categories(wf_runs, index):
    """Categories of the runs that the workflow_run runs in ``wf_runs`` followed."""
    out = set()
    for run in wf_runs:
        best = index.followed(run)
        if best is not None:
            out.add(best["category"])
    return out


# --------------------------------------------------------------------------
# Record shaping (fixed key order => deterministic output)
# --------------------------------------------------------------------------

def shape_run(raw):
    completed = raw.get("status") == "completed"
    return {
        "id": raw["id"],
        "workflow_id": raw.get("workflow_id"),
        "workflow": raw.get("name"),
        "path": raw.get("path"),
        "event": raw.get("event"),
        "head_branch": raw.get("head_branch"),
        "head_sha": raw.get("head_sha"),
        "run_attempt": raw.get("run_attempt"),
        "status": raw.get("status"),
        "conclusion": raw.get("conclusion"),
        "created_at": raw.get("created_at"),
        "run_started_at": raw.get("run_started_at"),
        "updated_at": raw.get("updated_at"),
        # Wall clock of the latest attempt: run_started_at (reset on re-run)
        # to updated_at. Includes queueing between jobs; null until completed.
        "duration_s": seconds_between(raw.get("run_started_at"), raw.get("updated_at"))
        if completed else None,
        "category": None,  # filled in by classify_workflow
    }


def shape_job(raw):
    return {
        "name": raw.get("name"),
        "conclusion": raw.get("conclusion"),
        "started_at": raw.get("started_at"),
        "completed_at": raw.get("completed_at"),
        "duration_s": seconds_between(raw.get("started_at"), raw.get("completed_at")),
        # Time from the job being created to a runner picking it up.
        "queue_s": seconds_between(raw.get("created_at"), raw.get("started_at")),
        "steps": [
            {
                "number": s.get("number"),
                "name": s.get("name"),
                "conclusion": s.get("conclusion"),
                "duration_s": seconds_between(s.get("started_at"), s.get("completed_at")),
            }
            for s in sorted(raw.get("steps") or [], key=lambda s: s.get("number") or 0)
        ],
    }


def run_sort_key(run):
    return (run.get("created_at") or "", run["id"])


# --------------------------------------------------------------------------
# Collection
# --------------------------------------------------------------------------

def list_runs_since(api, repo, since):
    """Page through runs (newest first) until they are older than ``since``.

    The unfiltered listing is used instead of ``created=>=...`` because
    filtered queries are capped at 1000 results, which busy repos exceed.
    """
    out = []
    page = 1
    while True:
        data = api.get(f"repos/{repo}/actions/runs",
                       {"per_page": PER_PAGE, "page": page,
                        "exclude_pull_requests": "true"})
        batch = data.get("workflow_runs") or []
        for raw in batch:
            created = parse_ts(raw.get("created_at"))
            if created is not None and created >= since:
                out.append(raw)
        oldest = parse_ts(batch[-1].get("created_at")) if batch else None
        if len(batch) < PER_PAGE or oldest is None or oldest < since:
            return out
        page += 1


def fetch_jobs(api, repo, run_id):
    jobs = []
    page = 1
    while True:
        data = api.get(f"repos/{repo}/actions/runs/{run_id}/jobs",
                       {"per_page": PER_PAGE, "page": page, "filter": "latest"})
        batch = data.get("jobs") or []
        jobs.extend(batch)
        if len(batch) < PER_PAGE or len(jobs) >= data.get("total_count", 0):
            break
        page += 1
    shaped = [shape_job(j) for j in jobs]
    shaped.sort(key=lambda j: (j["started_at"] or "", j["name"] or ""))
    return shaped


def load_existing(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return None


def collect_repo(api, entry, existing, retention_days, job_runs_per_workflow, now):
    """Return the new timings document for one repo entry."""
    repo = entry["repo"]
    overrides = {
        "ci": set(entry.get("ci_workflows") or ()),
        "release": set(entry.get("release_workflows") or ()),
    }
    cutoff = now - timedelta(days=retention_days)

    default_branch = api.get(f"repos/{repo}").get("default_branch")

    runs = {}
    if existing:
        for run in existing.get("runs", []):
            created = parse_ts(run.get("created_at"))
            if created is not None and created >= cutoff:
                runs[run["id"]] = run

    # Incremental window: from just before the newest run we know about.
    since = cutoff
    if runs:
        newest = max(parse_ts(r["created_at"]) for r in runs.values())
        since = max(cutoff, newest - INCREMENTAL_OVERLAP)

    def merge(raw):
        new = shape_run(raw)
        old = runs.get(new["id"])
        # Keep jobs only if the run is unchanged (same attempt, same update).
        if old and "jobs" in old and old.get("run_attempt") == new["run_attempt"] \
                and old.get("updated_at") == new["updated_at"] \
                and old.get("status") == "completed":
            new["jobs"] = old["jobs"]
        runs[new["id"]] = new

    seen = set()
    for raw in list_runs_since(api, repo, since):
        merge(raw)
        seen.add(raw["id"])

    # Runs that were still in progress last time and fell outside the window.
    for run_id in sorted(rid for rid, r in runs.items()
                         if r.get("status") != "completed" and rid not in seen):
        try:
            merge(api.get(f"repos/{repo}/actions/runs/{run_id}"))
        except urllib.error.HTTPError as err:
            if err.code != 404:
                raise
            del runs[run_id]  # deleted run

    # Classify per workflow (path), using all runs we hold.
    by_path = {}
    for run in runs.values():
        by_path.setdefault(run.get("path") or "", []).append(run)
    # Follow-up (workflow_run-only) workflows go last: they take their cue
    # from the categories of the workflows they follow.
    follow_ups = {path for path, wf_runs in by_path.items()
                  if {r.get("event") for r in wf_runs} == {"workflow_run"}}
    index = None
    for path in sorted(by_path, key=lambda p: (p in follow_ups, p)):
        wf_runs = by_path[path]
        followed = ()
        if path in follow_ups:
            if index is None:  # every non-follow-up is classified by now
                index = FollowIndex(runs.values())
            followed = followed_categories(wf_runs, index)
        name = max(wf_runs, key=run_sort_key).get("workflow")
        category = classify_workflow(path, name, wf_runs, default_branch, overrides,
                                     followed)
        for run in wf_runs:
            run["category"] = category

    # Jobs for the newest N completed runs per workflow; strip the rest.
    by_workflow = {}
    for run in runs.values():
        by_workflow.setdefault(run.get("workflow_id"), []).append(run)
    for wf_runs in by_workflow.values():
        completed = sorted((r for r in wf_runs if r.get("status") == "completed"),
                           key=run_sort_key, reverse=True)
        keep = {r["id"] for r in completed[:job_runs_per_workflow]}
        for run in wf_runs:
            if run["id"] in keep:
                if "jobs" not in run:
                    run["jobs"] = fetch_jobs(api, repo, run["id"])
            else:
                run.pop("jobs", None)

    return {
        "repo": repo,
        "collected_at": fmt_ts(now),
        "default_branch": default_branch,
        "runs": sorted(runs.values(), key=run_sort_key),
    }


def write_json(path, doc):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)


def load_repos(path):
    with open(path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or []
    if isinstance(data, dict):
        data = data.get("repos") or []
    return [{"repo": e} if isinstance(e, str) else e for e in data]


def main(argv=None, api=None, now=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--config", required=True)
    parser.add_argument("--repos", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--repo", help="only collect this repo (nvorkinn/x)")
    args = parser.parse_args(argv)

    with open(args.config, encoding="utf-8") as fh:
        timings_cfg = (yaml.safe_load(fh) or {}).get("timings") or {}
    retention_days = int(timings_cfg.get("retention_days", 30))
    job_runs = int(timings_cfg.get("job_detail_runs_per_workflow", 20))

    entries = load_repos(args.repos)
    if args.repo:
        entries = [e for e in entries if e["repo"] == args.repo]
        if not entries:
            parser.error(f"{args.repo} is not in {args.repos}")

    if api is None:
        api = GitHubAPI(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))
    now = now or datetime.now(timezone.utc).replace(microsecond=0)
    os.makedirs(args.out_dir, exist_ok=True)

    failures = 0
    for entry in entries:
        repo = entry["repo"]
        out_path = os.path.join(args.out_dir, repo.split("/", 1)[-1] + ".json")
        calls_before, started = api.calls, time.monotonic()
        try:
            doc = collect_repo(api, entry, load_existing(out_path),
                               retention_days, job_runs, now)
        except Exception as err:  # keep going; one bad repo shouldn't stop the night
            failures += 1
            log(f"{repo}: FAILED: {err}")
            continue
        write_json(out_path, doc)
        with_jobs = sum(1 for r in doc["runs"] if "jobs" in r)
        log(f"{repo}: {len(doc['runs'])} runs ({with_jobs} with jobs), "
            f"{api.calls - calls_before} API calls, "
            f"{time.monotonic() - started:.1f}s, {os.path.getsize(out_path)} bytes")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
