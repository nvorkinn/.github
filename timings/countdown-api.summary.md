# CI timings: nvor-labs/countdown-api

Collected 2026-12-25T03:24:13Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 61 | 4 | 0.8 | 1.0 | -2% |
| CI | `.github/workflows/ci.yml` | ci | push | 50 | 0 | 0.7 | 1.0 | +10% |
| Pages | `.github/workflows/pages.yml` | release | push | 50 | 3 | 0.5 | 0.7 | +11% |
| Regenerate | `.github/workflows/regenerate.yml` | ci | pull_request | 41 | 0 | 0.6 | 0.9 | +26% |

## Daily trend (oldest first, 2026-12-05 to 2026-12-25)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: 0.8 1.1 0.8 0.8 0.6 0.5 0.7 0.8 0.8 1.2 0.8 . . . 0.9 . 0.9 1.0 . 0.9 0.8
  - failed: 0 0 0 0 0 3 0 0 1 0 0 . . . 0 . 0 0 . 0 0
- CI (push)
  - median: 0.9 1.1 1.0 0.8 0.6 0.6 0.7 0.5 0.9 . 0.8 . . . 0.9 . 1.2 0.9 . 0.8 .
  - failed: 0 0 0 0 0 0 0 0 0 . 0 . . . 0 . 0 0 . 0 .
- Pages (push)
  - median: 0.4 0.3 0.4 0.4 0.4 0.4 0.4 0.4 0.5 . 0.5 . . . 0.5 . 0.6 0.4 . 0.5 .
  - failed: 1 0 0 0 1 1 0 0 0 . 0 . . . 0 . 0 0 . 0 .
- Regenerate (pull_request)
  - median: 0.4 . . 0.4 0.5 0.5 0.6 0.8 0.5 . 0.6 . . . 0.7 . . 1.0 . 0.7 0.7
  - failed: 0 . . 0 0 0 0 0 0 . 0 . . . 0 . . 0 . 0 0

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 11 | 0.8 | 1.2 | 0 |
| build | 20 | 0.8 | 1.0 | 4 |

Slowest steps of build: Run actions/setup-go@v7 0.1 (p90 0.1); Run actions/setup-go@v6 0.1 (p90 0.2); Check src/countdown_api, cpp/countdown_api and go/countdownapi are up to date with store.yaml 0.1 (p90 0.1); Test the contract 0.1 (p90 0.2).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 20 | 0.7 | 0.9 | 2 |

Slowest steps of build: Run actions/setup-go@v7 0.1 (p90 0.2); Run actions/setup-go@v6 0.1 (p90 0.1); Test the contract 0.1 (p90 0.1); Check src/countdown_api, cpp/countdown_api and go/countdownapi are up to date with store.yaml 0.1 (p90 0.1).

### Pages (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.3 | 0.6 | 5 |

Slowest steps of deploy: Run actions/deploy-pages@v5 0.1 (p90 0.1).

### Regenerate (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 11 | 0.9 | 1.3 | 0 |
| regenerate | 20 | 0.6 | 0.8 | 2 |

Slowest steps of regenerate: Run actions/setup-go@v6 0.1 (p90 0.1); Run actions/setup-go@v7 0.1 (p90 0.2); Regenerate src/countdown_api, cpp/countdown_api and go/countdownapi 0.1 (p90 0.1); Install openapi-codegen, ruff, openapi-typescript and openapi-generator 0.1 (p90 0.1).
