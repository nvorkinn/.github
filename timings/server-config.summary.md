# CI timings: nvorkinn/server-config

Collected 2026-12-08T06:20:22Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Test | `.github/workflows/test.yml` | ci | pull_request | 17 | 1 | 1.3 | 2.1 | +0% |
| Test | `.github/workflows/test.yml` | ci | push | 14 | 0 | 1.0 | 1.3 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 9 | 1 | 1.4 | 1.7 | too few runs |

## Daily trend (oldest first, 2026-11-18 to 2026-12-08)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Test (pull_request)
  - median: 1.7 1.6 . 4.4 . . . . . . . 2.3 2.0 1.3 . . 2.9 1.3 . . .
  - failed: 0 0 . 0 . . . . . . . 1 0 0 . . 0 0 . . .
- Test (push)
  - median: 1.3 1.3 . 2.2 . . . . . . . 1.3 1.1 1.1 . . 1.1 1.1 . . .
  - failed: 0 0 . 0 . . . . . . . 0 0 0 . . 0 0 . . .
- Release (other)
  - median: 1.4 1.4 . 1.7 . . . . . . . - 1.4 1.4 . . 1.4 . . . .
  - failed: 0 0 . 0 . . . . . . . 1 0 0 . . 0 . . . .

## Jobs (sampled runs with job detail)

### Test (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 20 | 1.5 | 2.4 | 0 |
| converge | 20 | 1.3 | 2.2 | 2 |
| lint | 20 | 0.5 | 1.3 | 2 |

Slowest steps of converge: Apply the playbook 0.7 (p90 1.1); Apply it again and check nothing changed 0.1 (p90 0.2); Build the test image 0.1 (p90 1.0).

Slowest steps of lint: ansible-lint 0.2 (p90 0.2); Build the test image 0.1 (p90 1.0).

### Test (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| converge | 20 | 1.0 | 1.3 | 2 |
| lint | 20 | 0.3 | 0.4 | 2 |

Slowest steps of converge: Apply the playbook 0.7 (p90 1.0); Apply it again and check nothing changed 0.1 (p90 0.2).

Slowest steps of lint: ansible-lint 0.2 (p90 0.2).

### Release (other, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| release | 8 | 1.4 | 1.7 | 2 |

Slowest steps of release: Apply the playbook 0.6 (p90 0.8); Fetch the deploy secrets from Vaultwarden 0.5 (p90 0.5); Join the tailnet 0.1 (p90 0.1).
