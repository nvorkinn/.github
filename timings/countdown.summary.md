# CI timings: nvor-labs/countdown

Collected 2026-12-31T03:24:26Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 135 | 13 | 0.6 | 0.8 | +3% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 135 | 12 | 1.6 | 2.0 | +18% |
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 103 | 0 | 1.2 | 1.5 | too few runs |
| Lint | `.github/workflows/lint.yml` | ci | push | 95 | 0 | 0.6 | 0.8 | +6% |
| Tests | `.github/workflows/tests.yml` | ci | push | 95 | 2 | 1.6 | 2.4 | +27% |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 56 | 0 | 0.5 | 0.7 | too few runs |
| Bikes provider | `.github/workflows/bikes.yml` | ci | pull_request | 47 | 1 | 1.3 | 1.7 | +6% |
| Bikes provider | `.github/workflows/bikes.yml` | ci | push | 39 | 0 | 1.3 | 1.9 | +14% |
| Release | `.github/workflows/release.yml` | release | other | 29 | 0 | 2.6 | 4.5 | -15% |
| Promote | `.github/workflows/promote.yml` | release | other | 20 | 4 | 1.8 | 4.5 | -50% |
| Accept screenshots | `.github/workflows/accept-screenshots.yml` | ci | pull_request | 8 | 0 | 0.5 | 1.7 | too few runs |

## Daily trend (oldest first, 2026-12-11 to 2026-12-31)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Lint (pull_request)
  - median: 0.4 0.5 0.4 0.4 0.5 . . 0.7 0.6 0.6 0.9 0.6 0.6 0.5 0.5 . 1.0 0.6 0.6 0.5 0.5
  - failed: 0 5 0 2 5 . . 0 1 0 0 0 0 0 0 . 0 0 0 0 0
- Tests (pull_request)
  - median: 1.2 1.2 1.3 3.6 1.4 . . 3.5 1.5 1.4 1.8 1.6 1.6 1.4 1.5 . 2.0 1.8 1.6 1.8 1.5
  - failed: 2 5 0 0 1 . . 2 0 0 0 0 0 0 0 . 0 0 1 1 0
- CodeQL (other)
  - median: 1.2 1.1 1.2 1.2 1.2 . . . . . . . . . . . . . . . .
  - failed: 0 0 0 0 0 . . . . . . . . . . . . . . . .
- Lint (push)
  - median: 0.4 0.5 0.5 . 0.5 . . 1.4 0.6 0.6 0.5 0.5 0.6 0.5 0.6 . 0.8 0.6 0.6 0.6 0.5
  - failed: 0 0 0 . 0 . . 0 0 0 0 0 0 0 0 . 0 0 0 0 0
- Tests (push)
  - median: 1.2 1.4 1.1 . 1.3 . . 3.1 1.8 2.6 1.7 1.5 1.3 1.4 1.2 . - 2.2 1.5 1.6 1.4
  - failed: 0 0 0 . 1 . . 0 0 0 0 0 0 0 0 . 1 0 0 0 0
- GitHub Advanced Security (other)
  - median: 0.5 0.6 0.5 . 0.5 . . . . . . . . . . . . . . . .
  - failed: 0 0 0 . 0 . . . . . . . . . . . . . . . .
- Bikes provider (pull_request)
  - median: 1.0 1.1 0.9 . 1.0 . . . 1.5 1.4 1.6 1.7 . 1.3 1.4 . 1.5 1.3 1.6 1.6 1.4
  - failed: 0 0 0 . 0 . . . 0 0 0 0 . 0 0 . 0 0 1 0 0
- Bikes provider (push)
  - median: 1.5 1.0 1.0 . 1.1 . . . 1.2 1.5 1.2 1.3 . 1.3 1.4 . 1.9 1.6 1.3 1.4 1.5
  - failed: 0 0 0 . 0 . . . 0 0 0 0 . 0 0 . 0 0 0 0 0
- Release (other)
  - median: 5.2 5.8 2.7 . 2.2 . . . 3.1 . . 3.7 2.1 2.3 . . 2.6 3.2 2.7 2.1 .
  - failed: 0 0 0 . 0 . . . 0 . . 0 0 0 . . 0 0 0 0 .
- Promote (other)
  - median: 1.7 . 1.5 . 3.2 . . . 1.9 . . 2.3 0.8 6.4 . . 1.1 1.0 1.0 0.8 .
  - failed: 0 . 0 . 4 . . . 0 . . 0 0 0 . . 0 0 0 0 .
- Accept screenshots (pull_request)
  - median: . 0.5 . . - . . 0.5 . . . . . . . . . . . . .
  - failed: . 0 . . 0 . . 0 . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 11 | 1.6 | 1.8 | 0 |
| lint | 20 | 0.4 | 0.5 | 7 |

Slowest steps of lint: Run pre-commit 0.1 (p90 0.1).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 1.8 | 2.1 | 0 |
| test | 20 | 1.4 | 1.6 | 12 |
| renderer-image | 20 | 1.1 | 1.2 | 19 |
| providers-image | 20 | 1.0 | 1.1 | 16 |
| snapshots | 20 | 0.8 | 1.5 | 16 |

