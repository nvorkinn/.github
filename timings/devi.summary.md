# CI timings: nvor-labs/devi

Collected 2026-12-23T03:23:36Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 105 | 9 | 3.4 | 5.2 | +1% |
| CI | `.github/workflows/ci.yml` | ci | push | 68 | 4 | 3.6 | 6.4 | -78% |
| Deploy | `.github/workflows/deploy.yml` | release | push | 58 | 1 | 2.2 | 2.9 | too few runs |
| CI Android | `.github/workflows/ci-android.yml` | other | other | 13 | 2 | 4.9 | 5.7 | too few runs |
| CI iOS | `.github/workflows/ci-ios.yml` | other | other | 1 | 0 | - | - | too few runs |

## Daily trend (oldest first, 2026-12-03 to 2026-12-23)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: . . . . . . . . . . . . . . . . . 9.6 3.1 3.3 3.1
  - failed: . . . . . . . . . . . . . . . . . 0 2 7 0
- CI (push)
  - median: . . . . . . . . . . . . . . . . . 14.9 15.2 4.6 3.3
  - failed: . . . . . . . . . . . . . . . . . 0 3 1 0
- Deploy (push)
  - median: . . . . . . . . . . . . . . . . . . 1.2 2.0 2.2
  - failed: . . . . . . . . . . . . . . . . . . 1 0 0
- CI Android (other)
  - median: . . . . . . . . . . . . . . . . . . . 4.9 .
  - failed: . . . . . . . . . . . . . . . . . . . 2 .
- CI iOS (other)
  - median: . . . . . . . . . . . . . . . . . . . - .
  - failed: . . . . . . . . . . . . . . . . . . . 0 .

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 20 | 3.1 | 3.6 | 0 |
| server / server | 11 | 3.0 | 3.2 | 7 |
| android / test | 18 | 2.4 | 2.6 | 6 |
| android / build-and-lint | 18 | 2.2 | 2.5 | 7 |
| lint / lint | 20 | 1.4 | 1.6 | 7 |
| changes | 20 | 0.1 | 0.1 | 7 |
| android | 2 | 0.0 | 0.0 | 0 |
| ios | 20 | 0.0 | 0.0 | 0 |
| server | 9 | 0.0 | 0.0 | 0 |

Slowest steps of server / server: Test and assemble 2.5 (p90 2.6); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of android / test: Run the tests 1.7 (p90 2.0); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| android / android | 3 | 4.6 | 6.8 | 7 |
| android / test | 17 | 2.6 | 3.2 | 7 |
| server / server | 20 | 2.6 | 3.3 | 7 |
| android / build-and-lint | 17 | 2.5 | 3.0 | 7 |
| lint / lint | 20 | 1.5 | 1.9 | 6 |
| changes | 20 | 0.1 | 0.1 | 6 |
| ios | 20 | 0.0 | 0.0 | 0 |

Slowest steps of android / android: Test, assemble and lint 3.3 (p90 5.7); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.3 (p90 0.4); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Upload the Android lint findings 0.1 (p90 0.1).

Slowest steps of android / test: Run the tests 1.7 (p90 2.2); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1).

Slowest steps of server / server: Test and assemble 2.0 (p90 2.6); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### Deploy (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 20 | 1.2 | 1.4 | 6 |
| scan | 20 | 0.7 | 0.7 | 6 |
| deploy | 20 | 0.5 | 0.6 | 7 |

Slowest steps of image: Build and push the image 0.7 (p90 0.9); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of scan: Scan the image 0.4 (p90 0.5); Upload the findings 0.1 (p90 0.1).

Slowest steps of deploy: Deploy 0.2 (p90 0.2); Fetch the secrets from OpenBao 0.1 (p90 0.1).

### CI Android (other, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 5.9 | 5.9 | 0 |
| android | 11 | 4.7 | 5.5 | 6 |

Slowest steps of android: Test, assemble and lint 3.8 (p90 4.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1).
