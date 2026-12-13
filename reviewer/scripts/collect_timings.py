#!/usr/bin/env python3
"""Samples GitHub Actions timings for the estate reviewer.

    collect_timings.py --config reviewer/config.yml --repos reviewer/repos.yml --out-dir STATE/timings \
        [--repo OWNER/NAME]

Facts first, agent second: this script measures, the agent reads. It doesn't keep every run, only what a review
needs: the current shape of each workflow's CI and whether it changed. History beyond that is the state branch's own
git history of these files, committed nightly. For every repository it writes `<out-dir>/<repo-name>.json`:

    {"repo", "collected_at", "default_branch",
     "workflows": {"<path>": {"id", "name", "category",
                              "contexts": {"pull_request" | "push" | "other": {"recent": [...], "daily": {...}}}}}}

Contexts: `pull_request` (also pull_request_target and merge_group), `push` (to the default branch), `other`
(schedules, dispatches, tags, other branches, workflow_run).

- `recent`: the last `timings.sample_runs` completed runs, newest first ({id, event, conclusion, run_attempt,
  created_at, duration_s, head_sha}). The latest `timings.job_detail_runs` successful ones also carry `jobs`
  ({name, conclusion, started_at, completed_at, duration_s, queue_s, steps: [{number, name, conclusion,
  duration_s}]}). A run's `duration_s` is wall clock from run_started_at to updated_at of its latest attempt.
- `daily`: per UTC day of the last `timings.retention_days`, {runs, successes, failures, reruns, median_s}: completed
  runs created that day, failures (failure, timed_out, startup_failure), reruns (run_attempt > 1) and the median
  duration of the successful ones.

Each night only the days that can still change are listed again (from the day of the previous collection, normally
yesterday, to now); older days and samples are carried forward from the existing file. A run still in progress at
collection time and created before that window is never counted. Workflows matching `timings.ignore_workflows` (config)
or `ignore_workflows` (repos.yml), as fnmatch patterns on the path, are not fetched at all; disabled workflows neither.

Category (`ci`, `release`, `other`) is decided per workflow in `classify_workflow`; repos.yml `ci_workflows` and
`release_workflows` override it. Each repository is read with its owner's token, GH_TOKEN_<OWNER> (see tokens.py), else
GH_TOKEN or GITHUB_TOKEN. Dependencies: stdlib + PyYAML.
"""

import argparse
import base64
import fnmatch
import http
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import UTC, datetime, timedelta

import yaml

from tokens import Tokens, resolve

API_ROOT = "https://api.github.com"
PER_PAGE = 100
SEARCH_CAP = 1000  # filtered run listings return at most this many results
CONTEXTS = ("pull_request", "push", "other")
PR_EVENTS = {"pull_request", "pull_request_target", "merge_group"}
FAILED = {"failure", "timed_out", "startup_failure"}


# --------------------------------------------------------------------------
# API layer (injected in tests)
# --------------------------------------------------------------------------


class GitHubAPI:
    """Minimal GitHub REST client: GET JSON, count calls, respect rate limits."""

    def __init__(self, token, root=API_ROOT, sleep=time.sleep, max_retries=5, min_remaining=50, max_wait_s=900):
        self.tokens = resolve(token)  # a Tokens, or one token (or None) for every request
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
        token = self.tokens.for_path(path)
        if token:
            headers["Authorization"] = f"Bearer {token}"
        for attempt in range(self.max_retries + 1):
            self.calls += 1
            try:
                request = urllib.request.Request(url, headers=headers)  # noqa: S310 -- always https://api.github.com
                with urllib.request.urlopen(request, timeout=60) as resp:  # noqa: S310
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
                self.sleep(2**attempt)
        raise RuntimeError(f"giving up on {path}")

    def _pace(self, headers):
        """Sleep until reset when the primary rate limit is nearly spent."""
        remaining, reset = headers.get("X-RateLimit-Remaining"), headers.get("X-RateLimit-Reset")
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
            return (
                60 if err.code == http.HTTPStatus.TOO_MANY_REQUESTS else None
            )  # a 403 without rate-limit headers is a real permission error
        if err.code >= http.HTTPStatus.INTERNAL_SERVER_ERROR:
            return 2**attempt
        return None


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def parse_ts(value):
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)


def fmt_ts(dt):
    return dt.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def seconds_between(start, end):
    a, b = parse_ts(start), parse_ts(end)
    if a is None or b is None:
        return None
    return max(int((b - a).total_seconds()), 0)


def day_start(dt):
    return dt.replace(hour=0, minute=0, second=0, microsecond=0)


