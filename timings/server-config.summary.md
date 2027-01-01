# CI timings: nvor-labs/server-config

Collected 2027-01-01T03:26:23Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Test | `.github/workflows/test.yml` | ci | pull_request | 31 | 5 | 2.2 | 2.8 | +39% |
| Test | `.github/workflows/test.yml` | ci | push | 24 | 0 | 1.3 | 2.8 | +152% (regression) |
| Release | `.github/workflows/release.yml` | release | other | 11 | 2 | 1.4 | 1.6 | too few runs |

## Daily trend (oldest first, 2026-12-12 to 2027-01-01)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Test (pull_request)
  - median: 1.9 8.9 . 2.5 . . . 1.9 . 2.4 1.9 1.2 . . . . 2.7 . . 2.3 2.8
  - failed: 0 0 . 0 . . . 1 . 1 0 1 . . . . 2 . . 0 0
- Test (push)
  - median: 1.2 1.1 . 2.1 . . . 1.1 . 1.0 1.3 1.1 . . . . 2.7 . . 2.6 3.2
  - failed: 0 0 . 0 . . . 0 . 0 0 0 . . . . 0 . . 0 0
- Release (other)
  - median: 0.9 1.6 . 1.2 . . . 1.2 . . 1.1 . . . . - - . . . 1.2
  - failed: 0 0 . 0 . . . 0 . . 0 . . . . 1 1 . . . 0

## Jobs (sampled runs with job detail)

### Test (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 19 | 2.6 | 2.9 | 0 |
| converge | 20 | 2.5 | 2.7 | 2 |
| converge (without Docker) | 3 | 2.2 | 2.5 | 2 |
| lint | 20 | 1.7 | 1.9 | 2 |

Slowest steps of converge: Build the test image 1.3 (p90 1.6); Apply the playbook 0.7 (p90 0.9); Apply it again and check nothing changed 0.2 (p90 0.2).

Slowest steps of converge (without Docker): Build the test image 1.5 (p90 1.6); Apply the playbook 0.5 (p90 0.5); Apply it again and check nothing changed 0.1 (p90 0.1).

### Test (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| converge (without Docker) | 3 | 2.3 | 2.4 | 7 |
| converge | 20 | 2.2 | 2.7 | 2 |
| lint | 20 | 1.4 | 2.1 | 2 |

Slowest steps of converge (without Docker): Build the test image 1.4 (p90 1.6); Apply the playbook 0.5 (p90 0.6); Apply it again and check nothing changed 0.1 (p90 0.2); Start a fresh machine 0.1 (p90 0.1).

Slowest steps of converge: Build the test image 1.1 (p90 1.6); Apply the playbook 0.7 (p90 0.8); Apply it again and check nothing changed 0.1 (p90 0.2).

Slowest steps of lint: Build the test image 1.1 (p90 1.6); ansible-lint 0.4 (p90 0.4).

### Release (other, 17 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| release | 16 | 1.3 | 1.7 | 2 |
| Release to nikolai-server | 1 | 1.0 | 1.0 | 2 |
| List the servers | 1 | 0.1 | 0.1 | 1 |

Slowest steps of release: Apply the playbook 0.7 (p90 1.1); Fetch the deploy secrets from Vaultwarden 0.5 (p90 0.5); Join the tailnet 0.1 (p90 0.1).

Slowest steps of Release to nikolai-server: Apply the playbook 0.5 (p90 0.5); Join the tailnet 0.2 (p90 0.2).
