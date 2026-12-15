# CI timings: nvorkinn/countdown-api

Collected 2026-12-15T03:30:10Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 85 | 18 | 0.7 | 1.0 | +14% |
| CI | `.github/workflows/ci.yml` | ci | push | 58 | 0 | 0.8 | 1.0 | -36% |
| Pages | `.github/workflows/pages.yml` | release | push | 58 | 4 | 0.4 | 0.7 | +17% |
| Regenerate | `.github/workflows/regenerate.yml` | ci | pull_request | 58 | 2 | 0.5 | 0.6 | +30% |

## Daily trend (oldest first, 2026-11-25 to 2026-12-15)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: 0.5 0.8 0.5 0.7 0.9 0.9 0.7 . 1.0 1.0 0.8 1.1 0.8 0.8 0.6 0.5 0.7 0.8 0.8 1.2 .
  - failed: 0 0 1 8 1 3 0 . 0 1 0 0 0 0 0 3 0 0 1 0 .
- CI (push)
  - median: . 0.6 0.6 0.8 0.7 1.0 1.0 . 0.9 0.8 0.9 1.1 1.0 0.8 0.6 0.6 0.7 0.5 0.9 . .
  - failed: . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0 0 0 0 . .
- Pages (push)
  - median: . 0.4 0.4 0.3 0.4 0.4 0.4 . 0.4 0.4 0.4 0.3 0.4 0.4 0.4 0.4 0.4 0.4 0.5 . .
  - failed: . 0 0 1 0 0 0 . 0 0 1 0 0 0 1 1 0 0 0 . .
- Regenerate (pull_request)
  - median: . . 0.3 0.4 0.3 0.4 . . . 0.4 0.4 . . 0.4 0.5 0.5 0.6 0.8 0.5 . .
  - failed: . . 0 1 0 1 . . . 0 0 . . 0 0 0 0 0 0 . .

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 14 | 0.9 | 1.2 | 0 |
| build | 20 | 0.7 | 0.8 | 2 |

Slowest steps of build: Run actions/setup-go@v6 0.1 (p90 0.1); Check src/countdown_api, cpp/countdown_api and go/countdownapi are up to date with store.yaml 0.1 (p90 0.1); Check src/countdown_api and cpp/countdown_api are up to date with store.yaml 0.1 (p90 0.1).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 20 | 0.6 | 0.8 | 2 |

Slowest steps of build: Run actions/setup-go@v6 0.1 (p90 0.1); Check src/countdown_api, cpp/countdown_api and go/countdownapi are up to date with store.yaml 0.1 (p90 0.1); Check src/countdown_api and cpp/countdown_api are up to date with store.yaml 0.1 (p90 0.1).

### Pages (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.3 | 0.5 | 3 |

Slowest steps of deploy: Run actions/deploy-pages@v5 0.1 (p90 0.1).

### Regenerate (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 7 | 0.8 | 0.9 | 0 |
| regenerate | 20 | 0.5 | 0.6 | 2 |

Slowest steps of regenerate: Run actions/setup-go@v6 0.1 (p90 0.1); Regenerate src/countdown_api, cpp/countdown_api and go/countdownapi 0.1 (p90 0.1); Regenerate src/countdown_api and cpp/countdown_api 0.1 (p90 0.1).
