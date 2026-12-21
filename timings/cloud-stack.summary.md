# CI timings: nvor-labs/cloud-stack

Collected 2026-12-21T03:25:27Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Deploy | `.github/workflows/deploy.yml` | release | push | 37 | 0 | 0.5 | 0.6 | +38% |
| DNS | `.github/workflows/dns.yml` | ci | pull_request | 4 | 0 | 0.2 | 0.2 | too few runs |
| DNS | `.github/workflows/dns.yml` | ci | push | 2 | 0 | 0.2 | 0.3 | too few runs |

## Daily trend (oldest first, 2026-12-01 to 2026-12-21)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Deploy (push)
  - median: 0.5 . . 0.4 0.5 0.4 . . 0.5 . . . 0.4 . 0.4 . . 0.5 0.8 0.6 .
  - failed: 0 . . 0 0 0 . . 0 . . . 0 . 0 . . 0 0 0 .
- DNS (pull_request)
  - median: 0.2 . . 0.2 . . . . . . . . . . . . . . . 0.3 .
  - failed: 0 . . 0 . . . . . . . . . . . . . . . 0 .
- DNS (push)
  - median: 0.2 . . . . . . . . . . . . . . . . . . . .
  - failed: 0 . . . . . . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Deploy (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.4 | 0.6 | 2 |

Slowest steps of deploy: Deploy through a Docker context 0.4 (p90 0.5).

### DNS (pull_request, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| dns | 6 | 0.1 | 0.1 | 2 |

### DNS (push, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| dns | 3 | 0.1 | 0.2 | 2 |
