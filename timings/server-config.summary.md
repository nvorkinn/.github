# CI timings: nvor-labs/server-config

Collected 2026-12-23T03:23:36Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Test | `.github/workflows/test.yml` | ci | pull_request | 20 | 2 | 1.6 | 2.8 | +15% |
| Test | `.github/workflows/test.yml` | ci | push | 15 | 0 | 1.1 | 1.5 | -3% |
| Release | `.github/workflows/release.yml` | release | other | 9 | 0 | 1.4 | 1.7 | too few runs |

## Daily trend (oldest first, 2026-12-03 to 2026-12-23)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Test (pull_request)
  - median: . 2.9 1.3 . . . . . . 1.9 8.9 . 2.5 . . . 1.9 . 2.4 1.9 .
  - failed: . 0 0 . . . . . . 0 0 . 0 . . . 1 . 1 0 .
- Test (push)
  - median: . 1.1 1.1 . . . . . . 1.2 1.1 . 2.1 . . . 1.1 . 1.0 1.3 .
  - failed: . 0 0 . . . . . . 0 0 . 0 . . . 0 . 0 0 .
- Release (other)
  - median: . 1.4 . . . . . . . 0.9 1.6 . 1.2 . . . 1.2 . . 1.1 .
  - failed: . 0 . . . . . . . 0 0 . 0 . . . 0 . . 0 .

## Jobs (sampled runs with job detail)

### Test (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 20 | 2.0 | 2.9 | 0 |
| converge | 20 | 1.6 | 2.6 | 2 |
| lint | 20 | 0.7 | 1.8 | 2 |

Slowest steps of converge: Apply the playbook 0.7 (p90 0.9); Build the test image 0.3 (p90 1.3); Apply it again and check nothing changed 0.1 (p90 0.2).

Slowest steps of lint: Build the test image 0.3 (p90 1.3); ansible-lint 0.2 (p90 0.4).

### Test (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| converge | 20 | 1.0 | 1.4 | 2 |
| lint | 20 | 0.3 | 0.4 | 2 |

Slowest steps of converge: Apply the playbook 0.7 (p90 0.9); Apply it again and check nothing changed 0.1 (p90 0.2).

Slowest steps of lint: ansible-lint 0.2 (p90 0.2).

### Release (other, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| release | 16 | 1.3 | 1.7 | 2 |

Slowest steps of release: Apply the playbook 0.7 (p90 1.1); Fetch the deploy secrets from Vaultwarden 0.5 (p90 0.5); Join the tailnet 0.1 (p90 0.1).
