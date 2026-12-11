# CI timings: nvorkinn/media-stack

Collected 2026-12-11T19:40:38Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Deploy | `.github/workflows/deploy.yml` | release | push | 6 | 1 | 0.2 | 1.0 | too few runs |
| Deploy | `.github/workflows/deploy.yml` | release | other | 2 | 0 | 0.7 | 1.1 | too few runs |

## Daily trend (oldest first, 2026-11-21 to 2026-12-11)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Deploy (push)
  - median: . . . . . . . . . . 0.2 . . . 0.2 . 1.0 . . . .
  - failed: . . . . . . . . . . 1 . . . 0 . 0 . . . .
- Deploy (other)
  - median: . . . . . . . . . . 1.1 . . 0.2 . . . . . . .
  - failed: . . . . . . . . . . 0 . . 0 . . . . . . .

## Jobs (sampled runs with job detail)

### Deploy (push, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 5 | 0.2 | 0.9 | 2 |

### Deploy (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 2 | 0.6 | 1.0 | 2 |

Slowest steps of deploy: Deploy 0.4 (p90 0.9).
