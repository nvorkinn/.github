# CI timings: nvorkinn/countdown

Collected 2026-12-09T16:51:15Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 174 | 0 | 1.1 | 1.2 | +7% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 110 | 4 | 0.2 | 2.6 | +1236% (regression) |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 110 | 23 | 1.3 | 2.0 | +219% (regression) |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 96 | 0 | 0.6 | 0.7 | +15% |
| Lint | `.github/workflows/lint.yml` | ci | push | 62 | 0 | 0.2 | 0.3 | +71% |
| Tests | `.github/workflows/tests.yml` | ci | push | 62 | 0 | 1.3 | 1.8 | -12% |
| Release | `.github/workflows/release.yml` | release | other | 30 | 1 | 2.3 | 2.8 | +17% |
| Promote | `.github/workflows/promote.yml` | release | other | 2 | 0 | 1.9 | 55.2 | too few runs |

## Daily trend (oldest first, 2026-11-19 to 2026-12-09)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CodeQL (other)
  - median: 1.0 . 0.9 1.0 0.9 0.9 1.6 1.3 1.3 1.1 1.1 1.3 1.1 . 1.0 1.2 1.1 1.1 1.1 1.2 1.2
  - failed: 0 . 0 0 0 0 0 0 0 0 0 0 0 . 0 0 0 0 0 0 0
- Lint (pull_request)
  - median: 0.2 . 0.2 0.3 0.2 0.4 . 0.2 0.2 0.2 0.2 0.3 0.2 . 0.2 0.2 0.2 0.2 0.2 2.9 2.9
  - failed: 0 . 1 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 3 0 0
- Tests (pull_request)
  - median: 1.6 . 1.1 1.1 1.2 - . 1.3 1.1 1.2 1.0 1.2 1.2 . 1.2 1.6 1.3 1.2 1.3 2.6 4.2
  - failed: 1 . 0 2 0 4 . 1 0 0 2 0 1 . 0 2 2 0 6 2 0
- GitHub Advanced Security (other)
  - median: 0.5 . 0.5 0.5 0.6 0.6 . 0.5 0.4 0.5 0.6 0.5 0.5 . 0.5 0.5 0.6 0.5 0.6 0.7 .
  - failed: 0 . 0 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 0 0 .
- Lint (push)
  - median: 0.3 . 0.3 0.2 0.2 . . 2.2 0.3 0.2 0.2 0.2 0.3 . 0.3 0.2 0.2 0.2 0.3 1.5 .
  - failed: 0 . 0 0 0 . . 0 0 0 0 0 0 . 0 0 0 0 0 0 .
- Tests (push)
  - median: 1.8 . 1.2 1.4 1.6 . . 1.1 1.1 1.2 1.1 1.2 1.2 . 1.3 1.7 1.3 1.2 1.3 3.1 .
  - failed: 0 . 0 0 0 . . 0 0 0 0 0 0 . 0 0 0 0 0 0 .
- Release (other)
  - median: 2.4 . 2.5 2.3 2.5 2.2 . 1.2 . 2.3 2.5 2.4 2.5 . 2.3 2.1 2.4 . 2.7 4.2 .
  - failed: 0 . 0 1 0 0 . 0 . 0 0 0 0 . 0 0 0 . 0 0 .
- Promote (other)
  - median: . . . . . . . . . . . . 1.7 . . . . . . 2.1 .
  - failed: . . . . . . . . . . . . 0 . . . . . . 0 .

## Jobs (sampled runs with job detail)

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 11 | 1.4 | 4.3 | 0 |
| Analyze (python) | 20 | 1.1 | 1.2 | 2 |
| Analyze (actions) | 20 | 0.6 | 0.8 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.7 (p90 0.9); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 11 | 0.4 | 3.1 | 2 |
| zizmor | 9 | 0.2 | 0.2 | 2 |
| hadolint | 9 | 0.1 | 0.2 | 2 |
| shellcheck | 9 | 0.1 | 0.1 | 2 |
| actionlint | 9 | 0.1 | 0.1 | 2 |