Slowest steps of test: Run tests 1.1 (p90 1.1).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.2 (p90 0.3); Scan image 0.2 (p90 0.3).

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 12 | 1.4 | 3.8 | 0 |
| Analyze (go) | 20 | 1.1 | 1.2 | 2 |
| Analyze (python) | 20 | 0.9 | 1.4 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (go): Perform CodeQL Analysis 0.5 (p90 0.7); Initialize CodeQL 0.2 (p90 0.3); Autobuild 0.2 (p90 0.2).

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.5 (p90 1.1); Initialize CodeQL 0.2 (p90 0.2).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 20 | 0.4 | 0.5 | 8 |

Slowest steps of lint: Run pre-commit 0.1 (p90 0.1).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 20 | 1.4 | 1.5 | 7 |
| renderer-image | 20 | 1.1 | 1.2 | 15 |
| providers-image | 20 | 1.0 | 1.1 | 10 |
| snapshots | 20 | 0.7 | 1.8 | 9 |

Slowest steps of test: Run tests 1.0 (p90 1.1).

Slowest steps of renderer-image: Build image 0.4 (p90 0.5); Smoke-test the render pool 0.3 (p90 0.3); Scan image 0.2 (p90 0.3).

Slowest steps of providers-image: Build image 0.3 (p90 0.3); Smoke-test the image 0.3 (p90 0.3); Scan image 0.2 (p90 0.2).

### GitHub Advanced Security (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 20 | 0.4 | 0.6 | 3 |

Slowest steps of github-advanced-security: Prepare Copilot (Linux) 0.1 (p90 0.1); Processing Request (Linux) 0.1 (p90 0.3).

### Bikes provider (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 3 | 1.7 | 1.8 | 0 |
| image | 20 | 1.2 | 1.3 | 7 |
| check | 20 | 0.4 | 1.3 | 10 |

Slowest steps of image: Build image 0.7 (p90 0.8); Scan image 0.2 (p90 0.2); Check the image starts, and stops on SIGTERM, without a network 0.1 (p90 0.2).

Slowest steps of check: Run tests 0.1 (p90 0.6); Run golangci-lint 0.1 (p90 0.1).

### Bikes provider (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 20 | 1.1 | 1.3 | 13 |
| check | 20 | 0.5 | 1.4 | 8 |

Slowest steps of image: Build image 0.7 (p90 0.8); Check the image starts, and stops on SIGTERM, without a network 0.2 (p90 0.2); Scan image 0.2 (p90 0.2).

Slowest steps of check: Run golangci-lint 0.1 (p90 0.1); Run tests 0.1 (p90 0.8).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (dev) / deploy (dev) | 10 | 0.8 | 1.0 | 6 |
| build provider-bikes (linux/amd64) | 20 | 0.8 | 1.4 | 6 |
| build renderer (linux/amd64) | 20 | 0.7 | 0.9 | 7 |
| build provider-bikes (linux/arm64) | 20 | 0.7 | 1.1 | 4 |
| build renderer (linux/arm64) | 20 | 0.7 | 0.8 | 4 |
| build providers (linux/amd64) | 20 | 0.7 | 0.8 | 6 |
| build providers (linux/arm64) | 20 | 0.6 | 0.8 | 4 |
| publish providers | 20 | 0.3 | 0.4 | 6 |
| publish provider-bikes | 20 | 0.3 | 0.4 | 6 |
| publish renderer | 20 | 0.3 | 0.4 | 6 |
| release | 20 | 0.2 | 0.3 | 7 |
| build-python | 20 | 0.2 | 0.2 | 6 |
| deploy (dev) / bump | 10 | 0.1 | 0.2 | 7 |
| verify-tag | 20 | 0.1 | 0.1 | 6 |

Slowest steps of deploy (dev) / deploy (dev): Deploy the renderers 0.5 (p90 0.6); Join the tailnet 0.1 (p90 0.1).

Slowest steps of build provider-bikes (linux/amd64): Build and push by digest 0.4 (p90 0.9); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2).

Slowest steps of build renderer (linux/amd64): Build and push by digest 0.2 (p90 0.4); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2).

### Promote (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod) | 14 | 1.3 | 1.7 | 4 |
| deploy (prod) / bump | 6 | 0.1 | 0.2 | 8 |
| check | 20 | 0.1 | 0.1 | 5 |
| approve | 20 | 0.1 | 0.1 | 14 |

Slowest steps of deploy (prod) / deploy (prod): Deploy the renderers 1.1 (p90 1.5); Fetch the secrets from Vaultwarden 0.3 (p90 0.3).

Slowest steps of deploy (prod) / bump: Move the versions and open a pull request 0.1 (p90 0.1).

### Accept screenshots (pull_request, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| accept-screenshots / accept | 5 | 0.3 | 1.5 | 2 |
| accept-screenshots / settle / all-checks | 4 | 0.1 | 0.1 | 2 |
| accept-screenshots / settle | 1 | 0.0 | 0.0 | 0 |

Slowest steps of accept-screenshots / accept: Wait for GitHub's own runs on the new commit 0.6 (p90 1.2); Copy the checks to the new commit 0.1 (p90 0.1).
