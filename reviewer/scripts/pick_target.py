#!/usr/bin/env python3
"""Picks the (repository, theme) cell the estate reviewer works on next.

    pick_target.py --config reviewer/config.yml --repos reviewer/repos.yml --state-dir DIR [--exclude OWNER/NAME:THEME ...]

Prints one JSON object, {"repo", "theme", "reason", "score", "details"}, or {"repo": null} when nothing is worth doing,
and writes repo, theme and reason to $GITHUB_OUTPUT when it is set. In order, it picks:

1. the open checkpoint (a review left unfinished);
2. a regression: a CI or release workflow whose recent successful runs got slower (timings/<repo-name>.json), which
   asks for that repository's tests-and-checks or releases-and-deployment cell;
3. a cell never reviewed;
4. the cell with the highest score, days since its last review times its repository's recent activity.

Only enabled themes are picked; --exclude skips cells (e.g. ones already reviewed tonight). Activity comes from the
GitHub API with the token in GH_TOKEN or GITHUB_TOKEN, and is fetched only when it comes to scoring.
"""

import argparse
import datetime
import json
import os
import statistics
import sys
import urllib.parse
import urllib.request

import yaml

import state as state_module
from state import cell_key, format_time, now_utc, parse_time, repo_name

API = "https://api.github.com"


def load_yaml(path):
    with open(path, encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def load_repos(path):
    """repos.yml as a list of {"repo": "owner/name", ...overrides}."""
    entries = load_yaml(path).get("repos") or []
    return [entry if isinstance(entry, dict) else {"repo": entry} for entry in entries]


def enabled_themes(config):
    return [name for name, theme in (config.get("themes") or {}).items() if (theme or {}).get("enabled")]


def load_timings(state_dir, repo):
    path = os.path.join(state_dir, "timings", f"{repo_name(repo)}.json")
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        return None


class GitHub:
    """Minimal GitHub REST client: just what scoring needs."""

    def __init__(self, token=None):
        self.token = token if token is not None else os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")

    def get(self, path, params=None):
        url = f"{API}/{path.lstrip('/')}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        request = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "estate-reviewer",
        })
        if self.token:
            request.add_header("Authorization", f"Bearer {self.token}")
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)

    def pages(self, path, params):
        """Yields items page by page; stops at the first short page."""
        page = 1
        while True:
            items = self.get(path, {**params, "per_page": 100, "page": page})
            yield from items
            if len(items) < 100:
                return
            page += 1

    def activity(self, repo, since):
        """Commits on the default branch since `since`, plus pull requests opened or updated since then."""
        default_branch = self.get(f"repos/{repo}")["default_branch"]
        commits = sum(1 for _ in self.pages(f"repos/{repo}/commits",
                                            {"sha": default_branch, "since": format_time(since)}))
        pulls = 0
        for pull in self.pages(f"repos/{repo}/pulls", {"state": "all", "sort": "updated", "direction": "desc"}):
            if parse_time(pull["updated_at"]) < since:
                break
            pulls += 1
        return commits + pulls


def run_category(run, overrides):
    path = run.get("path")
    if path in (overrides.get("ci_workflows") or []):
        return "ci"
    if path in (overrides.get("release_workflows") or []):
        return "release"
    return run.get("category")


def find_regressions(timings, overrides, settings, now):
    """Workflows whose last `current_runs` successful runs are over `threshold` and at least `min_increase_s` seconds
    slower (by median) than their other successful runs from the last `baseline_days`. Returns [{"workflow", "path", "category", "ratio", "current_s",
    "baseline_s", "slow_since"}], worst first."""
    baseline_start = now - datetime.timedelta(days=settings["baseline_days"])
    by_workflow = {}
    for run in (timings or {}).get("runs") or []:
        if run.get("status") != "completed" or run.get("conclusion") != "success" or not run.get("duration_s"):
            continue
        key = run.get("path") or run.get("workflow_id") or run.get("workflow")
        by_workflow.setdefault(key, []).append(run)

    regressions = []
    for runs in by_workflow.values():
        runs.sort(key=lambda run: run["created_at"])
        current = runs[-settings["current_runs"]:]
        baseline = [run for run in runs[:-settings["current_runs"]]
                    if parse_time(run["created_at"]) >= baseline_start]
        if len(current) < settings["current_runs"] or len(baseline) < settings["min_baseline_runs"]:
            continue
        current_s = statistics.median(run["duration_s"] for run in current)
        baseline_s = statistics.median(run["duration_s"] for run in baseline)
        ratio = current_s / baseline_s - 1
        if ratio > settings["threshold"] and current_s - baseline_s >= settings.get("min_increase_s", 0):
            latest = current[-1]
            regressions.append({
                "workflow": latest.get("workflow"), "path": latest.get("path"),
                "category": run_category(latest, overrides), "ratio": ratio,
                "current_s": current_s, "baseline_s": baseline_s, "slow_since": current[0]["created_at"],
            })
    regressions.sort(key=lambda regression: regression["ratio"], reverse=True)
    return regressions


