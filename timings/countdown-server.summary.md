# CI timings: nvor-labs/countdown-server

Collected 2026-12-19T03:22:04Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Claude Code Review | `.github/workflows/claude-code-review.yml` | ci | pull_request | 284 | 1 | 0.7 | 1.1 | +11% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 278 | 1 | 0.5 | 1.0 | +11% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 278 | 64 | 1.6 | 2.4 | +17% |
| Lint | `.github/workflows/lint.yml` | ci | push | 158 | 2 | 0.5 | 0.7 | +4% |
| Tests | `.github/workflows/tests.yml` | ci | push | 158 | 5 | 1.6 | 2.7 | +28% |
| Claude Code | `.github/workflows/claude.yml` | other | other | 136 | 0 | - | - | too few runs |
| Cloudflare | `.github/workflows/cloudflare.yml` | ci | push | 136 | 1 | 0.4 | 0.7 | +26% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 136 | 0 | 1.3 | 1.4 | +19% |
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 53 | 0 | 1.1 | 1.4 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 44 | 2 | 2.4 | 3.5 | +37% |
| Cloudflare | `.github/workflows/cloudflare.yml` | ci | pull_request | 22 | 1 | 0.5 | 0.8 | +12% |
| Promote | `.github/workflows/promote.yml` | release | other | 22 | 0 | 2.1 | 3.9 | +27% |
| CodeQL | `.github/workflows/codeql.yml` | ci | other | 2 | 0 | 1.1 | 1.1 | too few runs |
| Cloudflare | `.github/workflows/cloudflare.yml` | ci | other | 0 | 0 | 13.2 | 147.4 | too few runs |
| Tests | `.github/workflows/tests.yml` | ci | other | 0 | 0 | - | - | too few runs |

## Daily trend (oldest first, 2026-11-29 to 2026-12-19)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Claude Code Review (pull_request)
  - median: 0.7 0.7 0.7 - 0.6 0.6 0.6 0.7 0.8 0.7 0.6 0.6 0.7 0.9 0.6 - 0.6 . . 0.7 0.8
  - failed: 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 . . 0 0
- Lint (pull_request)
  - median: 0.2 0.2 0.2 0.3 0.4 0.4 0.4 0.3 0.4 2.3 0.5 0.4 0.5 0.4 0.4 0.4 0.5 . . 0.5 0.5
  - failed: 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 . . 0 0
- Tests (pull_request)
  - median: 1.2 1.3 1.2 1.6 1.4 1.2 1.4 1.4 1.4 3.6 1.9 1.4 1.8 1.5 2.0 1.7 1.6 . . 2.4 1.8
  - failed: 8 0 2 0 5 6 8 0 0 3 11 3 11 0 1 0 2 . . 3 1
- Lint (push)
  - median: 0.2 0.2 0.3 . 0.3 0.4 0.3 0.3 0.3 1.6 0.5 0.5 0.4 0.4 0.5 . 0.5 . . 0.5 0.4
  - failed: 0 0 0 . 0 0 0 0 2 0 0 0 0 0 0 . 0 . . 0 0
- Tests (push)
  - median: 1.4 1.5 1.2 . 1.7 1.2 1.4 1.4 1.8 2.4 1.5 1.7 2.6 2.1 2.1 . 1.6 . . 4.9 1.9
  - failed: 0 0 0 . 1 0 1 0 2 0 0 0 1 0 0 . 0 . . 0 0
- Claude Code (other)
  - median: - - - . 1.1 0.9 - - - - - - - - - . - . . - -
  - failed: 0 0 0 . 0 0 0 0 0 0 0 0 0 0 0 . 0 . . 0 0
- Cloudflare (push)
  - median: . . 0.4 . 0.3 0.3 0.3 0.3 0.4 0.4 0.3 0.4 0.4 0.4 0.3 . 0.4 . . 0.5 0.7
  - failed: . . 0 . 0 0 0 0 1 0 0 0 0 0 0 . 0 . . 0 0
- CodeQL (push)
  - median: . . 1.1 . 1.2 1.2 1.1 1.2 1.1 1.2 1.2 1.3 1.3 1.2 1.2 . 1.2 . . 1.4 1.4
  - failed: . . 0 . 0 0 0 0 0 0 0 0 0 0 0 . 0 . . 0 0
- CodeQL (other)
  - median: 1.1 1.2 1.1 . . . . . . . . . . . . . . . . . .
  - failed: 0 0 0 . . . . . . . . . . . . . . . . . .
- Release (other)
  - median: 1.8 5.2 2.4 . 2.4 1.9 2.3 . 2.2 2.1 3.1 2.4 2.0 3.3 3.4 3.1 2.9 2.8 . . 3.5
  - failed: 0 0 0 . 0 0 0 . 0 0 0 0 2 0 0 0 0 0 . . 0
- Cloudflare (pull_request)
  - median: 0.7 . 0.4 . . 0.3 0.4 0.4 0.4 0.3 . . . . 0.5 0.4 0.4 . . 0.5 .
  - failed: 0 . 0 . . 1 0 0 0 0 . . . . 0 0 0 . . 0 .
