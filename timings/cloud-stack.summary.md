# CI timings: nvor-labs/cloud-stack

Collected 2026-12-29T18:01:08Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Deploy | `.github/workflows/deploy.yml` | release | push | 48 | 0 | 0.6 | 0.8 | +18% |
| DNS | `.github/workflows/dns.yml` | ci | pull_request | 2 | 0 | 0.2 | 0.2 | too few runs |
| DNS | `.github/workflows/dns.yml` | ci | push | 1 | 0 | 0.2 | 0.3 | too few runs |

## Daily trend (oldest first, 2026-12-09 to 2026-12-29)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Deploy (push)
  - median: 0.5 . . . 0.4 . 0.4 . . 0.5 0.8 0.6 0.6 0.6 0.6 . . . . 0.7 0.7
  - failed: 0 . . . 0 . 0 . . 0 0 0 0 0 0 . . . . 0 0
- DNS (pull_request)
  - median: . . . . . . . . . . . 0.3 . . 0.2 . . . . . .
  - failed: . . . . . . . . . . . 0 . . 0 . . . . . .
- DNS (push)
  - median: . . . . . . . . . . . . . . 0.2 . . . . . .
  - failed: . . . . . . . . . . . . . . 0 . . . . . .

## Jobs (sampled runs with job detail)

### Deploy (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.4 | 0.5 | 7 |

Slowest steps of deploy: Deploy through a Docker context 0.4 (p90 0.5).

### DNS (pull_request, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| dns | 7 | 0.1 | 0.1 | 2 |

### DNS (push, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| dns | 4 | 0.1 | 0.2 | 2 |
