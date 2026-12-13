# CI timings: nvorkinn/countdown-server

Collected 2026-12-13T08:02:31Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Claude Code Review | `.github/workflows/claude-code-review.yml` | ci | pull_request | 313 | 1 | 0.7 | 0.9 | +3% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 296 | 1 | 0.5 | 0.6 | +33% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 296 | 92 | 1.7 | 3.2 | +60% |
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 167 | 0 | 1.1 | 1.4 | -4% |
| Claude Code | `.github/workflows/claude.yml` | other | other | 160 | 0 | - | - | too few runs |
| Lint | `.github/workflows/lint.yml` | ci | push | 142 | 2 | 0.4 | 0.9 | +17% |
| Tests | `.github/workflows/tests.yml` | ci | push | 142 | 6 | 1.9 | 4.1 | +92% (regression) |
| Cloudflare | `.github/workflows/cloudflare.yml` | ci | push | 88 | 1 | 0.4 | 0.5 | -9% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 88 | 0 | 1.2 | 1.4 | -7% |
| Release | `.github/workflows/release.yml` | release | other | 52 | 2 | 2.3 | 3.2 | +43% (regression) |
| Cloudflare | `.github/workflows/cloudflare.yml` | ci | pull_request | 17 | 1 | 0.7 | 0.8 | +4% |
| Promote | `.github/workflows/promote.yml` | release | other | 13 | 0 | 2.2 | 6.2 | +0% |
| CodeQL | `.github/workflows/codeql.yml` | ci | other | 1 | 0 | 1.1 | 1.1 | too few runs |
| Tests | `.github/workflows/tests.yml` | ci | other | 1 | 1 | - | - | too few runs |
| Cloudflare | `.github/workflows/cloudflare.yml` | ci | other | 0 | 0 | 13.2 | 147.4 | too few runs |

## Daily trend (oldest first, 2026-11-23 to 2026-12-13)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Claude Code Review (pull_request)
  - median: 0.6 0.6 0.7 0.6 0.6 0.6 0.7 0.7 0.7 - 0.6 0.6 0.6 0.7 0.8 0.7 0.6 0.6 0.7 0.9 0.7
  - failed: 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0
- Lint (pull_request)
  - median: 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.3 0.4 0.4 0.4 0.3 0.4 2.3 0.5 0.4 0.5 0.4 0.5
  - failed: 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0
- Tests (pull_request)
  - median: 1.2 1.4 1.2 1.3 1.3 1.2 1.2 1.3 1.2 1.6 1.4 1.2 1.4 1.4 1.4 3.6 1.9 1.4 1.8 1.5 2.2
  - failed: 6 9 0 2 4 14 8 0 2 0 5 6 8 0 0 3 11 3 11 0 0
- CodeQL (other)
  - median: 1.1 1.1 1.1 1.1 1.1 1.1 1.1 1.2 1.1 . . . . . . . . . . . .
  - failed: 0 0 0 0 0 0 0 0 0 . . . . . . . . . . . .
- Claude Code (other)
  - median: - - - - - - - - - . 1.1 0.9 - - - - - - - - -
  - failed: 0 0 0 0 0 0 0 0 0 . 0 0 0 0 0 0 0 0 0 0 0
- Lint (push)
  - median: 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.3 . 0.3 0.4 0.3 0.3 0.3 1.6 0.5 0.5 0.4 0.4 0.5
  - failed: 0 0 0 0 0 0 0 0 0 . 0 0 0 0 2 0 0 0 0 0 0
- Tests (push)
  - median: 1.2 1.6 1.4 1.6 1.4 1.3 1.4 1.5 1.2 . 1.7 1.2 1.4 1.4 1.8 2.4 1.5 1.7 2.6 2.1 2.5
  - failed: 1 0 0 0 0 0 0 0 0 . 1 0 1 0 2 0 0 0 1 0 0
- Cloudflare (push)
  - median: . . . . . . . . 0.4 . 0.3 0.3 0.3 0.3 0.4 0.4 0.3 0.4 0.4 0.4 0.3
  - failed: . . . . . . . . 0 . 0 0 0 0 1 0 0 0 0 0 0
- CodeQL (push)
  - median: . . . . . . . . 1.1 . 1.2 1.2 1.1 1.2 1.1 1.2 1.2 1.3 1.3 1.2 1.2
  - failed: . . . . . . . . 0 . 0 0 0 0 0 0 0 0 0 0 0
- Release (other)
  - median: 2.7 2.1 1.9 2.0 1.9 2.0 1.8 5.2 2.4 . 2.4 1.9 2.3 . 2.2 2.1 3.1 2.4 2.0 3.3 3.2
  - failed: 0 0 0 0 0 0 0 0 0 . 0 0 0 . 0 0 0 0 2 0 0
