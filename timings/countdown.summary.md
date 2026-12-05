# CI timings: nvorkinn/countdown

Collected 2026-12-05T12:37:31Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 179 | 0 | 1.1 | 1.3 | -9% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 112 | 4 | 0.2 | 0.3 | +0% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 112 | 19 | 1.3 | 2.0 | +41% |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 101 | 0 | 0.5 | 0.7 | +23% |
| Lint | `.github/workflows/lint.yml` | ci | push | 66 | 0 | 0.2 | 0.3 | +7% |
| Tests | `.github/workflows/tests.yml` | ci | push | 66 | 1 | 1.3 | 1.8 | +14% |
| Release | `.github/workflows/release.yml` | release | other | 38 | 1 | 2.3 | 2.8 | -7% |
| Promote | `.github/workflows/promote.yml` | release | other | 4 | 0 | 1.8 | 55.2 | too few runs |

## Daily trend (oldest first, 2026-11-15 to 2026-12-05)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CodeQL (other)
  - median: 1.0 1.1 1.0 . 1.0 . 0.9 1.0 0.9 0.9 1.6 1.3 1.3 1.1 1.1 1.3 1.1 . 1.0 1.2 1.2
  - failed: 0 0 0 . 0 . 0 0 0 0 0 0 0 0 0 0 0 . 0 0 0
- Lint (pull_request)
  - median: 0.2 0.2 0.2 . 0.2 . 0.2 0.3 0.2 0.4 . 0.2 0.2 0.2 0.2 0.3 0.2 . 0.2 0.2 0.2
  - failed: 0 3 0 . 0 . 1 0 0 0 . 0 0 0 0 0 0 . 0 0 0
- Tests (pull_request)
  - median: 1.1 1.1 1.1 . 1.6 . 1.1 1.1 1.2 - . 1.3 1.1 1.2 1.0 1.2 1.2 . 1.2 1.6 1.7
  - failed: 1 0 3 . 1 . 0 2 0 4 . 1 0 0 2 0 1 . 0 2 2
- GitHub Advanced Security (other)
  - median: 0.5 0.5 0.6 . 0.5 . 0.5 0.5 0.6 0.6 . 0.5 0.4 0.5 0.6 0.5 0.5 . 0.5 0.5 0.6
  - failed: 0 0 0 . 0 . 0 0 0 0 . 0 0 0 0 0 0 . 0 0 0
- Lint (push)
  - median: 0.2 0.2 0.3 . 0.3 . 0.3 0.2 0.2 . . 2.2 0.3 0.2 0.2 0.2 0.3 . 0.3 0.2 0.2
  - failed: 0 0 0 . 0 . 0 0 0 . . 0 0 0 0 0 0 . 0 0 0
- Tests (push)
  - median: 1.2 1.1 1.2 . 1.8 . 1.2 1.4 1.6 . . 1.1 1.1 1.2 1.1 1.2 1.2 . 1.3 1.7 1.4
  - failed: 0 1 0 . 0 . 0 0 0 . . 0 0 0 0 0 0 . 0 0 0
- Release (other)
  - median: 2.9 2.3 2.3 . 2.4 . 2.5 2.3 2.5 2.2 . 1.2 . 2.3 2.5 2.4 2.5 . 2.3 2.1 2.5
  - failed: 0 0 0 . 0 . 0 1 0 0 . 0 . 0 0 0 0 . 0 0 0
- Promote (other)
  - median: . 1.9 . . . . . . . . . . . . . . 1.7 . . . .
  - failed: . 0 . . . . . . . . . . . . . . 0 . . . .