Slowest steps of lint: Install dependencies 1.1 (p90 2.7).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| snapshots | 20 | 1.2 | 3.7 | 2 |
| test | 20 | 1.1 | 3.2 | 2 |
| renderer-image | 20 | 1.0 | 1.2 | 2 |
| providers-image | 20 | 0.9 | 1.0 | 2 |
| deptry | 12 | 0.2 | 0.3 | 2 |
| ty | 12 | 0.2 | 0.2 | 2 |
| pre-commit | 12 | 0.2 | 0.2 | 2 |
| lint | 12 | 0.2 | 0.2 | 2 |

Slowest steps of snapshots: Build image 0.4 (p90 2.9); Run snapshot tests 0.4 (p90 0.4); Set up Docker Buildx 0.1 (p90 0.1).

Slowest steps of test: Run tests 0.7 (p90 0.8); Install system dependencies 0.1 (p90 0.3).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

### GitHub Advanced Security (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 20 | 0.5 | 0.6 | 3 |

Slowest steps of github-advanced-security: Processing Request (Linux) 0.2 (p90 0.3); Prepare Copilot (Linux) 0.1 (p90 0.1).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 7 | 0.3 | 0.3 | 2 |
| zizmor | 13 | 0.2 | 0.2 | 2 |
| hadolint | 13 | 0.1 | 0.2 | 2 |
| shellcheck | 13 | 0.1 | 0.1 | 2 |
| actionlint | 13 | 0.1 | 0.1 | 2 |

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| snapshots | 20 | 1.2 | 1.6 | 2 |
| test | 20 | 1.1 | 1.2 | 2 |
| renderer-image | 20 | 0.9 | 1.1 | 2 |
| providers-image | 20 | 0.8 | 1.0 | 2 |
| ty | 14 | 0.2 | 0.2 | 2 |
| deptry | 14 | 0.2 | 0.2 | 2 |
| lint | 14 | 0.2 | 0.2 | 2 |
| pre-commit | 14 | 0.2 | 0.2 | 2 |

Slowest steps of snapshots: Build image 0.5 (p90 1.1); Run snapshot tests 0.4 (p90 0.4); Set up Docker Buildx 0.1 (p90 0.2); Pull image 0.1 (p90 0.1).

Slowest steps of test: Run tests 0.7 (p90 0.8); Install system dependencies 0.2 (p90 0.4).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (dev) / deploy (dev) | 20 | 0.9 | 1.1 | 2 |
| build renderer (linux/amd64) | 20 | 0.6 | 0.8 | 2 |
| build providers (linux/amd64) | 20 | 0.6 | 0.7 | 2 |
| build renderer (linux/arm64) | 20 | 0.6 | 0.8 | 4 |
| build providers (linux/arm64) | 20 | 0.5 | 0.7 | 4 |
| publish renderer | 20 | 0.3 | 0.4 | 2 |
| publish providers | 20 | 0.3 | 0.5 | 2 |
| release | 20 | 0.2 | 0.2 | 2 |
| build-python | 20 | 0.2 | 0.3 | 2 |
| verify-tag | 20 | 0.1 | 0.1 | 2 |

Slowest steps of deploy (dev) / deploy (dev): Deploy the renderers 0.4 (p90 0.6); Fetch the secrets from Vaultwarden 0.4 (p90 0.4); Join the tailnet 0.1 (p90 0.1).

Slowest steps of build renderer (linux/amd64): Build and push by digest 0.2 (p90 0.5); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of build providers (linux/amd64): Build and push by digest 0.2 (p90 0.3); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

### Promote (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod) | 5 | 1.1 | 1.7 | 4 |
| check | 5 | 0.1 | 0.2 | 2 |
| approve | 5 | 0.1 | 0.1 | 19 |

Slowest steps of deploy (prod) / deploy (prod): Deploy the renderers 0.6 (p90 1.6); Fetch the secrets from Vaultwarden 0.3 (p90 0.4).