def context_of(run, default_branch):
    event = run.get("event")
    if event in PR_EVENTS:
        return "pull_request"
    if event == "push" and run.get("head_branch") == default_branch:
        return "push"
    return "other"


def ignored(path, patterns):
    return any(fnmatch.fnmatchcase(path, pattern) for pattern in patterns)


# --------------------------------------------------------------------------
# Classification: the one place the ci/release/other heuristic lives.
# --------------------------------------------------------------------------

# Matched at the start of a word, so "stage" is not "tag" and "images" is "image".
RELEASE_WORDS = re.compile(
    r"(?<![a-z])(release|deploy|publish|image|pi-gen|docker|container|tag|ship|cd(?![a-z]))", re.IGNORECASE
)
# Follow-up (workflow_run) workflows only count as release on these words.
STRONG_RELEASE_WORDS = re.compile(r"(?<![a-z])(release|deploy|publish)", re.IGNORECASE)


def classify_workflow(path, name, events, has_default_push, overrides, followed=()):
    """Return 'ci', 'release' or 'other' for one workflow.

    1. repos.yml ``ci_workflows`` / ``release_workflows`` win.
    2. Dynamic workflows (``dynamic/...``) are 'other'.
    3. Follow-up workflows (every run triggered by ``workflow_run``) are 'release' only if their path or name says
       release/deploy/publish; otherwise 'ci' if a workflow they follow is CI, else 'other'. ``followed`` holds the
       categories of the workflows named in their ``on.workflow_run.workflows``.
    4. A release/deploy/image word in the file name or workflow name, or a ``release`` event, makes it 'release'.
    5. A PR/merge-queue event or a push to the default branch makes it 'ci'.
    6. Everything else (schedule-only, workflow_dispatch) is 'other'.
    """
    if path in overrides.get("ci", ()):
        return "ci"
    if path in overrides.get("release", ()):
        return "release"
    if path.startswith("dynamic/"):
        return "other"
    filename = path.rsplit("/", 1)[-1]
    if events == {"workflow_run"}:
        if STRONG_RELEASE_WORDS.search(filename) or STRONG_RELEASE_WORDS.search(name or ""):
            return "release"
        return "ci" if "ci" in followed else "other"
    if RELEASE_WORDS.search(filename) or RELEASE_WORDS.search(name or "") or "release" in events:
        return "release"
    if events & PR_EVENTS or has_default_push:
        return "ci"
    return "other"


def followed_workflow_names(api, repo, path, ref):
    """The workflow names in a workflow file's ``on.workflow_run.workflows``, or [] if unreadable."""
    try:
        data = api.get(f"repos/{repo}/contents/{urllib.parse.quote(path)}", {"ref": ref})
        doc = yaml.safe_load(base64.b64decode(data.get("content") or "").decode("utf-8")) or {}
    except urllib.error.HTTPError, ValueError, yaml.YAMLError:
        return []
    triggers = doc.get("on", doc.get(True)) if isinstance(doc, dict) else None  # YAML 1.1 reads `on` as true
    workflow_run = triggers.get("workflow_run") if isinstance(triggers, dict) else None
    names = (workflow_run or {}).get("workflows") if isinstance(workflow_run, dict) else None
    return [names] if isinstance(names, str) else list(names or [])


# --------------------------------------------------------------------------
# Record shaping (fixed key order => deterministic output)
# --------------------------------------------------------------------------


def shape_run(raw):
    return {
        "id": raw["id"],
        "event": raw.get("event"),
        "conclusion": raw.get("conclusion"),
        "run_attempt": raw.get("run_attempt"),
        "created_at": raw.get("created_at"),
        "duration_s": seconds_between(raw.get("run_started_at"), raw.get("updated_at")),
        "head_sha": raw.get("head_sha"),
    }


