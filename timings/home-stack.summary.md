# CI timings: nvor-labs/home-stack

Collected 2026-12-28T21:32:48Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Checks | `.github/workflows/checks.yml` | ci | pull_request | 32 | 2 | 0.3 | 1.7 | -20% |
| Embassy watcher | `.github/workflows/embassy-watcher.yml` | ci | push | 3 | 1 | 1.8 | 1.9 | too few runs |

## Daily trend (oldest first, 2026-12-08 to 2026-12-28)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Checks (pull_request)
  - median: 0.3 . 0.8 . 0.4 0.3 . 0.3 . . . 2.0 0.3 0.3 1.7 0.3 . 0.3 . . 1.9
  - failed: 0 . 0 . 0 0 . 0 . . . 0 0 0 1 1 . 0 . . 0
- Embassy watcher (push)
  - median: . . . . . . . . . . . . . . . 1.7 . . . . 1.9
  - failed: . . . . . . . . . . . . . . . 1 . . . . 0

## Jobs (sampled runs with job detail)

### Checks (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| n8n | 6 | 1.1 | 1.6 | 2 |
| Global PR Status | 16 | 0.4 | 1.9 | 0 |
| caddy | 16 | 0.2 | 0.3 | 2 |
| lint | 20 | 0.2 | 0.3 | 2 |
| compose | 19 | 0.2 | 0.2 | 2 |
| embassy-watcher | 19 | 0.1 | 1.8 | 2 |

Slowest steps of n8n: Build n8n 0.4 (p90 0.9); Start n8n with the workflows 0.4 (p90 0.4).

### Embassy watcher (push, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| publish | 2 | 1.7 | 1.8 | 4 |

Slowest steps of publish: Build and push 1.3 (p90 1.4); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.2 (p90 0.2).
