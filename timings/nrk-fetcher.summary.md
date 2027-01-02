# CI timings: nvorkinn/nrk-fetcher

Collected 2027-01-02T05:13:37Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 8 | 1 | 0.3 | 0.3 | too few runs |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 8 | 0 | 1.2 | 1.5 | -1% |
| Lint | `.github/workflows/lint.yml` | ci | push | 7 | 0 | 0.2 | 0.3 | too few runs |
| Tests | `.github/workflows/tests.yml` | ci | push | 7 | 0 | 1.1 | 1.3 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 1 | 0 | 1.8 | 2.6 | too few runs |

## Daily trend (oldest first, 2026-12-13 to 2027-01-02)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Lint (pull_request)
  - median: . . . . . . . . . . . . . . . 0.3 . 0.3 0.3 0.2 .
  - failed: . . . . . . . . . . . . . . . 1 . 0 0 0 .
- Tests (pull_request)
  - median: . . . . . . . . . . . . . . . 1.2 . 1.2 1.1 1.2 .
  - failed: . . . . . . . . . . . . . . . 0 . 0 0 0 .
- Lint (push)
  - median: . . . . . . . . . . . . . . . 0.3 . 0.3 0.2 0.2 .
  - failed: . . . . . . . . . . . . . . . 0 . 0 0 0 .
- Tests (push)
  - median: . . . . . . . . . . . . . . . 1.2 . 1.2 1.0 1.0 .
  - failed: . . . . . . . . . . . . . . . 0 . 0 0 0 .
- Release (other)
  - median: . . . . . . . . . . . . . . . 2.6 . . . . .
  - failed: . . . . . . . . . . . . . . . 0 . . . . .

## Jobs (sampled runs with job detail)

### Lint (pull_request, 15 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 11 | 1.3 | 1.3 | 0 |
| zizmor | 15 | 0.2 | 0.2 | 2 |
| actionlint | 15 | 0.1 | 0.1 | 3 |
| hadolint | 15 | 0.1 | 0.1 | 2 |

### Tests (pull_request, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 5 | 1.2 | 2.6 | 0 |
| image | 16 | 1.1 | 1.4 | 3 |
| test | 16 | 0.2 | 0.3 | 4 |
| check | 16 | 0.2 | 0.3 | 4 |

Slowest steps of image: Build 0.9 (p90 1.1); Start and check 0.1 (p90 0.1).

### Lint (push, 14 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| zizmor | 14 | 0.1 | 0.2 | 2 |
| actionlint | 14 | 0.1 | 0.1 | 2 |
| hadolint | 14 | 0.1 | 0.1 | 2 |

### Tests (push, 14 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 14 | 1.0 | 1.2 | 2 |
| test | 14 | 0.2 | 0.3 | 3 |
| check | 14 | 0.2 | 0.2 | 2 |

Slowest steps of image: Build 0.9 (p90 1.0); Start and check 0.1 (p90 0.1).

### Release (other, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 4 | 1.6 | 2.1 | 2 |
| github-release | 4 | 0.1 | 0.1 | 2 |
| tag | 4 | 0.1 | 0.1 | 2 |

Slowest steps of image: Build 0.9 (p90 1.1); Build and push 0.3 (p90 0.3); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2).
