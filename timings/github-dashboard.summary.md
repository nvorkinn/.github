# CI timings: nvorkinn/github-dashboard

Collected 2026-12-23T03:23:36Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Preview | `.github/workflows/preview.yml` | ci | pull_request | 83 | 0 | 0.4 | 0.7 | -52% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 47 | 1 | 0.2 | 0.5 | +100% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 47 | 3 | 0.6 | 0.7 | +42% |
| Lint | `.github/workflows/lint.yml` | ci | push | 35 | 0 | 0.2 | 0.3 | +108% |
| Preview | `.github/workflows/preview.yml` | ci | push | 35 | 0 | 0.5 | 0.6 | +12% |
| Tests | `.github/workflows/tests.yml` | ci | push | 35 | 0 | 0.6 | 0.7 | +3% |
| Release | `.github/workflows/release.yml` | release | other | 15 | 0 | 1.2 | 1.6 | +40% |
| Release | `.github/workflows/release.yml` | release | push | 12 | 0 | 1.1 | 1.6 | too few runs |

## Daily trend (oldest first, 2026-12-03 to 2026-12-23)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Preview (pull_request)
  - median: 0.3 0.5 0.2 0.3 0.3 0.3 . . 0.3 0.5 0.4 0.5 0.3 0.3 . . 0.5 . 0.6 . 0.6
  - failed: 0 0 0 0 0 0 . . 0 0 0 0 0 0 . . 0 . 0 . 0
- Lint (pull_request)
  - median: 0.2 0.2 0.2 0.2 0.2 0.2 . . 0.2 0.2 0.2 0.2 0.2 0.2 . . 0.5 . 0.4 . 0.5
  - failed: 0 1 0 0 0 0 . . 0 0 0 0 0 0 . . 0 . 0 . 0
- Tests (pull_request)
  - median: 0.6 0.5 0.5 0.5 0.5 0.6 . . 0.6 0.5 0.5 0.5 0.6 0.5 . . 0.6 . 0.7 . 0.7
  - failed: 0 2 0 0 0 0 . . 0 0 1 0 0 0 . . 0 . 0 . 0
- Lint (push)
  - median: 0.2 0.2 0.2 0.2 0.3 0.2 . . 0.2 0.3 0.2 . 0.2 0.2 . . 0.3 . 0.5 . 0.2
  - failed: 0 0 0 0 0 0 . . 0 0 0 . 0 0 . . 0 . 0 . 0
- Preview (push)
  - median: 0.5 0.5 0.5 0.4 0.5 0.5 . . 0.5 0.4 0.4 . 0.5 0.5 . . 0.5 . 0.6 . 0.5
  - failed: 0 0 0 0 0 0 . . 0 0 0 . 0 0 . . 0 . 0 . 0
- Tests (push)
  - median: 0.7 0.5 0.6 0.4 0.4 0.5 . . 0.7 0.5 0.5 . 0.7 0.4 . . 0.6 . 0.8 . 0.6
  - failed: 0 0 0 0 0 0 . . 0 0 0 . 0 0 . . 0 . 0 . 0
- Release (other)
  - median: 1.2 1.1 1.2 . 1.1 1.1 . . . 1.2 1.0 . 3.2 . . . 1.7 . . 1.5 .
  - failed: 0 0 0 . 0 0 . . . 0 0 . 0 . . . 0 . . 0 .
- Release (push)
  - median: 1.0 1.0 1.3 . . . . . . . . . . . . . . . . . .
  - failed: 0 0 0 . . . . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Preview (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 2 | 0.8 | 0.9 | 0 |
| build | 20 | 0.2 | 0.3 | 2 |
| deploy | 20 | 0.1 | 0.1 | 2 |
| remove | 20 | 0.0 | 0.1 | 0 |

Slowest steps of build: Run npm ci 0.1 (p90 0.1).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 5 | 0.7 | 0.7 | 0 |
| zizmor | 20 | 0.2 | 0.2 | 2 |
| actionlint | 20 | 0.1 | 0.1 | 2 |
| hadolint | 20 | 0.1 | 0.1 | 2 |

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 0.5 | 0.6 | 0 |
| test | 20 | 0.5 | 0.6 | 2 |
| image | 20 | 0.3 | 0.4 | 2 |
| check | 20 | 0.2 | 0.3 | 2 |

Slowest steps of test: Run npm test 0.2 (p90 0.3).

Slowest steps of image: Build 0.2 (p90 0.3).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| zizmor | 20 | 0.2 | 0.3 | 2 |
| hadolint | 20 | 0.1 | 0.1 | 2 |
| actionlint | 20 | 0.1 | 0.1 | 2 |

### Preview (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 20 | 0.2 | 0.4 | 2 |
| deploy | 20 | 0.1 | 0.1 | 3 |
| remove | 20 | 0.0 | 0.0 | 0 |

Slowest steps of build: Run npm ci 0.1 (p90 0.1).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 0.5 | 0.5 | 2 |
| image | 20 | 0.4 | 0.5 | 2 |
| check | 20 | 0.2 | 0.3 | 2 |

Slowest steps of test: Run npm test 0.2 (p90 0.3).

Slowest steps of image: Build 0.2 (p90 0.3).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 20 | 0.9 | 1.0 | 2 |
| deploy | 20 | 0.1 | 0.1 | 2 |
| github-release | 20 | 0.1 | 0.1 | 2 |
| tag | 20 | 0.1 | 0.1 | 2 |

Slowest steps of image: Build 0.2 (p90 0.3); Build and push 0.2 (p90 0.3); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2).

### Release (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 20 | 0.8 | 0.9 | 2 |
| deploy | 20 | 0.1 | 0.1 | 1 |
| tag | 20 | 0.0 | 0.1 | 2 |
| github-release | 20 | 0.0 | 0.0 | 0 |

Slowest steps of image: Build 0.2 (p90 0.3); Build and push 0.2 (p90 0.2); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2).
