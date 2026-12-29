# CI timings: nvor-labs/countdown-esp32

Collected 2026-12-29T03:30:37Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Firmware | `.github/workflows/firmware.yml` | ci | pull_request | 60 | 0 | 1.8 | 2.1 | +10% |
| Firmware | `.github/workflows/firmware.yml` | ci | push | 49 | 0 | 1.8 | 2.0 | -3% |
| Release | `.github/workflows/release.yml` | release | other | 7 | 0 | 2.4 | 2.9 | too few runs |
| Provisioning | `.github/workflows/provision.yml` | ci | pull_request | 3 | 0 | 0.2 | 0.3 | too few runs |
| Provisioning | `.github/workflows/provision.yml` | ci | push | 3 | 0 | 0.3 | 0.5 | too few runs |

## Daily trend (oldest first, 2026-12-09 to 2026-12-29)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Firmware (pull_request)
  - median: 2.6 2.7 1.8 1.9 1.8 1.4 1.8 . . . 1.8 . 2.2 2.0 . 2.0 1.9 . 1.9 1.9 2.0
  - failed: 0 0 0 0 0 0 0 . . . 0 . 0 0 . 0 0 . 0 0 0
- Firmware (push)
  - median: 2.6 2.6 1.8 1.5 1.6 . 1.7 . . . 1.9 . 1.9 1.6 . 1.9 2.0 . 1.9 1.9 1.5
  - failed: 0 0 0 0 0 . 0 . . . 0 . 0 0 . 0 0 . 0 0 0
- Release (other)
  - median: . . . 2.0 4.4 . 1.7 . . . 2.0 . . 2.2 . . . . 2.2 2.6 .
  - failed: . . . 0 0 . 0 . . . 0 . . 0 . . . . 0 0 .
- Provisioning (pull_request)
  - median: . . . . . 0.2 . . . . 0.3 . . . . . . . . 1.1 .
  - failed: . . . . . 0 . . . . 0 . . . . . . . . 0 .
- Provisioning (push)
  - median: . . . . . . 0.3 . . . 0.2 . . . . . . . . 0.5 .
  - failed: . . . . . . 0 . . . 0 . . . . . . . . 0 .

## Jobs (sampled runs with job detail)

### Firmware (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 18 | 2.0 | 2.2 | 0 |
| build (prod) | 20 | 1.7 | 1.8 | 10 |
| test | 20 | 0.6 | 0.7 | 7 |

Slowest steps of build (prod): Build firmware 1.1 (p90 1.3); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of test: Run unit tests 0.2 (p90 0.4); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Firmware (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build (dev) | 20 | 1.7 | 1.9 | 7 |
| test | 20 | 0.6 | 0.7 | 6 |

Slowest steps of build (dev): Build firmware 1.0 (p90 1.3); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.3 (p90 0.5); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of test: Run unit tests 0.3 (p90 0.3); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Release (other, 10 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| firmware / build (dev) | 4 | 2.1 | 2.5 | 2 |
| firmware / build (prod) | 10 | 1.7 | 2.5 | 2 |
| firmware / test | 10 | 0.6 | 0.7 | 2 |
| publish | 10 | 0.1 | 0.2 | 2 |
| tag | 10 | 0.1 | 0.1 | 2 |

Slowest steps of firmware / build (dev): Build firmware 1.7 (p90 2.2); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.2 (p90 0.4).

Slowest steps of firmware / build (prod): Build firmware 1.0 (p90 2.1); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of firmware / test: Run unit tests 0.3 (p90 0.4); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Provisioning (pull_request, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 1.6 | 2.8 | 0 |
| test | 7 | 0.1 | 0.2 | 2 |

### Provisioning (push, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 7 | 0.1 | 0.2 | 3 |
