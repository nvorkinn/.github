# CI timings: nvor-labs/media-stack

Collected 2027-01-01T03:26:23Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Deploy | `.github/workflows/deploy.yml` | release | other | 8 | 1 | 0.2 | 1.1 | too few runs |
| Deploy | `.github/workflows/deploy.yml` | release | push | 6 | 0 | 0.2 | 1.0 | too few runs |
| CI | `.github/workflows/ci.yml` | ci | pull_request | 3 | 0 | 0.3 | 0.3 | too few runs |

## Daily trend (oldest first, 2026-12-12 to 2027-01-01)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Deploy (other)
  - median: 0.8 0.2 . . . . . 1.1 . . 0.2 . . . . - - . . . .
  - failed: 0 0 . . . . . 0 . . 1 . . . . 0 0 . . . .
- Deploy (push)
  - median: 0.4 0.2 . . . . . 0.7 . 0.2 . . . . . . . . . . .
  - failed: 0 0 . . . . . 0 . 0 . . . . . . . . . . .
- CI (pull_request)
  - median: . . . . . . . . . . . . . . . . 0.3 . . 0.2 0.3
  - failed: . . . . . . . . . . . . . . . . 0 . . 0 0

## Jobs (sampled runs with job detail)

### Deploy (other, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 7 | 0.2 | 1.0 | 2 |

### Deploy (push, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 11 | 0.2 | 0.9 | 2 |

### CI (pull_request, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Manifests | 3 | 0.2 | 0.2 | 5 |

Slowest steps of Manifests: kubeconform (what Kustomize builds against the Kubernetes schemas) 0.1 (p90 0.2).