def pick(config, repos, state, state_dir, excluded=(), activity=None, now=None):
    """Returns the pick as a dict (see the module docstring). `activity(repo, since) -> int` defaults to the GitHub
    API's, and is only called when it comes to scoring."""
    now = now or now_utc()
    themes = enabled_themes(config)
    repo_entries = {entry["repo"]: entry for entry in repos}
    excluded = set(excluded)
    candidates = [(entry["repo"], theme) for entry in repos for theme in themes
                  if f"{entry['repo']}:{theme}" not in excluded]
    cells = state.get("cells") or {}

    def result(repo, theme, reason, score, details):
        return {"repo": repo, "theme": theme, "reason": reason, "score": score, "details": details}

    checkpoint = state.get("checkpoint")
    if checkpoint and (checkpoint.get("repo"), checkpoint.get("theme")) in candidates:
        return result(checkpoint["repo"], checkpoint["theme"], "checkpoint", None,
                      f"resuming the review checkpointed at {checkpoint.get('since')}")

    scoring = config["scoring"]
    regression_settings = scoring["regression"]
    regression_themes = regression_settings.get("themes") or {}
    found = []
    for repo, entry in repo_entries.items():
        for regression in find_regressions(load_timings(state_dir, repo), entry, regression_settings, now):
            theme = regression_themes.get(regression["category"])
            if (repo, theme) not in candidates:
                continue
            last_reviewed = parse_time((cells.get(cell_key(repo, theme)) or {}).get("last_reviewed"))
            if last_reviewed and last_reviewed >= parse_time(regression["slow_since"]):
                continue  # already reviewed since it slowed down
            found.append((regression["ratio"], repo, theme, regression))
    if found:
        ratio, repo, theme, regression = max(found, key=lambda item: item[0])
        return result(repo, theme, "regression", round(ratio, 3),
                      f"{regression['workflow']} ({regression['path']}): median {regression['current_s']:.0f}s over "
                      f"its last {regression_settings['current_runs']} successful runs vs {regression['baseline_s']:.0f}s"
                      f" over the previous {regression_settings['baseline_days']} days (+{ratio:.0%})")

    for repo, theme in candidates:
        if not (cells.get(cell_key(repo, theme)) or {}).get("last_reviewed"):
            return result(repo, theme, "never-reviewed", None, "never reviewed")

    if activity is None:
        activity = GitHub().activity
    since = now - datetime.timedelta(days=scoring["activity_window_days"])
    activity_by_repo = {}
    best = None
    for repo, theme in candidates:
        if repo not in activity_by_repo:
            activity_by_repo[repo] = activity(repo, since)
        days = (now - parse_time(cells[cell_key(repo, theme)]["last_reviewed"])).total_seconds() / 86400
        multiplier = min(scoring["activity_cap"], 1 + activity_by_repo[repo] / scoring["activity_divisor"])
        score = days * multiplier
        if best is None or score > best["score"]:
            best = result(repo, theme, "score", round(score, 2),
                          f"{days:.1f} days since the last review x {multiplier:.2f} for {activity_by_repo[repo]} "
                          f"commits and pull requests in {scoring['activity_window_days']} days")
    if best is None or best["score"] < scoring["min_score"]:
        return result(None, None, None, best and best["score"],
                      f"nothing scores {scoring['min_score']} or more (best: {best['details']})" if best
                      else "no cells to review")
    return best


def write_github_output(pick_result, path):
    with open(path, "a", encoding="utf-8") as handle:
        for key in ("repo", "theme", "reason"):
            handle.write(f"{key}={pick_result.get(key) or ''}\n")


def main(argv=None, activity=None, now=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", required=True)
    parser.add_argument("--repos", required=True)
    parser.add_argument("--state-dir", required=True)
    parser.add_argument("--exclude", action="append", default=[], metavar="OWNER/NAME:THEME")
    args = parser.parse_args(argv)

    config = load_yaml(args.config)
    result = pick(config, load_repos(args.repos), state_module.load(args.state_dir), args.state_dir,
                  args.exclude, activity=activity, now=now)
    json.dump(result, sys.stdout)
    sys.stdout.write("\n")
    if os.environ.get("GITHUB_OUTPUT"):
        write_github_output(result, os.environ["GITHUB_OUTPUT"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
