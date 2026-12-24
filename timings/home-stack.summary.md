# CI timings: nvor-labs/home-stack

Collected 2026-12-24T03:23:47Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Checks | `.github/workflows/checks.yml` | ci | pull_request | 39 | 4 | 0.3 | 1.7 | -25% |
| Deploy | `.github/workflows/deploy.yml` | release | push | 32 | 1 | 0.4 | 1.1 | -33% |
| Deploy | `.github/workflows/deploy.yml` | release | other | 24 | 0 | 0.4 | 0.8 | +10% |
| Embassy watcher | `.github/workflows/embassy-watcher.yml` | ci | push | 2 | 1 | 1.7 | 1.7 | too few runs |

## Daily trend (oldest first, 2026-12-04 to 2026-12-24)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Checks (pull_request)
  - median: 1.1 0.2 . 0.4 0.3 . 0.8 . 0.4 0.3 . 0.3 . . . 2.0 0.3 0.3 1.7 0.3 .
  - failed: 0 2 . 0 0 . 0 . 0 0 . 0 . . . 0 0 0 1 1 .
- Deploy (push)
  - median: 0.6 0.7 . 0.5 1.1 . 0.8 . 1.0 0.2 . 0.3 . . . 1.4 0.9 0.6 0.3 0.2 .
  - failed: 0 0 . 0 0 . 0 . 0 0 . 0 . . . 0 0 0 0 1 .
- Deploy (other)
  - median: 0.3 0.3 . 0.3 0.3 . . . 0.3 0.3 . 0.4 . . . 0.4 . . 0.4 . .
  - failed: 0 0 . 0 0 . . . 0 0 . 0 . . . 0 . . 0 . .
- Embassy watcher (push)
  - median: . . . . . . . . . . . . . . . . . . . 1.7 .
  - failed: . . . . . . . . . . . . . . . . . . . 1 .

## Jobs (sampled runs with job detail)

### Checks (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| n8n | 6 | 1.1 | 1.6 | 2 |
| Global PR Status | 15 | 0.5 | 1.8 | 0 |
| caddy | 18 | 0.2 | 0.3 | 2 |
| lint | 20 | 0.2 | 0.3 | 2 |
| compose | 20 | 0.2 | 0.2 | 2 |
| embassy-watcher | 17 | 0.1 | 0.2 | 2 |

Slowest steps of n8n: Build n8n 0.4 (p90 0.9); Start n8n with the workflows 0.4 (p90 0.4).

### Deploy (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.2 | 0.5 | 2 |

### Deploy (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 20 | 0.3 | 0.3 | 2 |

Slowest steps of deploy: Deploy 0.1 (p90 0.2).

### Embassy watcher (push, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| publish | 1 | 1.6 | 1.6 | 2 |

Slowest steps of publish: Build and push 1.3 (p90 1.3); Run docker/setup-buildx-action@f87e5991a6d7451dcb8d9637bfbc97413f497069 0.1 (p90 0.1).
