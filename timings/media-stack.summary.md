# CI timings: nvor-labs/media-stack

Collected 2026-12-23T03:23:36Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Deploy | `.github/workflows/deploy.yml` | release | push | 9 | 0 | 0.2 | 1.0 | too few runs |
| Deploy | `.github/workflows/deploy.yml` | release | other | 7 | 1 | 0.2 | 1.1 | too few runs |

## Daily trend (oldest first, 2026-12-03 to 2026-12-23)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Deploy (push)
  - median: . . 0.2 . 1.0 . . . . 0.4 0.2 . . . . . 0.7 . 0.2 . .
  - failed: . . 0 . 0 . . . . 0 0 . . . . . 0 . 0 . .
- Deploy (other)
  - median: . 0.2 . . . . . . . 0.8 0.2 . . . . . 1.1 . . 0.2 .
  - failed: . 0 . . . . . . . 0 0 . . . . . 0 . . 1 .

## Jobs (sampled runs with job detail)

### Deploy (push, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 11 | 0.2 | 0.9 | 2 |

### Deploy (other, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 7 | 0.2 | 1.0 | 2 |
