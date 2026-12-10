# CI timings: nvorkinn/countdown

Collected 2026-12-10T03:07:25Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 173 | 0 | 1.2 | 1.3 | +19% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 107 | 4 | 0.3 | 3.4 | +1371% (regression) |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 107 | 22 | 1.3 | 4.2 | +208% (regression) |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 93 | 0 | 0.6 | 0.7 | -3% |
| Lint | `.github/workflows/lint.yml` | ci | push | 64 | 0 | 0.2 | 2.6 | +1057% (regression) |
| Tests | `.github/workflows/tests.yml` | ci | push | 64 | 0 | 1.3 | 3.5 | +174% (regression) |
| Release | `.github/workflows/release.yml` | release | other | 28 | 1 | 2.3 | 3.4 | +85% (regression) |
| Promote | `.github/workflows/promote.yml` | release | other | 3 | 0 | 1.8 | 2.1 | too few runs |

## Daily trend (oldest first, 2026-11-20 to 2026-12-10)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CodeQL (other)
  - median: . 0.9 1.0 0.9 0.9 1.6 1.3 1.3 1.1 1.1 1.3 1.1 . 1.0 1.2 1.1 1.1 1.1 1.2 1.2 1.3
  - failed: . 0 0 0 0 0 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0
- Lint (pull_request)
  - median: . 0.2 0.3 0.2 0.4 . 0.2 0.2 0.2 0.2 0.3 0.2 . 0.2 0.2 0.2 0.2 0.2 2.9 3.1 3.2
  - failed: . 1 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 3 0 0 0
- Tests (pull_request)
  - median: . 1.1 1.1 1.2 - . 1.3 1.1 1.2 1.0 1.2 1.2 . 1.2 1.6 1.3 1.2 1.3 2.6 4.3 4.0
  - failed: . 0 2 0 4 . 1 0 0 2 0 1 . 0 2 2 0 6 2 0 0
- GitHub Advanced Security (other)
  - median: . 0.5 0.5 0.6 0.6 . 0.5 0.4 0.5 0.6 0.5 0.5 . 0.5 0.5 0.6 0.5 0.6 0.7 0.6 0.6
  - failed: . 0 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0
- Lint (push)
  - median: . 0.3 0.2 0.2 . . 2.2 0.3 0.2 0.2 0.2 0.3 . 0.3 0.2 0.2 0.2 0.3 1.5 3.0 2.7
  - failed: . 0 0 0 . . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0
- Tests (push)
  - median: . 1.2 1.4 1.6 . . 1.1 1.1 1.2 1.1 1.2 1.2 . 1.3 1.7 1.3 1.2 1.3 3.1 4.8 3.5
  - failed: . 0 0 0 . . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0
- Release (other)
  - median: . 2.5 2.3 2.5 2.2 . 1.2 . 2.3 2.5 2.4 2.5 . 2.3 2.1 2.4 . 2.7 4.2 5.0 4.5
  - failed: . 0 1 0 0 . 0 . 0 0 0 0 . 0 0 0 . 0 0 0 0
- Promote (other)
  - median: . . . . . . . . . . . 1.7 . . . . . . 2.1 0.7 .
  - failed: . . . . . . . . . . . 0 . . . . . . 0 0 .

## Jobs (sampled runs with job detail)

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 12 | 4.0 | 4.6 | 0 |
| Analyze (python) | 20 | 1.1 | 1.3 | 2 |
| Analyze (actions) | 20 | 0.6 | 0.7 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.8 (p90 0.9); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 18 | 2.7 | 3.4 | 2 |
| zizmor | 2 | 0.2 | 0.2 | 2 |
| hadolint | 2 | 0.1 | 0.2 | 2 |
| shellcheck | 2 | 0.1 | 0.1 | 2 |
| actionlint | 2 | 0.1 | 0.1 | 2 |