## Jobs (sampled runs with job detail)

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 12 | 1.9 | 2.1 | 0 |
| Analyze (python) | 20 | 1.1 | 1.2 | 2 |
| Analyze (actions) | 20 | 0.6 | 0.8 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.8 (p90 0.9); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| hadolint | 20 | 0.1 | 0.2 | 2 |
| zizmor | 20 | 0.1 | 0.2 | 2 |
| shellcheck | 20 | 0.1 | 0.2 | 2 |
| actionlint | 20 | 0.1 | 0.2 | 2 |

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| snapshots | 20 | 1.6 | 1.9 | 2 |
| test | 20 | 1.1 | 1.2 | 2 |
| renderer-image | 20 | 1.0 | 1.1 | 2 |
| providers-image | 20 | 0.9 | 1.0 | 2 |
| deptry | 20 | 0.2 | 0.2 | 2 |
| pre-commit | 20 | 0.2 | 0.3 | 2 |
| lint | 20 | 0.2 | 0.3 | 2 |
| ty | 20 | 0.2 | 0.2 | 2 |

Slowest steps of snapshots: Build image 0.9 (p90 1.2); Run snapshot tests 0.4 (p90 0.4); Set up Docker Buildx 0.1 (p90 0.2).

Slowest steps of test: Run tests 0.6 (p90 0.7); Install system dependencies 0.1 (p90 0.3).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

### GitHub Advanced Security (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 20 | 0.4 | 0.5 | 4 |

Slowest steps of github-advanced-security: Prepare Copilot (Linux) 0.1 (p90 0.1); Processing Request (Linux) 0.1 (p90 0.2).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| zizmor | 20 | 0.2 | 0.2 | 2 |
| hadolint | 20 | 0.1 | 0.2 | 2 |
| shellcheck | 20 | 0.1 | 0.2 | 2 |
| actionlint | 20 | 0.1 | 0.1 | 2 |

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| snapshots | 20 | 1.2 | 1.6 | 2 |
| test | 20 | 1.1 | 1.3 | 2 |
| renderer-image | 20 | 1.0 | 1.1 | 2 |
| providers-image | 20 | 0.9 | 1.0 | 2 |
| pre-commit | 20 | 0.2 | 0.2 | 2 |
| ty | 20 | 0.2 | 0.2 | 2 |
| deptry | 20 | 0.2 | 0.2 | 2 |
| lint | 20 | 0.2 | 0.3 | 2 |

Slowest steps of snapshots: Build image 0.5 (p90 1.0); Run snapshot tests 0.4 (p90 0.4); Set up Docker Buildx 0.1 (p90 0.2).

Slowest steps of test: Run tests 0.7 (p90 0.7); Install system dependencies 0.1 (p90 0.5).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (dev) / deploy (dev) | 20 | 1.0 | 1.1 | 2 |
| build renderer (linux/amd64) | 20 | 0.6 | 0.8 | 2 |
| build providers (linux/amd64) | 20 | 0.6 | 0.7 | 2 |
| build providers (linux/arm64) | 20 | 0.5 | 0.6 | 4 |
| build renderer (linux/arm64) | 20 | 0.5 | 0.7 | 4 |
| publish providers | 20 | 0.3 | 0.5 | 2 |
| publish renderer | 20 | 0.3 | 0.4 | 2 |
| build-python | 20 | 0.2 | 0.3 | 2 |
| release | 20 | 0.1 | 0.2 | 2 |
| verify-tag | 20 | 0.1 | 0.1 | 2 |

Slowest steps of deploy (dev) / deploy (dev): Deploy the renderers 0.4 (p90 0.5); Fetch the secrets from Vaultwarden 0.4 (p90 0.4); Join the tailnet 0.1 (p90 0.1).

Slowest steps of build renderer (linux/amd64): Build and push by digest 0.2 (p90 0.4); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of build providers (linux/amd64): Build and push by digest 0.2 (p90 0.3); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

### Promote (other, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod) | 4 | 1.0 | 1.1 | 4 |
| check | 4 | 0.1 | 0.2 | 2 |
| approve | 4 | 0.1 | 0.1 | 24 |

Slowest steps of deploy (prod) / deploy (prod): Deploy the renderers 0.6 (p90 0.9); Fetch the secrets from Vaultwarden 0.3 (p90 0.4).