def shape_job(raw):
    return {
        "name": raw.get("name"),
        "conclusion": raw.get("conclusion"),
        "started_at": raw.get("started_at"),
        "completed_at": raw.get("completed_at"),
        "duration_s": seconds_between(raw.get("started_at"), raw.get("completed_at")),
        "queue_s": seconds_between(raw.get("created_at"), raw.get("started_at")),  # waiting for a runner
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


def newest_first(run):
    return (run.get("created_at") or "", run["id"])


def daily_stats(runs):
    ok = sorted(r["duration_s"] for r in runs if r.get("conclusion") == "success" and r.get("duration_s") is not None)
    median = statistics.median(ok) if ok else None
    return {
        "runs": len(runs),
        "successes": sum(r.get("conclusion") == "success" for r in runs),
        "failures": sum(r.get("conclusion") in FAILED for r in runs),
        "reruns": sum((r.get("run_attempt") or 1) > 1 for r in runs),
        "median_s": None if median is None else round(median),
    }


# --------------------------------------------------------------------------
# Collection
# --------------------------------------------------------------------------


def list_runs_created(api, repo, workflow_id, start, end):
    """All runs of a workflow created in [start, end], splitting the range when it holds more than the listing cap."""
    path = f"repos/{repo}/actions/workflows/{workflow_id}/runs"
    created = f"{fmt_ts(start)}..{fmt_ts(end)}"
    runs, page = [], 1
    while True:
        data = api.get(path, {"created": created, "per_page": PER_PAGE, "page": page, "exclude_pull_requests": "true"})
        total = data.get("total_count", 0)
        if total > SEARCH_CAP and end - start > timedelta(seconds=1):
            middle = start + (end - start) / 2
            middle = middle.replace(microsecond=0)
            return list_runs_created(api, repo, workflow_id, start, middle) + list_runs_created(
                api, repo, workflow_id, middle + timedelta(seconds=1), end
            )
        batch = data.get("workflow_runs") or []
        runs.extend(batch)
        if len(batch) < PER_PAGE or len(runs) >= min(total, SEARCH_CAP):
            return runs
        page += 1


def list_recent_completed(api, repo, workflow_id, context, default_branch, count):
    """The latest `count` completed runs of one context, for workflows quiet enough that the window held too few."""
    params = {"status": "completed", "per_page": count, "exclude_pull_requests": "true"}
    if context == "push":
        params.update(event="push", branch=default_branch)
    else:
        params.update(event="pull_request")
    data = api.get(f"repos/{repo}/actions/workflows/{workflow_id}/runs", params)
    return [r for r in data.get("workflow_runs") or [] if context_of(r, default_branch) == context]


def fetch_jobs(api, repo, run_id):
    jobs, page = [], 1
    while True:
        data = api.get(
            f"repos/{repo}/actions/runs/{run_id}/jobs", {"per_page": PER_PAGE, "page": page, "filter": "latest"}
        )
        batch = data.get("jobs") or []
        jobs.extend(batch)
        if len(batch) < PER_PAGE or len(jobs) >= data.get("total_count", 0):
            break
        page += 1
    shaped = [shape_job(j) for j in jobs]
    shaped.sort(key=lambda j: (j["started_at"] or "", j["name"] or ""))
    return shaped


def list_workflows(api, repo):
    workflows, page = [], 1
    while True:
        data = api.get(f"repos/{repo}/actions/workflows", {"per_page": PER_PAGE, "page": page})
        batch = data.get("workflows") or []
        workflows.extend(batch)
        if len(batch) < PER_PAGE or len(workflows) >= data.get("total_count", 0):
            return workflows
        page += 1


def load_existing(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return None


def collect_repo(api, entry, existing, settings, now):  # noqa: PLR0912, PLR0915 -- one pass over a repository's workflows
    """Return the new timings document for one repos.yml entry. ``settings`` is config.yml's ``timings``."""
    repo = entry["repo"]
    retention_days = int(settings.get("retention_days", 21))
    sample_runs = int(settings.get("sample_runs", 40))
    job_runs = int(settings.get("job_detail_runs", 20))
    patterns = list(settings.get("ignore_workflows") or []) + list(entry.get("ignore_workflows") or [])
    overrides = {"ci": set(entry.get("ci_workflows") or ()), "release": set(entry.get("release_workflows") or ())}

    retention_start = day_start(now) - timedelta(days=retention_days - 1)
    old_workflows = (existing or {}).get("workflows") or {}
    previous = parse_ts((existing or {}).get("collected_at"))
    # Days from the previous collection's (it may have been partial) onwards can still change; normally yesterday.
    refresh_start = retention_start
    if previous is not None:
        refresh_start = max(retention_start, min(day_start(now) - timedelta(days=1), day_start(previous)))

    default_branch = api.get(f"repos/{repo}").get("default_branch")
    out = {}
    follow_ups = {}
    for wf in sorted(list_workflows(api, repo), key=lambda w: w.get("path") or ""):
        path = wf.get("path") or ""
        if ignored(path, patterns) or (wf.get("state") or "").startswith("disabled"):
            continue
        old = old_workflows.get(path) or {}
        old_contexts = old.get("contexts") or {}
        start = refresh_start if old else retention_start
        listed = [r for r in list_runs_created(api, repo, wf["id"], start, now) if r.get("status") == "completed"]

        by_context = {c: [] for c in CONTEXTS}
        for raw in listed:
            by_context[context_of(raw, default_branch)].append(raw)
        if not old:  # first time we see this workflow: top up quiet contexts beyond the window
            for context in ("pull_request", "push"):
                if 0 < len(by_context[context]) < sample_runs:
                    seen = {r["id"] for r in by_context[context]}
                    by_context[context] += [
                        r
                        for r in list_recent_completed(api, repo, wf["id"], context, default_branch, sample_runs)
                        if r["id"] not in seen
                    ]

        contexts = {}
        events = set()
        for context in CONTEXTS:
            old_ctx = old_contexts.get(context) or {}
            shaped = [shape_run(raw) for raw in by_context[context]]
            recent = {r["id"]: r for r in old_ctx.get("recent") or []}
            for run in shaped:
                prev = recent.get(run["id"])
                if prev and "jobs" in prev and prev.get("run_attempt") == run["run_attempt"]:
                    recent[run["id"]] = dict(run, jobs=prev["jobs"])
                else:
                    recent[run["id"]] = run
            recent = sorted(recent.values(), key=newest_first, reverse=True)[:sample_runs]

            # Timestamps are fixed-format UTC strings, so they compare as text.
            first_day, start_text = fmt_ts(retention_start)[:10], fmt_ts(start)
            daily = {
                day: stats for day, stats in (old_ctx.get("daily") or {}).items() if first_day <= day < start_text[:10]
            }
            per_day = {}
            for run in shaped:
                if (run.get("created_at") or "") >= start_text:
                    per_day.setdefault(run["created_at"][:10], []).append(run)
            for day, runs in per_day.items():
                daily[day] = daily_stats(runs)
            if not recent and not daily:
                continue
            contexts[context] = {"recent": recent, "daily": dict(sorted(daily.items()))}
            events.update(r.get("event") for r in recent)
        events.update(r.get("event") for r in listed)
        if not contexts:
            continue
        out[path] = {"id": wf["id"], "name": wf.get("name"), "category": None, "contexts": contexts}
        if events == {"workflow_run"}:
            follow_ups[path] = events
        else:
            out[path]["category"] = classify_workflow(path, wf.get("name"), events, "push" in contexts, overrides)

    by_name = {wf["name"]: wf["category"] for wf in out.values() if wf["category"]}
    for path, events in follow_ups.items():
        followed = set()
        if path not in overrides["ci"] and path not in overrides["release"]:
            followed = {by_name.get(name) for name in followed_workflow_names(api, repo, path, default_branch)}
        out[path]["category"] = classify_workflow(path, out[path]["name"], events, False, overrides, followed)

    # Job detail for the latest `job_runs` successful runs of each context; fetched once, stripped when they age out.
    for wf in out.values():
        for ctx in wf["contexts"].values():
            ok = [r for r in ctx["recent"] if r.get("conclusion") == "success"][:job_runs]
            keep = {r["id"] for r in ok}
            for run in ctx["recent"]:
                if run["id"] in keep:
                    if "jobs" not in run:
                        run["jobs"] = fetch_jobs(api, repo, run["id"])
                else:
                    run.pop("jobs", None)

    return {"repo": repo, "collected_at": fmt_ts(now), "default_branch": default_branch, "workflows": out}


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
    parser.add_argument("--repo", help="only collect this repo (owner/name)")
    args = parser.parse_args(argv)

    with open(args.config, encoding="utf-8") as fh:
        settings = (yaml.safe_load(fh) or {}).get("timings") or {}
    entries = load_repos(args.repos)
    if args.repo:
        entries = [e for e in entries if e["repo"] == args.repo]
        if not entries:
            parser.error(f"{args.repo} is not in {args.repos}")

    if api is None:
        api = GitHubAPI(Tokens.from_env())
    now = now or datetime.now(UTC).replace(microsecond=0)
    os.makedirs(args.out_dir, exist_ok=True)

    failures = 0
    for entry in entries:
        repo = entry["repo"]
        out_path = os.path.join(args.out_dir, repo.split("/", 1)[-1] + ".json")
        calls_before, started = api.calls, time.monotonic()
        try:
            doc = collect_repo(api, entry, load_existing(out_path), settings, now)
        except Exception as err:  # noqa: BLE001 -- keep going; one bad repo shouldn't stop the night
            failures += 1
            log(f"{repo}: FAILED: {err}")
            continue
        write_json(out_path, doc)
        samples = sum(len(c["recent"]) for w in doc["workflows"].values() for c in w["contexts"].values())
        log(
            f"{repo}: {len(doc['workflows'])} workflows, {samples} sampled runs, "
            f"{api.calls - calls_before} API calls, {time.monotonic() - started:.1f}s, "
            f"{os.path.getsize(out_path)} bytes"
        )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