Slowest steps of lint: Install dependencies 2.4 (p90 3.0).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 2.2 | 3.9 | 2 |
| snapshots | 20 | 1.2 | 4.2 | 2 |
| renderer-image | 20 | 1.0 | 1.1 | 2 |
| providers-image | 20 | 0.9 | 1.0 | 2 |
| pre-commit | 5 | 0.2 | 0.2 | 2 |
| lint | 5 | 0.2 | 0.2 | 2 |
| ty | 5 | 0.2 | 0.2 | 2 |
| deptry | 5 | 0.1 | 0.2 | 2 |

Slowest steps of test: Install dependencies 1.1 (p90 2.9); Run tests 0.7 (p90 0.8); Install system dependencies 0.2 (p90 0.3).

Slowest steps of snapshots: Build image 0.5 (p90 3.4); Run snapshot tests 0.4 (p90 0.4); Set up Docker Buildx 0.1 (p90 0.1).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.3); Scan image 0.2 (p90 0.2).

### GitHub Advanced Security (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 20 | 0.5 | 0.6 | 3 |

Slowest steps of github-advanced-security: Processing Request (Linux) 0.2 (p90 0.3); Prepare Copilot (Linux) 0.1 (p90 0.1).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 13 | 0.3 | 2.9 | 2 |
| zizmor | 7 | 0.2 | 0.2 | 2 |
| hadolint | 7 | 0.1 | 0.1 | 2 |
| shellcheck | 7 | 0.1 | 0.1 | 2 |
| actionlint | 7 | 0.1 | 0.1 | 2 |

Slowest steps of lint: Install dependencies 1.1 (p90 2.4).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 1.2 | 3.4 | 2 |
| snapshots | 20 | 1.0 | 4.8 | 2 |
| renderer-image | 20 | 1.0 | 1.2 | 2 |
| providers-image | 20 | 0.8 | 1.1 | 2 |
| ty | 8 | 0.2 | 0.2 | 2 |
| deptry | 8 | 0.2 | 0.2 | 2 |
| lint | 8 | 0.2 | 0.2 | 2 |
| pre-commit | 8 | 0.2 | 0.2 | 2 |

Slowest steps of test: Run tests 0.7 (p90 0.8); Install system dependencies 0.2 (p90 0.3).

Slowest steps of snapshots: Run snapshot tests 0.4 (p90 0.4); Build image 0.4 (p90 4.0); Pull image 0.1 (p90 0.2); Set up Docker Buildx 0.1 (p90 0.2).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.2); Scan image 0.2 (p90 0.3).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (dev) / deploy (dev) | 20 | 0.9 | 1.1 | 2 |
| build renderer (linux/amd64) | 20 | 0.6 | 0.9 | 2 |
| build providers (linux/amd64) | 20 | 0.6 | 0.8 | 2 |
| build renderer (linux/arm64) | 20 | 0.6 | 0.8 | 4 |
| build providers (linux/arm64) | 20 | 0.5 | 0.7 | 4 |
| publish renderer | 20 | 0.3 | 0.4 | 2 |
| publish providers | 20 | 0.3 | 0.5 | 2 |
| build-python | 20 | 0.2 | 2.1 | 2 |
| release | 20 | 0.2 | 0.2 | 2 |
| verify-tag | 20 | 0.1 | 0.1 | 2 |

Slowest steps of deploy (dev) / deploy (dev): Deploy the renderers 0.4 (p90 0.6); Fetch the secrets from Vaultwarden 0.4 (p90 0.4); Join the tailnet 0.1 (p90 0.1).

Slowest steps of build renderer (linux/amd64): Build and push by digest 0.2 (p90 0.5); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of build providers (linux/amd64): Build and push by digest 0.2 (p90 0.4); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

### Promote (other, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod) | 6 | 1.0 | 1.1 | 4 |
| check | 6 | 0.1 | 0.2 | 2 |
| approve | 6 | 0.1 | 0.1 | 17 |

Slowest steps of deploy (prod) / deploy (prod): Deploy the renderers 0.6 (p90 0.9); Fetch the secrets from Vaultwarden 0.3 (p90 0.4).