- Cloudflare (pull_request)
  - median: . . . 0.4 . . 0.7 . 0.4 . . 0.3 0.4 0.4 0.4 0.3 . . . . 0.5
  - failed: . . . 0 . . 0 . 0 . . 1 0 0 0 0 . . . . 0
- Promote (other)
  - median: . . . . . . . . 2.4 . . . . . . 2.4 2.4 1.9 2.9 2.1 .
  - failed: . . . . . . . . 0 . . . . . . 0 0 0 0 0 .
- CodeQL (other)
  - median: . . . . . . . . . . . . . . 1.1 . . . . . .
  - failed: . . . . . . . . . . . . . . 0 . . . . . .
- Tests (other)
  - median: . . . . . - . . . . . . . . . . . . . . .
  - failed: . . . . . 1 . . . . . . . . . . . . . . .
- Cloudflare (other)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Claude Code Review (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 6 | 1.6 | 1.9 | 0 |
| claude-review | 20 | 0.7 | 0.9 | 2 |

Slowest steps of claude-review: Run Claude Code Review 0.5 (p90 0.8).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 7 | 2.1 | 3.3 | 0 |
| lint | 20 | 0.4 | 0.5 | 2 |

Slowest steps of lint: Run pre-commit 0.1 (p90 0.2).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 9 | 2.0 | 3.1 | 0 |
| test image (broker) | 14 | 1.7 | 3.0 | 2 |
| test (shard 1) | 20 | 1.3 | 1.6 | 2 |
| test (shard 2) | 20 | 1.2 | 1.7 | 2 |
| test (shard 0) | 20 | 1.1 | 1.3 | 2 |
| test image (sqlite-web) | 4 | 0.8 | 0.9 | 2 |
| test image (victoria-metrics) | 2 | 0.8 | 0.8 | 2 |
| e2e | 20 | 0.7 | 1.0 | 1 |
| test image (caddy) | 6 | 0.6 | 1.4 | 4 |
| test image (fluent-bit) | 2 | 0.6 | 0.7 | 2 |
| test image (victoria-logs) | 3 | 0.6 | 0.6 | 2 |
| ty | 20 | 0.2 | 0.3 | 1 |
| changes | 20 | 0.1 | 0.1 | 2 |
| test image | 5 | 0.0 | 0.0 | 0 |

Slowest steps of test image (broker): Build image 0.4 (p90 1.9); Start its services 0.3 (p90 0.3); Scan image 0.2 (p90 0.3); Check config 0.1 (p90 0.1); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of test (shard 1): Run tests 1.0 (p90 1.2).

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 10 | 1.3 | 3.0 | 0 |
| Analyze (python) | 20 | 1.1 | 1.3 | 2 |
| Analyze (javascript-typescript) | 20 | 0.9 | 1.0 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.7 (p90 1.0); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 0.6 (p90 0.7); Initialize CodeQL 0.2 (p90 0.2).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 20 | 0.4 | 0.6 | 2 |

Slowest steps of lint: Run pre-commit 0.1 (p90 0.2).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test image (broker) | 20 | 1.7 | 3.0 | 2 |
| test (shard 1) | 20 | 1.2 | 1.5 | 2 |
| test (shard 2) | 20 | 1.2 | 1.6 | 2 |
| test (shard 0) | 20 | 1.1 | 1.3 | 2 |
| test image (sqlite-web) | 20 | 0.7 | 0.9 | 2 |
| test image (victoria-metrics) | 20 | 0.7 | 0.8 | 2 |
| e2e | 20 | 0.7 | 0.9 | 2 |
| test image (caddy) | 20 | 0.7 | 0.7 | 4 |
| test image (fluent-bit) | 20 | 0.7 | 0.8 | 2 |
| test image (victoria-logs) | 19 | 0.6 | 0.8 | 2 |
| ty | 20 | 0.2 | 0.3 | 2 |
| changes | 20 | 0.1 | 0.1 | 2 |

Slowest steps of test image (broker): Build image 0.6 (p90 1.9); Start its services 0.2 (p90 0.3); Scan image 0.2 (p90 0.2); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1); Pending Debian upgrades 0.1 (p90 0.1).

Slowest steps of test (shard 1): Run tests 0.9 (p90 1.1).

Slowest steps of test (shard 2): Run tests 1.0 (p90 1.3).

### Cloudflare (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| plan (dev) | 20 | 0.3 | 0.4 | 2 |
| plan (prod) | 20 | 0.3 | 0.3 | 2 |
| validate | 20 | 0.1 | 0.2 | 2 |
| apply | 20 | 0.0 | 0.0 | 0 |

Slowest steps of plan (dev): Plan 0.1 (p90 0.1).

