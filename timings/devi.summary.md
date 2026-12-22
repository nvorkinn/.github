# CI timings: nvor-labs/devi

Collected 2026-12-22T03:23:14Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 37 | 2 | 2.8 | 9.2 | -61% |
| CI | `.github/workflows/ci.yml` | ci | push | 21 | 3 | 15.2 | 23.2 | +8% |
| Deploy | `.github/workflows/deploy.yml` | release | push | 11 | 1 | 1.7 | 2.0 | too few runs |
| CI Android | `.github/workflows/ci-android.yml` | other | other | 2 | 0 | 1.7 | 1.7 | too few runs |
| CI iOS | `.github/workflows/ci-ios.yml` | other | other | 1 | 0 | - | - | too few runs |

## Daily trend (oldest first, 2026-12-02 to 2026-12-22)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: . . . . . . . . . . . . . . . . . . 9.6 3.1 1.4
  - failed: . . . . . . . . . . . . . . . . . . 0 2 0
- CI (push)
  - median: . . . . . . . . . . . . . . . . . . 14.9 15.2 16.3
  - failed: . . . . . . . . . . . . . . . . . . 0 3 0
- Deploy (push)
  - median: . . . . . . . . . . . . . . . . . . . 1.2 1.7
  - failed: . . . . . . . . . . . . . . . . . . . 1 0
- CI Android (other)
  - median: . . . . . . . . . . . . . . . . . . . . 1.7
  - failed: . . . . . . . . . . . . . . . . . . . . 0
- CI iOS (other)
  - median: . . . . . . . . . . . . . . . . . . . . -
  - failed: . . . . . . . . . . . . . . . . . . . . 0

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| android / android | 10 | 2.5 | 2.8 | 7 |
| Global PR Status | 18 | 1.4 | 3.3 | 0 |
| server / server | 11 | 1.2 | 1.7 | 6 |
| changes | 20 | 0.1 | 0.1 | 7 |
| android | 10 | 0.0 | 0.0 | 0 |
| ios | 20 | 0.0 | 0.0 | 0 |
| server | 9 | 0.0 | 0.0 | 0 |

Slowest steps of android / android: Test, assemble and lint 1.9 (p90 2.4); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of server / server: Test and assemble 0.9 (p90 1.4); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI (push, 18 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| ios / ios | 18 | 10.8 | 11.9 | 3 |
| android / android | 18 | 2.4 | 3.1 | 6 |
| server / server | 18 | 1.2 | 1.8 | 7 |
| changes | 18 | 0.1 | 0.1 | 6 |

Slowest steps of ios / ios: Link the device framework 5.7 (p90 6.7); Run simulator tests 1.5 (p90 5.2); Build the app for the simulator 0.9 (p90 1.1); Post Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5); Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.4 (p90 0.5).

Slowest steps of android / android: Test, assemble and lint 1.7 (p90 2.4); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of server / server: Test and assemble 0.9 (p90 1.2); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### Deploy (push, 10 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 10 | 0.9 | 1.3 | 7 |
| deploy | 10 | 0.4 | 0.5 | 6 |

Slowest steps of image: Build and push the image 0.5 (p90 0.8); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of deploy: Deploy 0.1 (p90 0.2).

### CI Android (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| android | 2 | 1.6 | 1.6 | 5 |

Slowest steps of android: Test, assemble and lint 1.1 (p90 1.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1).
