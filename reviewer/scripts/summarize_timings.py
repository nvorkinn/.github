#!/usr/bin/env python3
"""Summarises timings/<repo-name>.json into timings/<repo-name>.summary.md, the agent's starting point.

    summarize_timings.py --config reviewer/config.yml TIMINGS_JSON...

Per workflow and context (pull_request, push to the default branch, other): runs and failures over the retention
window (from the daily counts), successful-run duration (median and p90 of the sample) and the latest runs against the
baseline exactly as pick_target measures it; a compressed daily trend; and, for the sampled runs with job detail, each
job's median duration and queue time, with the slowest steps of the slowest jobs. The agent drills into the JSON with
jq from there.
"""

import argparse
import datetime
import json
import os
import statistics
import sys

import yaml

from pick_target import context_regression
from state import parse_time

STEPS_PER_JOB = 5
SLOW_JOBS = 3
MIN_STEP_S = 5  # shorter steps are never worth a line


def minutes(seconds):
    return "-" if seconds is None else f"{seconds / 60:.1f}"


def median(values):
    return statistics.median(values) if values else None


def p90(values):
    if not values:
        return None
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, round(0.9 * (len(ordered) - 1)))]


def latest(context, regression, now):
    measured = context_regression(context, regression, now)
    if measured is None:
        return "too few runs"
    return f"{measured['ratio']:+.0%}" + (" (regression)" if measured["regressed"] else "")


def trend(daily, days):
    """Two compressed lines, oldest day first: successful-run median in minutes and failures; `.` is a day without
    runs."""
    medians, failures = [], []
    for day in days:
        stats = daily.get(day)
        if not stats:
            medians.append(".")
            failures.append(".")
            continue
        medians.append("-" if stats.get("median_s") is None else f"{stats['median_s'] / 60:.1f}")
        failures.append(str(stats.get("failures") or 0))
    return " ".join(medians), " ".join(failures)


def summarise(data, regression, retention_days=21):
    workflows = data.get("workflows") or {}
    now = parse_time(data.get("collected_at")) or datetime.datetime.now(datetime.UTC)
    today = now.date()
    days = [(today - datetime.timedelta(days=offset)).isoformat() for offset in range(retention_days - 1, -1, -1)]
    rows = []
    for path, workflow in workflows.items():
        for name, context in (workflow.get("contexts") or {}).items():
            daily = context.get("daily") or {}
            rows.append((sum(d.get("runs") or 0 for d in daily.values()), path, workflow, name, context))
    rows.sort(key=lambda row: (-row[0], row[1], row[3]))

    lines = [
        f"# CI timings: {data.get('repo')}",
        "",
        (
            f"Collected {data.get('collected_at')}; default branch `{data.get('default_branch')}`. Durations in "
            f"minutes, wall clock. Runs and failures count the last {retention_days} days; median and p90 come from "
            f'the sampled recent runs. "Latest" is the median of the last {regression["current_runs"]} successful '
            f"runs against the {regression['baseline_days']}-day baseline before them. Contexts: `pull_request` (also "
            f"merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, "
            f"workflow_run)."
        ),
        "",
        "## Workflows",
        "",
        "| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    if not rows:
        lines.append("| none | | | | | | | | |")
    for runs, path, workflow, name, context in rows:
        daily = context.get("daily") or {}
        failed = sum(d.get("failures") or 0 for d in daily.values())
        ok = [
            r["duration_s"]
            for r in context.get("recent") or []
            if r.get("conclusion") == "success" and r.get("duration_s") is not None
        ]
        lines.append(
            f"| {workflow.get('name')} | `{path}` | {workflow.get('category')} | {name} | {runs} | {failed} | "
            f"{minutes(median(ok))} | {minutes(p90(ok))} | {latest(context, regression, now)} |"
        )

    lines += [
        "",
        f"## Daily trend (oldest first, {days[0]} to {days[-1]})",
        "",
        "Successful-run median in minutes, then failures; `.` is a day without runs.",
        "",
    ]
    for _runs, _path, workflow, name, context in rows:
        medians, failures = trend(context.get("daily") or {}, days)
        lines += [f"- {workflow.get('name')} ({name})", f"  - median: {medians}", f"  - failed: {failures}"]

    lines += ["", "## Jobs (sampled runs with job detail)", ""]
    detailed = [
        (
            workflow.get("name"),
            name,
            [r for r in context.get("recent") or [] if r.get("jobs") and r.get("conclusion") == "success"],
        )
        for _, path, workflow, name, context in rows
    ]
    detailed = [entry for entry in detailed if entry[2]]
    if not detailed:
        lines.append("None.")
    for workflow_name, context_name, group in detailed:
        jobs = {}
        for run in group:
            for job in run["jobs"]:
                jobs.setdefault(job.get("name") or "?", []).append(job)
        lines += [
            f"### {workflow_name} ({context_name}, {len(group)} successful runs)",
            "",
            "| Job | Runs | Median | p90 | Median queue (s) |",
            "|---|---|---|---|---|",
        ]
        ranked = sorted(
            jobs.items(),
            key=lambda item: (
                -(median([j["duration_s"] for j in item[1] if j.get("duration_s") is not None]) or 0),
                item[0],
            ),
        )
        for name, entries in ranked:
            durations = [j["duration_s"] for j in entries if j.get("duration_s") is not None]
            queue = median([j["queue_s"] for j in entries if j.get("queue_s") is not None])
            lines.append(
                f"| {name} | {len(entries)} | {minutes(median(durations))} | {minutes(p90(durations))} | "
                f"{'-' if queue is None else round(queue)} |"
            )
        for name, entries in ranked[:SLOW_JOBS]:
            steps = {}
            for job in entries:
                for step in job.get("steps") or []:
                    if step.get("duration_s") is not None:
                        steps.setdefault(step.get("name") or "?", []).append(step["duration_s"])
            top = sorted(
                ((step, values) for step, values in steps.items() if median(values) >= MIN_STEP_S),
                key=lambda item: (-median(item[1]), item[0]),
            )[:STEPS_PER_JOB]
            if top:
                lines.append("")
                lines.append(
                    f"Slowest steps of {name}: "
                    + "; ".join(
                        f"{step} {minutes(median(values))} (p90 {minutes(p90(values))})" for step, values in top
                    )
                    + "."
                )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", required=True)
    parser.add_argument("timings", nargs="+")
    args = parser.parse_args(argv)
    with open(args.config, encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    regression = config["scoring"]["regression"]
    retention_days = int((config.get("timings") or {}).get("retention_days", 21))
    for path in args.timings:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        out = os.path.splitext(path)[0] + ".summary.md"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(summarise(data, regression, retention_days))
        print(f"{out}: {os.path.getsize(out)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