- Promote (other)
  - median: . . 2.4 . . . . . . 2.4 2.4 1.9 2.9 2.1 2.1 . 1.7 1.7 . . 2.5
  - failed: . . 0 . . . . . . 0 0 0 0 0 0 . 0 0 . . 0
- CodeQL (other)
  - median: . . . . . . . . 1.1 . . . . . . 1.1 . . . . .
  - failed: . . . . . . . . 0 . . . . . . 0 . . . . .
- Cloudflare (other)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .
- Tests (other)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Claude Code Review (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 5 | 1.8 | 6.2 | 0 |
| claude-review | 20 | 0.6 | 0.9 | 6 |

Slowest steps of claude-review: Run Claude Code Review 0.5 (p90 0.8).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 1.8 | 2.4 | 0 |
| lint | 20 | 0.4 | 0.5 | 7 |

Slowest steps of lint: Run pre-commit 0.2 (p90 0.2).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 2.1 | 3.2 | 0 |
| test (shard 2) | 20 | 1.4 | 1.6 | 6 |
| test (shard 1) | 20 | 1.4 | 1.5 | 6 |
| test image (broker) | 20 | 1.2 | 1.6 | 6 |
| test (shard 0) | 20 | 1.1 | 1.2 | 6 |
| e2e | 20 | 0.7 | 0.9 | 4 |
| test image (sqlite-web) | 6 | 0.7 | 0.7 | 6 |
| test image (fluent-bit) | 5 | 0.7 | 0.8 | 6 |
| test image (victoria-metrics) | 5 | 0.7 | 0.8 | 6 |
| test image (caddy) | 7 | 0.6 | 0.7 | 5 |
| ty | 20 | 0.2 | 0.2 | 5 |
| changes | 20 | 0.1 | 0.1 | 5 |

Slowest steps of test (shard 2): Run tests 1.1 (p90 1.2).

Slowest steps of test (shard 1): Run tests 1.1 (p90 1.2).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 20 | 0.4 | 0.5 | 5 |

Slowest steps of lint: Run pre-commit 0.2 (p90 0.2).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (shard 2) | 20 | 1.4 | 1.5 | 5 |
| test image (broker) | 20 | 1.4 | 1.9 | 11 |
| test (shard 1) | 20 | 1.3 | 1.5 | 5 |
| test image (broker, arm64) | 5 | 1.1 | 3.0 | 5 |
| test (shard 0) | 20 | 1.1 | 1.2 | 7 |
| test image (sqlite-web) | 20 | 0.8 | 1.0 | 7 |
| e2e | 20 | 0.7 | 1.0 | 6 |
| test image (victoria-metrics) | 20 | 0.7 | 0.9 | 7 |
| test image (fluent-bit) | 20 | 0.7 | 0.9 | 7 |
| test image (victoria-metrics, arm64) | 5 | 0.7 | 0.7 | 24 |
| test image (caddy) | 20 | 0.6 | 0.7 | 5 |
| ty | 20 | 0.2 | 0.3 | 6 |
| changes | 20 | 0.1 | 0.1 | 6 |

Slowest steps of test (shard 2): Run tests 1.1 (p90 1.2).

Slowest steps of test image (broker): Build image 0.5 (p90 1.0); Scan image 0.2 (p90 0.2); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2); Check config 0.1 (p90 0.1); Pending Debian upgrades 0.1 (p90 0.1).

Slowest steps of test (shard 1): Run tests 1.0 (p90 1.2).

### Cloudflare (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| plan (dev) | 20 | 0.3 | 0.3 | 5 |
| plan (prod) | 20 | 0.3 | 0.3 | 6 |
| validate | 20 | 0.1 | 0.2 | 5 |
| apply | 20 | 0.0 | 0.0 | 0 |

Slowest steps of plan (dev): Plan 0.1 (p90 0.1).

Slowest steps of plan (prod): Plan 0.1 (p90 0.1).

### CodeQL (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (python) | 20 | 1.1 | 1.3 | 6 |
| Analyze (javascript-typescript) | 20 | 1.0 | 1.1 | 6 |
| Analyze (actions) | 20 | 0.7 | 0.7 | 6 |

Slowest steps of Analyze (python): Run github/codeql-action/analyze@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.8 (p90 0.9); Run github/codeql-action/init@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.2 (p90 0.2).

Slowest steps of Analyze (javascript-typescript): Run github/codeql-action/analyze@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.6 (p90 0.8); Run github/codeql-action/init@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.2 (p90 0.3).

