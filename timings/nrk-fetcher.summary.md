# CI timings: nvorkinn/nrk-fetcher

Collected 2026-12-09T16:51:15Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 7 | 0 | 0.2 | 0.3 | too few runs |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 7 | 0 | 1.1 | 1.2 | too few runs |
| Lint | `.github/workflows/lint.yml` | ci | push | 6 | 0 | 0.2 | 0.3 | too few runs |
| Tests | `.github/workflows/tests.yml` | ci | push | 6 | 0 | 1.1 | 1.3 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 3 | 0 | 1.7 | 1.9 | too few runs |

## Daily trend (oldest first, 2026-11-19 to 2026-12-09)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Lint (pull_request)
  - median: . . 0.3 . 0.2 . . . . . . 0.2 . . . 0.6 0.2 . . . .
  - failed: . . 0 . 0 . . . . . . 0 . . . 0 0 . . . .
- Tests (pull_request)
  - median: . . 1.1 . 1.1 . . . . . . 1.2 . . . 1.6 1.2 . . . .
  - failed: . . 0 . 0 . . . . . . 0 . . . 0 0 . . . .
- Lint (push)
  - median: . . 0.2 . 0.2 . . . . . . 0.2 . . . 0.2 0.4 . . . .
  - failed: . . 0 . 0 . . . . . . 0 . . . 0 0 . . . .
- Tests (push)
  - median: . . 1.2 . 1.1 . . . . . . 1.1 . . . 1.3 0.9 . . . .
  - failed: . . 0 . 0 . . . . . . 0 . . . 0 0 . . . .
- Release (other)
  - median: . . . . . . . . . 1.6 . 1.9 . . . 1.7 . . . . .
  - failed: . . . . . . . . . 0 . 0 . . . 0 . . . . .

## Jobs (sampled runs with job detail)

### Lint (pull_request, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 5 | 1.3 | 1.3 | 0 |
| zizmor | 8 | 0.2 | 0.2 | 2 |
| actionlint | 8 | 0.1 | 0.1 | 2 |
| hadolint | 8 | 0.1 | 0.1 | 2 |

### Tests (pull_request, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 3 | 1.2 | 2.6 | 0 |
| image | 8 | 1.0 | 1.2 | 2 |
| test | 8 | 0.2 | 0.3 | 2 |
| check | 8 | 0.2 | 0.3 | 2 |

Slowest steps of image: Build 0.9 (p90 0.9); Start and check 0.1 (p90 0.1).

Slowest steps of test: Run uv run pytest 0.1 (p90 0.1).

### Lint (push, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| zizmor | 7 | 0.2 | 0.2 | 2 |
| actionlint | 7 | 0.1 | 0.1 | 2 |
| hadolint | 7 | 0.1 | 0.1 | 2 |

### Tests (push, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 7 | 1.0 | 1.2 | 2 |
| test | 7 | 0.2 | 0.3 | 2 |
| check | 7 | 0.1 | 0.2 | 2 |

Slowest steps of image: Build 0.9 (p90 1.0); Start and check 0.1 (p90 0.1).

### Release (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 3 | 1.5 | 1.6 | 2 |
| github-release | 3 | 0.1 | 0.1 | 2 |
| tag | 3 | 0.1 | 0.1 | 2 |

Slowest steps of image: Build 0.8 (p90 1.0); Build and push 0.3 (p90 0.3); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2).
