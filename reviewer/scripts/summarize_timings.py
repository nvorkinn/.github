#!/usr/bin/env python3
"""Summarises timings/<repo-name>.json into timings/<repo-name>.summary.md, the agent's starting point.

    summarize_timings.py --config reviewer/config.yml TIMINGS_JSON...

A busy repository's raw file holds tens of thousands of runs, far more than the agent should read. The summary gives,
per workflow and event, the run counts, failure rate, successful-run duration (median and p90) and the latest runs
against the baseline as pick_target measures it; and for the runs with job detail, each job's median duration and
queue time, with the slowest steps of the slowest jobs. The agent drills into the raw file with jq from there.
"""

import argparse
import datetime
import json
import os
import statistics
import sys

import yaml

STEPS_PER_JOB = 5
SLOW_JOBS = 3
MIN_STEP_S = 5  # shorter steps are never worth a line


def parse_time(text):
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def minutes(seconds):
    return "-" if seconds is None else f"{seconds / 60:.1f}"


def median(values):
    return statistics.median(values) if values else None


def p90(values):
    if not values:
        return None
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(round(0.9 * (len(ordered) - 1))))]


def trend(runs, regression):
    """The last current_runs successful runs against the other successful runs of the last baseline_days."""
    ok = sorted((r for r in runs if r.get("conclusion") == "success" and r.get("duration_s") is not None),
                key=lambda r: r["created_at"])
    current = ok[-regression["current_runs"]:]
    if not current:
        return "-"
    cutoff = parse_time(current[-1]["created_at"]) - datetime.timedelta(days=regression["baseline_days"])
    baseline = [r["duration_s"] for r in ok[:-len(current)] if parse_time(r["created_at"]) >= cutoff]
    if len(baseline) < regression["min_baseline_runs"]:
        return "too few runs"
    latest, base = median([r["duration_s"] for r in current]), median(baseline)
    change = latest / base - 1
    # The same rule as pick_target: slower by both the ratio and an absolute floor.
    regressed = change > regression["threshold"] and latest - base >= regression.get("min_increase_s", 0)
    flag = " (regression)" if regressed else ""
    return f"{change:+.0%}{flag}"


def summarise(data, regression):
    runs = data.get("runs") or []
    lines = [f"# CI timings: {data.get('repo')}", "",
             f"Collected {data.get('collected_at')} from {len(runs)} runs; default branch "
             f"`{data.get('default_branch')}`. Durations in minutes, wall clock. \"Latest\" is the median of the last "
             f"{regression['current_runs']} successful runs against the median of the other successful runs in "
             f"{regression['baseline_days']} days.", "",
             "## Workflows", "",
             "| Workflow | Path | Category | Event | Runs | Failed | Skipped/cancelled | Median | p90 | Latest |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    groups = {}
    for run in runs:
        groups.setdefault((run.get("workflow") or "?", run.get("path") or "?", run.get("event") or "?"), []).append(run)
    for (workflow, path, event), group in sorted(groups.items(), key=lambda item: -len(item[1])):
        ok = [r["duration_s"] for r in group if r.get("conclusion") == "success" and r.get("duration_s") is not None]
        failed = sum(r.get("conclusion") in ("failure", "timed_out") for r in group)
        idle = sum(r.get("conclusion") in ("skipped", "cancelled", "neutral") for r in group)
        lines.append(f"| {workflow} | `{path}` | {group[0].get('category')} | {event} | {len(group)} | {failed} | "
                     f"{idle} | {minutes(median(ok))} | {minutes(p90(ok))} | {trend(group, regression)} |")

    lines += ["", "## Jobs (runs with job detail)", ""]
    detailed = {}
    for run in runs:
        if run.get("jobs") and run.get("conclusion") == "success":
            detailed.setdefault((run.get("workflow") or "?", run.get("event") or "?"), []).append(run)
    if not detailed:
        lines.append("None.")
    for (workflow, event), group in sorted(detailed.items()):
        jobs = {}
        for run in group:
            for job in run["jobs"]:
                jobs.setdefault(job.get("name") or "?", []).append(job)
        lines += [f"### {workflow} ({event}, {len(group)} successful runs)", "",
                  "| Job | Runs | Median | p90 | Median queue (s) |", "|---|---|---|---|---|"]
        ranked = sorted(jobs.items(), key=lambda item: -(median(
            [j["duration_s"] for j in item[1] if j.get("duration_s") is not None]) or 0))
        for name, entries in ranked:
            durations = [j["duration_s"] for j in entries if j.get("duration_s") is not None]
            queues = [j["queue_s"] for j in entries if j.get("queue_s") is not None]
            queue = median(queues)
            lines.append(f"| {name} | {len(entries)} | {minutes(median(durations))} | {minutes(p90(durations))} | "
                         f"{'-' if queue is None else round(queue)} |")
        for name, entries in ranked[:SLOW_JOBS]:
            steps = {}
            for job in entries:
                for step in job.get("steps") or []:
                    if step.get("duration_s") is not None:
                        steps.setdefault(step.get("name") or "?", []).append(step["duration_s"])
            top = sorted(((step, values) for step, values in steps.items() if median(values) >= MIN_STEP_S),
                         key=lambda item: -median(item[1]))[:STEPS_PER_JOB]
            if top:
                lines.append("")
                lines.append(f"Slowest steps of {name}: " + "; ".join(
                    f"{step} {minutes(median(values))} (p90 {minutes(p90(values))})" for step, values in top) + ".")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", required=True)
    parser.add_argument("timings", nargs="+")
    args = parser.parse_args(argv)
    with open(args.config, encoding="utf-8") as handle:
        regression = yaml.safe_load(handle)["scoring"]["regression"]
    for path in args.timings:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        out = os.path.splitext(path)[0] + ".summary.md"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(summarise(data, regression))
        print(f"{out}: {os.path.getsize(out)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
