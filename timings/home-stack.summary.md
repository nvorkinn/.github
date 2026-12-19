# CI timings: nvor-labs/home-stack

Collected 2026-12-19T14:46:50Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Checks | `.github/workflows/checks.yml` | ci | pull_request | 38 | 3 | 0.3 | 1.9 | +17% |
| Deploy | `.github/workflows/deploy.yml` | release | other | 28 | 0 | 0.4 | 0.8 | +16% |
| Deploy | `.github/workflows/deploy.yml` | release | push | 28 | 0 | 0.7 | 1.2 | -57% |
| DNS | `.github/workflows/dns.yml` | ci | pull_request | 14 | 1 | 0.2 | 0.7 | +25% |

## Daily trend (oldest first, 2026-11-29 to 2026-12-19)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Checks (pull_request)
  - median: 0.3 . 0.3 . . 1.1 0.2 . 0.4 0.3 . 0.8 . 0.4 0.3 . 0.3 . . . 2.0
  - failed: 0 . 1 . . 0 2 . 0 0 . 0 . 0 0 . 0 . . . 0
- Deploy (other)
  - median: . . 0.8 . 0.3 0.3 0.3 . 0.3 0.3 . . . 0.3 0.3 . 0.4 . . . 0.4
  - failed: . . 0 . 0 0 0 . 0 0 . . . 0 0 . 0 . . . 0
- Deploy (push)
  - median: 0.7 . 0.6 . . 0.6 0.7 . 0.5 1.1 . 0.8 . 1.0 0.2 . 0.3 . . . 1.4
  - failed: 0 . 0 . . 0 0 . 0 0 . 0 . 0 0 . 0 . . . 0
- DNS (pull_request)
  - median: 0.7 . 0.3 . . 0.2 0.2 . . 0.2 . . . . 0.2 . . . . . 0.3
  - failed: 0 . 1 . . 0 0 . . 0 . . . . 0 . . . . . 0

## Jobs (sampled runs with job detail)

### Checks (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| embassy-watcher | 4 | 1.0 | 1.9 | 2 |
| Global PR Status | 13 | 0.5 | 1.4 | 0 |
| lint | 20 | 0.2 | 0.3 | 2 |
| caddy | 20 | 0.2 | 1.1 | 2 |
| compose | 20 | 0.2 | 0.2 | 2 |

Slowest steps of embassy-watcher: Test 0.8 (p90 1.8).

Slowest steps of lint: yamllint 0.1 (p90 0.1).

### Deploy (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.3 | 0.3 | 2 |

Slowest steps of deploy: Deploy 0.1 (p90 0.2).

### Deploy (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.2 | 1.1 | 2 |

Slowest steps of deploy: Deploy 0.1 (p90 1.0).

### DNS (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 14 | 0.3 | 0.8 | 0 |
| dns | 20 | 0.2 | 0.6 | 2 |

Slowest steps of dns: Load the Cloudflare token from Vaultwarden 0.4 (p90 0.5).
