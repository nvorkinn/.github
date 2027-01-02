# CI timings: nvor-labs/github-dashboard

Collected 2027-01-02T03:23:04Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Preview | `.github/workflows/preview.yml` | ci | pull_request | 67 | 0 | 0.5 | 0.9 | -23% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 38 | 0 | 0.3 | 0.5 | -48% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 38 | 2 | 0.6 | 0.8 | -34% |
| Lint | `.github/workflows/lint.yml` | ci | push | 29 | 0 | 0.3 | 0.5 | -38% |
| Preview | `.github/workflows/preview.yml` | ci | push | 29 | 0 | 0.5 | 0.9 | -26% |
| Tests | `.github/workflows/tests.yml` | ci | push | 29 | 0 | 0.6 | 0.7 | +14% |
| Release | `.github/workflows/release.yml` | release | other | 16 | 1 | 1.2 | 1.6 | +10% |
| Release | `.github/workflows/release.yml` | release | push | 0 | 0 | 1.1 | 1.6 | too few runs |

## Daily trend (oldest first, 2026-12-13 to 2027-01-02)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Preview (pull_request)
  - median: 0.4 0.5 0.3 0.3 . . 0.5 . 0.6 . 0.5 . 0.4 0.5 0.5 0.7 0.5 0.5 0.7 0.3 0.4
  - failed: 0 0 0 0 . . 0 . 0 . 0 . 0 0 0 0 0 0 0 0 0
- Lint (pull_request)
  - median: 0.2 0.2 0.2 0.2 . . 0.5 . 0.4 . 0.5 . 0.2 0.3 0.3 0.3 0.5 0.3 0.3 0.3 0.2
  - failed: 0 0 0 0 . . 0 . 0 . 0 . 0 0 0 0 0 0 0 0 0
- Tests (pull_request)
  - median: 0.5 0.5 0.6 0.5 . . 0.6 . 0.7 . 0.6 . 0.7 0.8 0.6 0.7 0.7 0.6 0.9 0.6 0.5
  - failed: 1 0 0 0 . . 0 . 0 . 1 . 0 0 0 0 0 0 0 0 0
- Lint (push)
  - median: 0.2 . 0.2 0.2 . . 0.3 . 0.5 . 0.4 . 0.2 0.6 0.5 0.4 0.6 0.3 0.3 0.2 0.2
  - failed: 0 . 0 0 . . 0 . 0 . 0 . 0 0 0 0 0 0 0 0 0
- Preview (push)
  - median: 0.4 . 0.5 0.5 . . 0.5 . 0.6 . 0.5 . 0.5 1.0 0.6 0.9 0.8 0.9 0.6 0.4 0.4
  - failed: 0 . 0 0 . . 0 . 0 . 0 . 0 0 0 0 0 0 0 0 0
- Tests (push)
  - median: 0.5 . 0.7 0.4 . . 0.6 . 0.8 . 0.5 . 0.7 0.6 0.5 0.7 0.6 0.6 0.7 0.6 0.7
  - failed: 0 . 0 0 . . 0 . 0 . 0 . 0 0 0 0 0 0 0 0 0
- Release (other)
  - median: 1.0 . 3.2 . . . 1.7 . . 1.5 . . . . 0.2 1.4 1.6 1.4 . 1.4 1.6
  - failed: 0 . 0 . . . 0 . . 0 . . . . 1 0 0 0 . 0 0
- Release (push)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Preview (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 0.8 | 1.2 | 0 |
| build | 20 | 0.1 | 0.3 | 1 |
| deploy | 20 | 0.1 | 0.2 | 1 |
| remove | 20 | 0.0 | 0.1 | 0 |

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 0.8 | 1.1 | 0 |
| zizmor | 20 | 0.2 | 0.2 | 6 |
| actionlint | 20 | 0.1 | 0.1 | 6 |
| hadolint | 20 | 0.1 | 0.1 | 6 |

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 0.7 | 0.8 | 0 |
| test | 20 | 0.5 | 0.6 | 6 |
| image | 20 | 0.4 | 0.4 | 6 |
| check | 20 | 0.3 | 0.3 | 6 |

Slowest steps of test: Run npm test 0.2 (p90 0.3); Run npm ci 0.1 (p90 0.1).

Slowest steps of image: Build 0.3 (p90 0.3).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| zizmor | 20 | 0.2 | 0.2 | 6 |
| actionlint | 20 | 0.1 | 0.1 | 6 |
| hadolint | 20 | 0.1 | 0.1 | 6 |

### Preview (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 20 | 0.2 | 0.3 | 6 |
| deploy | 20 | 0.1 | 0.1 | 6 |
| remove | 20 | 0.0 | 0.0 | 0 |

Slowest steps of build: Run npm ci 0.1 (p90 0.1).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 0.4 | 0.6 | 6 |
| image | 20 | 0.4 | 0.4 | 6 |
| check | 20 | 0.3 | 0.3 | 7 |

Slowest steps of test: Run npm test 0.2 (p90 0.3); Run npm ci 0.1 (p90 0.1).

Slowest steps of image: Build 0.3 (p90 0.3).

Slowest steps of check: Run npm ci 0.1 (p90 0.1).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 20 | 0.9 | 1.0 | 2 |
| deploy / bump | 9 | 0.1 | 0.2 | 2 |
| deploy | 11 | 0.1 | 0.1 | 2 |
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