Slowest steps of Analyze (actions): Run github/codeql-action/analyze@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.4 (p90 0.4); Run github/codeql-action/init@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.2 (p90 0.2).

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 10 | 1.3 | 3.0 | 0 |
| Analyze (python) | 20 | 1.1 | 1.3 | 2 |
| Analyze (javascript-typescript) | 20 | 0.9 | 1.0 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.7 (p90 1.0); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 0.6 (p90 0.7); Initialize CodeQL 0.2 (p90 0.2).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (dev) / deploy (dev, docker context) | 20 | 2.7 | 3.4 | 2 |
| build countdown-server (amd64) | 20 | 1.3 | 2.1 | 2 |
| build countdown-server (arm64) | 20 | 1.1 | 2.0 | 4 |
| build countdown-server-sqlite-web (amd64) | 20 | 0.7 | 0.8 | 2 |
| build countdown-server-fluent-bit (amd64) | 20 | 0.6 | 0.8 | 2 |
| build countdown-server-victoria-metrics (amd64) | 20 | 0.6 | 0.7 | 2 |
| build countdown-server-fluent-bit (arm64) | 20 | 0.5 | 0.6 | 4 |
| build countdown-server-victoria-logs (amd64) | 10 | 0.5 | 0.7 | 2 |
| build countdown-server-caddy (arm64) | 20 | 0.5 | 0.6 | 4 |
| build countdown-server-victoria-metrics (arm64) | 20 | 0.5 | 0.6 | 4 |
| build countdown-server-victoria-logs (arm64) | 10 | 0.4 | 0.6 | 4 |
| image countdown-server-victoria-logs | 10 | 0.2 | 0.3 | 2 |
| image countdown-server | 20 | 0.2 | 0.3 | 2 |
| image countdown-server-caddy | 20 | 0.2 | 0.3 | 2 |
| image countdown-server-fluent-bit | 20 | 0.2 | 0.2 | 2 |
| image countdown-server-victoria-metrics | 20 | 0.2 | 0.2 | 2 |
| image countdown-server-sqlite-web | 20 | 0.2 | 0.2 | 2 |
| github-release | 20 | 0.1 | 0.1 | 2 |
| tag | 20 | 0.1 | 0.1 | 2 |

Slowest steps of deploy (dev) / deploy (dev, docker context): Deploy through the host's Docker daemon 2.5 (p90 3.1); Fetch the secrets from OpenBao 0.1 (p90 0.1).

Slowest steps of build countdown-server (amd64): Build and push by digest 0.7 (p90 1.4); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.2); Pending Debian upgrades 0.1 (p90 0.1).

Slowest steps of build countdown-server (arm64): Build and push by digest 0.6 (p90 1.4); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1); Pending Debian upgrades 0.1 (p90 0.1).

### Cloudflare (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 7 | 1.8 | 4.0 | 0 |
| plan (dev) | 20 | 0.3 | 0.4 | 2 |
| plan (prod) | 20 | 0.3 | 0.3 | 2 |
| validate | 20 | 0.1 | 0.2 | 2 |
| apply | 20 | 0.0 | 0.0 | 0 |

Slowest steps of plan (dev): Fetch the credentials from Vaultwarden 0.3 (p90 0.4); Plan 0.1 (p90 0.2).

Slowest steps of plan (prod): Fetch the credentials from Vaultwarden 0.3 (p90 0.4); Plan 0.1 (p90 0.1).

### Promote (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod, docker context) | 20 | 1.3 | 1.9 | 3 |
| check | 20 | 0.1 | 0.2 | 2 |
| approve production | 20 | 0.1 | 0.1 | 11 |

Slowest steps of deploy (prod) / deploy (prod, docker context): Deploy through the host's Docker daemon 1.2 (p90 1.7).

### CodeQL (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 2 | 1.1 | 1.1 | 2 |
| Analyze (python) | 2 | 1.0 | 1.1 | 2 |
| Analyze (actions) | 2 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Run github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 0.8 (p90 0.8); Run github/codeql-action/analyze@915412ff23e8b7659517e607487dbeae018f2934 0.7 (p90 0.7); Run github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 0.2 (p90 0.2); Run github/codeql-action/init@915412ff23e8b7659517e607487dbeae018f2934 0.2 (p90 0.2).

Slowest steps of Analyze (python): Run github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 0.7 (p90 0.7); Run github/codeql-action/analyze@915412ff23e8b7659517e607487dbeae018f2934 0.7 (p90 0.7); Run github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 0.2 (p90 0.2); Run github/codeql-action/init@915412ff23e8b7659517e607487dbeae018f2934 0.1 (p90 0.1).

Slowest steps of Analyze (actions): Run github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 0.4 (p90 0.4); Run github/codeql-action/analyze@915412ff23e8b7659517e607487dbeae018f2934 0.4 (p90 0.4); Run github/codeql-action/init@915412ff23e8b7659517e607487dbeae018f2934 0.2 (p90 0.2); Run github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 0.2 (p90 0.2).

### Cloudflare (other, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| apply | 6 | 0.6 | 0.7 | 738 |
| plan (dev) | 5 | 0.6 | 0.7 | 2 |
| plan (prod) | 1 | 0.6 | 0.6 | 2 |
| validate | 6 | 0.0 | 0.0 | 0 |

Slowest steps of apply: Fetch the credentials from Vaultwarden 0.4 (p90 0.4); Apply 0.1 (p90 0.1).

Slowest steps of plan (dev): Fetch the credentials from Vaultwarden 0.4 (p90 0.5); Plan 0.1 (p90 0.1).

Slowest steps of plan (prod): Fetch the credentials from Vaultwarden 0.4 (p90 0.4); Plan 0.1 (p90 0.1).