Slowest steps of plan (prod): Plan 0.1 (p90 0.1).

### CodeQL (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (python) | 20 | 1.2 | 1.3 | 2 |
| Analyze (javascript-typescript) | 20 | 1.0 | 1.1 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (python): Run github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 0.8 (p90 1.0); Run github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 0.2 (p90 0.3).

Slowest steps of Analyze (javascript-typescript): Run github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 0.7 (p90 0.8); Run github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Run github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 0.4 (p90 0.5); Run github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 0.1 (p90 0.2).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (dev) / deploy (dev, docker context) | 20 | 2.2 | 3.1 | 2 |
| build countdown-server (amd64) | 20 | 1.1 | 1.9 | 2 |
| build countdown-server (arm64) | 20 | 1.0 | 1.4 | 4 |
| build countdown-server-sqlite-web (amd64) | 20 | 0.6 | 0.8 | 2 |
| build countdown-server-fluent-bit (amd64) | 20 | 0.6 | 0.7 | 2 |
| build countdown-server-victoria-logs (amd64) | 20 | 0.6 | 0.7 | 2 |
| build countdown-server-victoria-metrics (amd64) | 20 | 0.5 | 0.7 | 2 |
| build countdown-server-fluent-bit (arm64) | 20 | 0.5 | 0.6 | 4 |
| build countdown-server-caddy (arm64) | 20 | 0.5 | 1.2 | 4 |
| build countdown-server-victoria-logs (arm64) | 20 | 0.5 | 0.6 | 4 |
| build countdown-server-victoria-metrics (arm64) | 20 | 0.5 | 0.5 | 4 |
| image countdown-server | 20 | 0.2 | 0.3 | 2 |
| image countdown-server-victoria-logs | 20 | 0.2 | 0.3 | 2 |
| image countdown-server-caddy | 20 | 0.2 | 0.2 | 2 |
| image countdown-server-sqlite-web | 20 | 0.2 | 0.2 | 2 |
| image countdown-server-victoria-metrics | 20 | 0.2 | 0.2 | 2 |
| image countdown-server-fluent-bit | 20 | 0.2 | 0.2 | 2 |
| github-release | 20 | 0.1 | 0.1 | 2 |
| tag | 20 | 0.1 | 0.1 | 2 |

Slowest steps of deploy (dev) / deploy (dev, docker context): Deploy through the host's Docker daemon 1.9 (p90 2.8).

Slowest steps of build countdown-server (amd64): Build and push by digest 0.6 (p90 1.2); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).

Slowest steps of build countdown-server (arm64): Build and push by digest 0.5 (p90 1.0); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1); Pending Debian upgrades 0.1 (p90 0.1).

### Cloudflare (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 2.6 | 8.9 | 0 |
| plan (dev) | 20 | 0.3 | 0.7 | 2 |
| plan (prod) | 20 | 0.3 | 0.6 | 2 |
| validate | 20 | 0.1 | 0.2 | 2 |
| apply | 20 | 0.0 | 0.0 | 0 |

Slowest steps of plan (dev): Fetch the credentials from Vaultwarden 0.4 (p90 0.4); Plan 0.1 (p90 0.1).

Slowest steps of plan (prod): Fetch the credentials from Vaultwarden 0.3 (p90 0.4); Plan 0.1 (p90 0.1).

### Promote (other, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy (prod) / deploy (prod, docker context) | 16 | 1.6 | 2.5 | 4 |
| check | 16 | 0.1 | 0.1 | 2 |
| approve production | 16 | 0.1 | 0.1 | 14 |

Slowest steps of deploy (prod) / deploy (prod, docker context): Deploy through the host's Docker daemon 1.2 (p90 2.3); Fetch the secrets from Vaultwarden 0.4 (p90 0.4).

### CodeQL (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 1 | 1.0 | 1.0 | 2 |
| Analyze (python) | 1 | 0.9 | 0.9 | 2 |
| Analyze (actions) | 1 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Run github/codeql-action/analyze@915412ff23e8b7659517e607487dbeae018f2934 0.7 (p90 0.7); Run github/codeql-action/init@915412ff23e8b7659517e607487dbeae018f2934 0.2 (p90 0.2).

Slowest steps of Analyze (python): Run github/codeql-action/analyze@915412ff23e8b7659517e607487dbeae018f2934 0.7 (p90 0.7); Run github/codeql-action/init@915412ff23e8b7659517e607487dbeae018f2934 0.1 (p90 0.1).

Slowest steps of Analyze (actions): Run github/codeql-action/analyze@915412ff23e8b7659517e607487dbeae018f2934 0.4 (p90 0.4); Run github/codeql-action/init@915412ff23e8b7659517e607487dbeae018f2934 0.2 (p90 0.2).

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
