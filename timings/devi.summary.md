# CI timings: nvor-labs/devi

Collected 2026-12-28T21:32:48Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 133 | 14 | 3.1 | 3.5 | -58% |
| CI | `.github/workflows/ci.yml` | ci | push | 80 | 4 | 3.4 | 5.2 | -33% |
| CI Android | `.github/workflows/ci-android.yml` | other | other | 13 | 2 | 4.9 | 5.7 | too few runs |
| CI iOS | `.github/workflows/ci-ios.yml` | other | other | 1 | 0 | - | - | too few runs |

## Daily trend (oldest first, 2026-12-08 to 2026-12-28)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: . . . . . . . . . . . . 9.6 3.1 3.3 1.4 . . . . 3.2
  - failed: . . . . . . . . . . . . 0 2 7 0 . . . . 5
- CI (push)
  - median: . . . . . . . . . . . . 14.9 15.2 4.6 1.6 . . . . 3.1
  - failed: . . . . . . . . . . . . 0 3 1 0 . . . . 0
- CI Android (other)
  - median: . . . . . . . . . . . . . . 4.9 . . . . . .
  - failed: . . . . . . . . . . . . . . 2 . . . . . .
- CI iOS (other)
  - median: . . . . . . . . . . . . . . - . . . . . .
  - failed: . . . . . . . . . . . . . . 0 . . . . . .

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| server / server | 14 | 2.9 | 3.4 | 6 |
| Global PR Status | 19 | 2.7 | 3.6 | 0 |
| android / test | 7 | 2.5 | 2.5 | 6 |
| android / build-and-lint | 7 | 2.1 | 2.5 | 7 |
| lint / lint | 20 | 1.4 | 1.6 | 7 |
| changes | 20 | 0.1 | 0.1 | 6 |
| android | 13 | 0.0 | 0.0 | 0 |
| ios | 20 | 0.0 | 0.0 | 0 |
| server | 6 | 0.0 | 0.0 | 0 |

Slowest steps of server / server: Test and assemble 2.4 (p90 2.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2).

Slowest steps of android / test: Run the tests 1.8 (p90 1.9); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| server / server | 20 | 2.5 | 3.3 | 6 |
| lint / lint | 20 | 1.4 | 1.6 | 6 |
| android / test | 20 | 1.3 | 3.0 | 7 |
| android / build-and-lint | 20 | 1.3 | 2.6 | 7 |
| changes | 20 | 0.1 | 0.1 | 6 |
| ios | 20 | 0.0 | 0.0 | 0 |

Slowest steps of server / server: Test and assemble 2.0 (p90 2.6); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of lint / lint: Check formatting and run detekt 0.4 (p90 0.6); Upload the detekt app-android findings 0.1 (p90 0.1); Upload the detekt app-shared findings 0.1 (p90 0.1); Upload the detekt core findings 0.1 (p90 0.1); Upload the detekt server findings 0.1 (p90 0.1).

Slowest steps of android / test: Run the tests 0.5 (p90 2.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI Android (other, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 5.9 | 5.9 | 0 |
| android | 11 | 4.7 | 5.5 | 6 |

Slowest steps of android: Test, assemble and lint 3.8 (p90 4.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1).
