# CI timings: nvor-labs/countdown-api

Collected 2027-01-02T05:13:37Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 55 | 17 | 0.9 | 1.2 | +34% |
| Regenerate | `.github/workflows/regenerate.yml` | ci | pull_request | 47 | 0 | 0.7 | 1.0 | -9% |
| CI | `.github/workflows/ci.yml` | ci | push | 33 | 0 | 0.9 | 1.2 | +45% |
| Pages | `.github/workflows/pages.yml` | release | push | 33 | 0 | 0.5 | 0.7 | +28% |

## Daily trend (oldest first, 2026-12-13 to 2027-01-02)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: 0.8 1.2 0.8 . . . 0.9 . 0.9 1.0 . 0.9 0.8 . 1.1 0.8 1.1 0.9 1.2 1.2 1.1
  - failed: 1 0 0 . . . 0 . 0 0 . 0 0 . 0 1 7 5 0 3 0
- Regenerate (pull_request)
  - median: 0.5 . 0.6 . . . 0.7 . . 1.0 . 0.7 0.7 . 1.1 0.6 0.7 0.7 1.1 0.6 0.9
  - failed: 0 . 0 . . . 0 . . 0 . 0 0 . 0 0 0 0 0 0 0
- CI (push)
  - median: 0.9 . 0.8 . . . 0.9 . 1.2 0.9 . 0.8 0.9 . 1.2 0.9 0.9 0.9 1.3 0.7 1.4
  - failed: 0 . 0 . . . 0 . 0 0 . 0 0 . 0 0 0 0 0 0 0
- Pages (push)
  - median: 0.5 . 0.5 . . . 0.5 . 0.6 0.4 . 0.5 0.4 . 0.6 0.7 0.6 0.4 0.6 0.6 0.3
  - failed: 0 . 0 . . . 0 . 0 0 . 0 0 . 0 0 0 0 0 0 0

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 14 | 1.0 | 1.4 | 0 |
| build | 20 | 0.8 | 1.0 | 6 |

Slowest steps of build: Run actions/setup-go@v7 0.1 (p90 0.2); Test the contract 0.1 (p90 0.1); Check src/countdown_api, cpp/countdown_api and go/countdownapi are up to date with store.yaml 0.1 (p90 0.4).

### Regenerate (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 7 | 0.9 | 1.2 | 0 |
| regenerate | 20 | 0.6 | 0.7 | 6 |

Slowest steps of regenerate: Run actions/setup-go@v7 0.1 (p90 0.2); Regenerate src/countdown_api, cpp/countdown_api and go/countdownapi 0.1 (p90 0.1).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 20 | 0.7 | 1.1 | 6 |

Slowest steps of build: Run actions/setup-go@v7 0.1 (p90 0.2); Test the contract 0.1 (p90 0.1); Check src/countdown_api, cpp/countdown_api and go/countdownapi are up to date with store.yaml 0.1 (p90 0.3).

### Pages (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.3 | 0.5 | 8 |

Slowest steps of deploy: Run actions/deploy-pages@v5 0.1 (p90 0.1).
