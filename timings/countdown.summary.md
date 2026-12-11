# CI timings: nvorkinn/countdown

Collected 2026-12-11T19:40:38Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 206 | 0 | 1.2 | 1.4 | +10% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 127 | 4 | 0.4 | 3.4 | +71% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 127 | 24 | 1.5 | 4.4 | -5% |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 113 | 0 | 0.5 | 0.7 | +21% |
| Lint | `.github/workflows/lint.yml` | ci | push | 76 | 0 | 0.4 | 2.6 | +72% |
| Tests | `.github/workflows/tests.yml` | ci | push | 76 | 0 | 1.3 | 3.9 | -9% |
| Release | `.github/workflows/release.yml` | release | other | 30 | 1 | 2.4 | 4.2 | +87% (regression) |
| Promote | `.github/workflows/promote.yml` | release | other | 4 | 0 | 1.7 | 2.1 | too few runs |
| Bikes provider | `.github/workflows/bikes.yml` | ci | pull_request | 3 | 0 | 1.0 | 1.3 | too few runs |
| Bikes provider | `.github/workflows/bikes.yml` | ci | push | 2 | 0 | 1.5 | 1.9 | too few runs |

## Daily trend (oldest first, 2026-11-21 to 2026-12-11)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CodeQL (other)
  - median: 0.9 1.0 0.9 0.9 1.6 1.3 1.3 1.1 1.1 1.3 1.1 . 1.0 1.2 1.1 1.1 1.1 1.2 1.2 1.2 1.2
  - failed: 0 0 0 0 0 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0 0
- Lint (pull_request)
  - median: 0.2 0.3 0.2 0.4 . 0.2 0.2 0.2 0.2 0.3 0.2 . 0.2 0.2 0.2 0.2 0.2 2.9 3.1 0.6 0.4
  - failed: 1 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 3 0 0 0 0
- Tests (pull_request)
  - median: 1.1 1.1 1.2 - . 1.3 1.1 1.2 1.0 1.2 1.2 . 1.2 1.6 1.3 1.2 1.3 2.6 4.3 4.0 1.2
  - failed: 0 2 0 4 . 1 0 0 2 0 1 . 0 2 2 0 6 2 0 0 2
- GitHub Advanced Security (other)
  - median: 0.5 0.5 0.6 0.6 . 0.5 0.4 0.5 0.6 0.5 0.5 . 0.5 0.5 0.6 0.5 0.6 0.7 0.6 0.5 0.5
  - failed: 0 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0 0
- Lint (push)
  - median: 0.3 0.2 0.2 . . 2.2 0.3 0.2 0.2 0.2 0.3 . 0.3 0.2 0.2 0.2 0.3 1.5 3.0 0.6 0.4
  - failed: 0 0 0 . . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0 0
- Tests (push)
  - median: 1.2 1.4 1.6 . . 1.1 1.1 1.2 1.1 1.2 1.2 . 1.3 1.7 1.3 1.2 1.3 3.1 4.8 3.1 1.2
  - failed: 0 0 0 . . 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0 0
- Release (other)
  - median: 2.5 2.3 2.5 2.2 . 1.2 . 2.3 2.5 2.4 2.5 . 2.3 2.1 2.4 . 2.7 4.2 5.0 4.5 5.2
  - failed: 0 1 0 0 . 0 . 0 0 0 0 . 0 0 0 . 0 0 0 0 0
- Promote (other)
  - median: . . . . . . . . . . 1.7 . . . . . . 2.1 0.7 . 1.7
  - failed: . . . . . . . . . . 0 . . . . . . 0 0 . 0
- Bikes provider (pull_request)
  - median: . . . . . . . . . . . . . . . . . . . . 1.0
  - failed: . . . . . . . . . . . . . . . . . . . . 0
- Bikes provider (push)
  - median: . . . . . . . . . . . . . . . . . . . . 1.5
  - failed: . . . . . . . . . . . . . . . . . . . . 0

