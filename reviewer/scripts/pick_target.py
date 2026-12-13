#!/usr/bin/env python3
"""Picks the (repository, theme) cell the estate reviewer works on next.

    pick_target.py --config reviewer/config.yml --repos reviewer/repos.yml --state-dir DIR \
        [--exclude OWNER/NAME:THEME ...]

Prints one JSON object, {"repo", "theme", "reason", "score", "details"}, or {"repo": null} when nothing is worth doing,
and writes repo, theme and reason to $GITHUB_OUTPUT when it is set. In order, it picks:

1. the open checkpoint (a review left unfinished);
2. a regression: a CI or release workflow whose recent successful runs got slower (timings/<repo-name>.json), which
   asks for that repository's tests-and-checks or releases-and-deployment cell;
3. a cell never reviewed;
4. the cell with the highest score, days since its last review times its repository's recent activity.

Only enabled themes are picked; --exclude skips cells (e.g. ones already reviewed tonight). Activity comes from the
GitHub API, each repository read with its owner's token, GH_TOKEN_<OWNER> (see tokens.py), else GH_TOKEN or
GITHUB_TOKEN, and is fetched only when it comes to scoring.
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
from tokens import Tokens, resolve

API = "https://api.github.com"
PER_PAGE = 100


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
        # A Tokens, or one token for every request; by default each repository's owner's token from the environment.
        self.tokens = resolve(token) if token is not None else Tokens.from_env()

    def get(self, path, params=None):
        url = f"{API}/{path.lstrip('/')}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        request = urllib.request.Request(  # noqa: S310 -- always https://api.github.com
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "estate-reviewer",
            },
        )
        token = self.tokens.for_path(path)
        if token:
            request.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
            return json.load(response)

    def pages(self, path, params):
        """Yields items page by page; stops at the first short page."""
        page = 1
        while True:
            items = self.get(path, {**params, "per_page": PER_PAGE, "page": page})
            yield from items
            if len(items) < PER_PAGE:
                return
            page += 1

    def activity(self, repo, since):
        """Commits on the default branch since `since`, plus pull requests opened or updated since then."""
        default_branch = self.get(f"repos/{repo}")["default_branch"]
        commits = sum(
            1 for _ in self.pages(f"repos/{repo}/commits", {"sha": default_branch, "since": format_time(since)})
        )
        pulls = 0
        for pull in self.pages(f"repos/{repo}/pulls", {"state": "all", "sort": "updated", "direction": "desc"}):
            if parse_time(pull["updated_at"]) < since:
                break
            pulls += 1
        return commits + pulls


def workflow_category(path, workflow, overrides):
    if path in (overrides.get("ci_workflows") or []):
        return "ci"
    if path in (overrides.get("release_workflows") or []):
        return "release"
    return workflow.get("category")


def weighted_median(pairs):
    """Median of values given as (value, count) pairs; counts are runs per day, so expanding them is cheap."""
    values = [value for value, count in pairs for _ in range(count)]
    return statistics.median(values) if values else None


def context_regression(context, settings, now, reviewed_at=None):
    """Measures one workflow context (an entry of timings `contexts`): the median of its last `current_runs` successful
    sampled runs against the baseline, the successful runs of the `baseline_days` before the first of them, taken from
    the daily medians (weighted by successes). A review resets the baseline: with `reviewed_at` (when the workflow's
    cell was last reviewed), only days after the review's day count, so a slowdown is reviewed once and the runs after
    that review become the normal level. Returns {"current_s", "baseline_s", "ratio", "regressed", "slow_since"}, or
    None when there are too few runs to say."""
    ok = sorted(
        (run for run in context.get("recent") or [] if run.get("conclusion") == "success" and run.get("duration_s")),
        key=lambda run: run["created_at"],
    )
    current = ok[-settings["current_runs"] :]
    if not current or len(current) < settings["current_runs"]:
        return None
    first_day = current[0]["created_at"][:10]
    baseline_start = format_time(now - datetime.timedelta(days=settings["baseline_days"]))[:10]
    if reviewed_at:
        baseline_start = max(baseline_start, format_time(reviewed_at + datetime.timedelta(days=1))[:10])
    days = [
        stats
        for day, stats in (context.get("daily") or {}).items()
        if baseline_start <= day < first_day and stats.get("median_s") is not None
    ]
    if sum(stats.get("successes") or 0 for stats in days) < settings["min_baseline_runs"]:
        return None
    current_s = statistics.median(run["duration_s"] for run in current)
    baseline_s = weighted_median((stats["median_s"], stats.get("successes") or 0) for stats in days)
    ratio = current_s / baseline_s - 1
    regressed = ratio > settings["threshold"] and current_s - baseline_s >= settings.get("min_increase_s", 0)
    return {
        "current_s": current_s,
        "baseline_s": baseline_s,
        "ratio": ratio,
        "regressed": regressed,
        "slow_since": current[0]["created_at"],
    }


def find_regressions(timings, overrides, settings, now, reviewed_at=None):
    """Workflow contexts whose last `current_runs` successful runs are over `threshold` and at least `min_increase_s`
    seconds slower (by median) than their baseline (see context_regression). `reviewed_at(category)` gives when the
    cell a category maps to was last reviewed, or None. Returns [{"workflow", "path", "context", "category", "ratio",
    "current_s", "baseline_s", "slow_since"}], worst first."""
    regressions = []
    for path, workflow in sorted(((timings or {}).get("workflows") or {}).items()):
        category = workflow_category(path, workflow, overrides)
        review = reviewed_at(category) if reviewed_at else None
        for name, context in sorted((workflow.get("contexts") or {}).items()):
            measured = context_regression(context, settings, now, review)
            if measured and measured.pop("regressed"):
                regressions.append(
                    {
                        "workflow": workflow.get("name"),
                        "path": path,
                        "context": name,
                        "category": category,
                        **measured,
                    }
                )
    regressions.sort(key=lambda regression: regression["ratio"], reverse=True)
    return regressions


def pick(config, repos, state, state_dir, excluded=(), activity=None, now=None):
    """Returns the pick as a dict (see the module docstring). `activity(repo, since) -> int` defaults to the GitHub
    API's, and is only called when it comes to scoring."""
    now = now or now_utc()
    themes = enabled_themes(config)
    repo_entries = {entry["repo"]: entry for entry in repos}
    excluded = set(excluded)
    candidates = [
        (entry["repo"], theme) for entry in repos for theme in themes if f"{entry['repo']}:{theme}" not in excluded
    ]
    cells = state.get("cells") or {}

    def result(repo, theme, reason, score, details):
        return {"repo": repo, "theme": theme, "reason": reason, "score": score, "details": details}

    checkpoint = state.get("checkpoint")
    # Matched by bare name, so a checkpoint taken before a repository moved owner resumes under its new owner.
    resumable = [(repo, theme) for repo, theme in candidates if state_module.is_checkpoint_for(checkpoint, repo, theme)]
    if resumable:
        return result(
            *resumable[0],
            "checkpoint",
            None,
            f"resuming the review checkpointed at {checkpoint.get('since')}",
        )

    scoring = config["scoring"]
    regression_settings = scoring["regression"]
    regression_themes = regression_settings.get("themes") or {}
    found = []
    for repo, entry in repo_entries.items():

        def reviewed_at(category, repo=repo):
            theme = regression_themes.get(category)
            return parse_time((cells.get(cell_key(repo, theme)) or {}).get("last_reviewed")) if theme else None

        timings = load_timings(state_dir, repo)
        for regression in find_regressions(timings, entry, regression_settings, now, reviewed_at):
            theme = regression_themes.get(regression["category"])
            if (repo, theme) in candidates:
                found.append((regression["ratio"], repo, theme, regression))
    if found:
        ratio, repo, theme, regression = max(found, key=lambda item: item[0])
        return result(
            repo,
            theme,
            "regression",
            round(ratio, 3),
            f"{regression['workflow']} ({regression['path']}, {regression['context']}): "
            f"median {regression['current_s']:.0f}s over "
            f"its last {regression_settings['current_runs']} successful runs vs {regression['baseline_s']:.0f}s"
            f" before them, since the last review or over {regression_settings['baseline_days']} days (+{ratio:.0%})",
        )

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
            best = result(
                repo,
                theme,
                "score",
                round(score, 2),
                f"{days:.1f} days since the last review x {multiplier:.2f} for {activity_by_repo[repo]} "
                f"commits and pull requests in {scoring['activity_window_days']} days",
            )
    if best is None or best["score"] < scoring["min_score"]:
        return result(
            None,
            None,
            None,
            best and best["score"],
            f"nothing scores {scoring['min_score']} or more (best: {best['details']})"
            if best
            else "no cells to review",
        )
    return best


def write_github_output(pick_result, path):
    with open(path, "a", encoding="utf-8") as handle:
        handle.writelines(f"{key}={pick_result.get(key) or ''}\n" for key in ("repo", "theme", "reason"))


def main(argv=None, activity=None, now=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", required=True)
    parser.add_argument("--repos", required=True)
    parser.add_argument("--state-dir", required=True)
    parser.add_argument("--exclude", action="append", default=[], metavar="OWNER/NAME:THEME")
    args = parser.parse_args(argv)

    config = load_yaml(args.config)
    result = pick(
        config,
        load_repos(args.repos),
        state_module.load(args.state_dir),
        args.state_dir,
        args.exclude,
        activity=activity,
        now=now,
    )
    json.dump(result, sys.stdout)
    sys.stdout.write("\n")
    if os.environ.get("GITHUB_OUTPUT"):
        write_github_output(result, os.environ["GITHUB_OUTPUT"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
