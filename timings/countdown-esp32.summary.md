# CI timings: nvorkinn/countdown-esp32

Collected 2026-12-11T19:40:38Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Firmware | `.github/workflows/firmware.yml` | ci | pull_request | 40 | 0 | 2.5 | 2.8 | -29% |
| Firmware | `.github/workflows/firmware.yml` | ci | push | 30 | 0 | 2.4 | 2.8 | -29% |
| Release | `.github/workflows/release.yml` | release | other | 3 | 0 | 2.7 | 2.9 | too few runs |
| Provisioning | `.github/workflows/provision.yml` | ci | pull_request | 1 | 0 | 0.2 | 0.3 | too few runs |
| Provisioning | `.github/workflows/provision.yml` | ci | push | 1 | 0 | 0.3 | 0.7 | too few runs |

## Daily trend (oldest first, 2026-11-21 to 2026-12-11)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Firmware (pull_request)
  - median: . . 2.7 . . . 2.2 . . . . . . 2.6 2.5 2.7 2.6 2.5 2.6 2.7 1.8
  - failed: . . 0 . . . 0 . . . . . . 0 0 0 0 0 0 0 0
- Firmware (push)
  - median: . . 2.4 . . . . 2.3 . . . . . 2.6 2.4 2.0 . 2.6 2.6 2.6 1.8
  - failed: . . 0 . . . . 0 . . . . . 0 0 0 . 0 0 0 0
- Release (other)
  - median: . . 2.6 . . . . . 2.7 . . . . 2.9 . . . . . . .
  - failed: . . 0 . . . . . 0 . . . . 0 . . . . . . .
- Provisioning (pull_request)
  - median: . . . . . . . . . . . . . 0.2 . . . . . . .
  - failed: . . . . . . . . . . . . . 0 . . . . . . .
- Provisioning (push)
  - median: . . . . . . . . . . . . . 0.2 . . . . . . .
  - failed: . . . . . . . . . . . . . 0 . . . . . . .

## Jobs (sampled runs with job detail)

### Firmware (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 20 | 2.1 | 2.8 | 0 |
| build (prod) | 20 | 2.0 | 2.6 | 2 |
| build (dev) | 20 | 2.0 | 2.6 | 2 |
| test | 20 | 0.6 | 0.8 | 2 |

Slowest steps of build (prod): Build firmware 1.5 (p90 2.2); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.3 (p90 0.4); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of build (dev): Build firmware 1.5 (p90 2.1); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.2 (p90 0.4); Install PlatformIO 0.1 (p90 0.1).

### Firmware (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build (dev) | 20 | 2.1 | 2.5 | 2 |
| build (prod) | 20 | 2.0 | 2.6 | 2 |
| test | 20 | 0.6 | 0.9 | 2 |

Slowest steps of build (dev): Build firmware 1.7 (p90 2.1); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.2 (p90 0.4); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of build (prod): Build firmware 1.6 (p90 2.2); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.2 (p90 0.4); Install PlatformIO 0.1 (p90 0.2).

Slowest steps of test: Run unit tests 0.3 (p90 0.5); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Release (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| firmware / build (prod) | 3 | 2.5 | 2.5 | 1 |
| firmware / build (dev) | 3 | 2.4 | 2.5 | 2 |
| firmware / test | 3 | 0.7 | 0.8 | 2 |
| publish | 3 | 0.1 | 0.2 | 2 |
| tag | 3 | 0.1 | 0.1 | 1 |

Slowest steps of firmware / build (prod): Build firmware 2.1 (p90 2.2); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1).

Slowest steps of firmware / build (dev): Build firmware 1.9 (p90 2.2); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.2); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of firmware / test: Run unit tests 0.4 (p90 0.5); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Provisioning (pull_request, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 2.8 | 2.8 | 0 |
| test | 4 | 0.1 | 0.3 | 2 |

### Provisioning (push, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 4 | 0.2 | 0.2 | 2 |