## Jobs (sampled runs with job detail)

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 11 | 1.5 | 4.1 | 0 |
| Analyze (python) | 20 | 1.1 | 1.2 | 2 |
| Analyze (go) | 1 | 1.0 | 1.0 | 2 |
| Analyze (actions) | 20 | 0.6 | 0.7 | 2 |
| Upload Results | 1 | 0.3 | 0.3 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.8 (p90 0.9); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (go): Perform CodeQL Analysis 0.4 (p90 0.4); Autobuild 0.2 (p90 0.2); Initialize CodeQL 0.1 (p90 0.1).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 20 | 0.3 | 0.5 | 2 |

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 1.1 | 1.4 | 2 |
| renderer-image | 20 | 1.0 | 1.1 | 2 |
| providers-image | 20 | 0.9 | 1.0 | 2 |
| snapshots | 20 | 0.7 | 4.4 | 2 |

Slowest steps of test: Run tests 0.8 (p90 1.0).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.3); Scan image 0.2 (p90 0.2).

Slowest steps of providers-image: Build image 0.3 (p90 0.3); Smoke-test the image 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

### GitHub Advanced Security (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 20 | 0.4 | 0.6 | 3 |

Slowest steps of github-advanced-security: Prepare Copilot (Linux) 0.1 (p90 0.1); Processing Request (Linux) 0.1 (p90 0.3).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 20 | 0.5 | 2.7 | 2 |

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 1.2 | 3.4 | 2 |
| renderer-image | 20 | 1.0 | 1.1 | 2 |
| providers-image | 20 | 0.9 | 1.0 | 2 |
| snapshots | 20 | 0.7 | 4.8 | 2 |

Slowest steps of test: Run tests 0.7 (p90 1.0).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.3); Scan image 0.2 (p90 0.2).

Slowest steps of providers-image: Build image 0.3 (p90 0.3); Smoke-test the image 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build provider-bikes (linux/amd64) | 1 | 1.3 | 1.3 | 2 |
| build provider-bikes (linux/arm64) | 1 | 1.3 | 1.3 | 4 |
| deploy (dev) / deploy (dev) | 20 | 0.9 | 1.1 | 2 |
| build renderer (linux/amd64) | 20 | 0.7 | 0.9 | 2 |
| build renderer (linux/arm64) | 20 | 0.6 | 0.8 | 4 |
| build providers (linux/amd64) | 20 | 0.6 | 0.8 | 2 |
| build providers (linux/arm64) | 20 | 0.5 | 0.7 | 4 |
| publish provider-bikes | 1 | 0.3 | 0.3 | 2 |
| publish renderer | 20 | 0.3 | 0.4 | 2 |
| publish providers | 20 | 0.3 | 0.5 | 2 |
| build-python | 20 | 0.2 | 2.5 | 2 |
| release | 20 | 0.1 | 0.2 | 2 |
| verify-tag | 20 | 0.1 | 0.2 | 2 |

Slowest steps of build provider-bikes (linux/amd64): Build and push by digest 0.9 (p90 0.9); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1); Post Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of build provider-bikes (linux/arm64): Build and push by digest 0.9 (p90 0.9); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of deploy (dev) / deploy (dev): Deploy the renderers 0.4 (p90 0.6); Fetch the secrets from Vaultwarden 0.4 (p90 0.4); Join the tailnet 0.1 (p90 0.1).

### Promote (other, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod) | 7 | 1.1 | 1.2 | 4 |
| check | 7 | 0.1 | 0.2 | 2 |
| approve | 7 | 0.1 | 0.1 | 15 |

Slowest steps of deploy (prod) / deploy (prod): Deploy the renderers 0.6 (p90 1.0); Fetch the secrets from Vaultwarden 0.3 (p90 0.4).

### Bikes provider (pull_request, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 3 | 0.9 | 0.9 | 2 |
| check | 3 | 0.3 | 1.3 | 2 |

Slowest steps of image: Build image 0.7 (p90 0.7); Scan image 0.1 (p90 0.1).

Slowest steps of check: Run actions/setup-go@d8cbb8045d7f43706b9177cceb36c1f91a6644d5 0.1 (p90 0.2); Run tests 0.1 (p90 0.6).

### Bikes provider (push, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| check | 2 | 1.1 | 1.8 | 2 |
| image | 2 | 1.0 | 1.0 | 2 |

Slowest steps of check: Run tests 0.4 (p90 0.7); Run actions/setup-go@d8cbb8045d7f43706b9177cceb36c1f91a6644d5 0.3 (p90 0.4); Run go vet 0.2 (p90 0.4); Run golangci-lint 0.1 (p90 0.1).

Slowest steps of image: Build image 0.7 (p90 0.7); Scan image 0.1 (p90 0.2).
