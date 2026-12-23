# CI timings: nvor-labs/countdown-esp32

Collected 2026-12-23T03:23:36Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Firmware | `.github/workflows/firmware.yml` | ci | pull_request | 62 | 0 | 1.8 | 2.5 | +15% |
| Firmware | `.github/workflows/firmware.yml` | ci | push | 49 | 0 | 1.9 | 2.6 | -9% |
| Release | `.github/workflows/release.yml` | release | other | 6 | 0 | 2.4 | 2.9 | too few runs |
| Provisioning | `.github/workflows/provision.yml` | ci | pull_request | 3 | 0 | 0.2 | 0.3 | too few runs |
| Provisioning | `.github/workflows/provision.yml` | ci | push | 3 | 0 | 0.3 | 0.3 | too few runs |

## Daily trend (oldest first, 2026-12-03 to 2026-12-23)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Firmware (pull_request)
  - median: . 2.6 2.5 2.7 2.6 2.5 2.6 2.7 1.8 1.9 1.8 1.4 1.8 . . . 1.8 . 2.2 2.0 .
  - failed: . 0 0 0 0 0 0 0 0 0 0 0 0 . . . 0 . 0 0 .
- Firmware (push)
  - median: . 2.6 2.4 2.0 . 2.6 2.6 2.6 1.8 1.5 1.6 . 1.7 . . . 1.9 . 1.9 1.6 .
  - failed: . 0 0 0 . 0 0 0 0 0 0 . 0 . . . 0 . 0 0 .
- Release (other)
  - median: . 2.9 . . . . . . . 2.0 4.4 . 1.7 . . . 2.0 . . 2.2 .
  - failed: . 0 . . . . . . . 0 0 . 0 . . . 0 . . 0 .
- Provisioning (pull_request)
  - median: . 0.2 . . . . . . . . . 0.2 . . . . 0.3 . . . .
  - failed: . 0 . . . . . . . . . 0 . . . . 0 . . . .
- Provisioning (push)
  - median: . 0.2 . . . . . . . . . . 0.3 . . . 0.2 . . . .
  - failed: . 0 . . . . . . . . . . 0 . . . 0 . . . .

## Jobs (sampled runs with job detail)

### Firmware (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 18 | 1.9 | 2.1 | 0 |
| build (prod) | 20 | 1.7 | 1.9 | 2 |
| test | 20 | 0.5 | 0.8 | 2 |

Slowest steps of build (prod): Build firmware 1.0 (p90 1.3); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of test: Run unit tests 0.2 (p90 0.4); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Firmware (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build (prod) | 1 | 1.7 | 1.7 | 2 |
| build (dev) | 20 | 1.7 | 1.9 | 2 |
| test | 20 | 0.6 | 0.7 | 2 |

Slowest steps of build (prod): Build firmware 0.8 (p90 0.8); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.5 (p90 0.5); Install PlatformIO 0.1 (p90 0.1); Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 0.1 (p90 0.1).

Slowest steps of build (dev): Build firmware 1.0 (p90 1.3); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5); Install PlatformIO 0.1 (p90 0.1).

Slowest steps of test: Run unit tests 0.2 (p90 0.3); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Release (other, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| firmware / build (dev) | 4 | 2.1 | 2.5 | 2 |
| firmware / build (prod) | 8 | 2.0 | 2.5 | 2 |
| firmware / test | 8 | 0.6 | 0.7 | 2 |
| publish | 8 | 0.1 | 0.2 | 2 |
| tag | 8 | 0.1 | 0.1 | 2 |

Slowest steps of firmware / build (dev): Build firmware 1.7 (p90 2.2); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.2 (p90 0.4).

Slowest steps of firmware / build (prod): Build firmware 0.9 (p90 2.1); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5).

Slowest steps of firmware / test: Run unit tests 0.3 (p90 0.4); Install PlatformIO and gcovr 0.1 (p90 0.1).

### Provisioning (pull_request, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 3 | 1.6 | 2.8 | 0 |
| test | 6 | 0.1 | 0.1 | 2 |

### Provisioning (push, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test | 6 | 0.2 | 0.2 | 2 |
