# CI timings: nvor-labs/devi

Collected 2026-12-29T03:30:37Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 165 | 28 | 3.1 | 4.0 | +20% |
| CI | `.github/workflows/ci.yml` | ci | push | 89 | 5 | 3.3 | 4.3 | +1% |
| CI Android | `.github/workflows/ci-android.yml` | other | other | 20 | 4 | 4.7 | 5.9 | -54% |
| CI | `.github/workflows/ci.yml` | ci | other | 4 | 1 | - | - | too few runs |
| Accept screenshots | `.github/workflows/accept-screenshots.yml` | ci | pull_request | 3 | 0 | 0.6 | 0.7 | too few runs |
| CI iOS | `.github/workflows/ci-ios.yml` | other | other | 1 | 0 | - | - | too few runs |
| CI server | `.github/workflows/ci-server.yml` | other | other | 1 | 0 | 3.8 | 3.8 | too few runs |

## Daily trend (oldest first, 2026-12-09 to 2026-12-29)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: . . . . . . . . . . . 9.6 3.1 3.3 1.4 . . . . 3.4 -
  - failed: . . . . . . . . . . . 0 2 7 0 . . . . 15 4
- CI (push)
  - median: . . . . . . . . . . . 14.9 15.2 4.6 1.6 . . . . 3.1 5.8
  - failed: . . . . . . . . . . . 0 3 1 0 . . . . 1 0
- CI Android (other)
  - median: . . . . . . . . . . . . . 4.9 . . . . . 2.9 .
  - failed: . . . . . . . . . . . . . 2 . . . . . 2 .
- CI (other)
  - median: . . . . . . . . . . . . . . . . . . . - .
  - failed: . . . . . . . . . . . . . . . . . . . 1 .
- Accept screenshots (pull_request)
  - median: . . . . . . . . . . . . . . . . . . . 0.6 0.7
  - failed: . . . . . . . . . . . . . . . . . . . 0 0
- CI iOS (other)
  - median: . . . . . . . . . . . . . - . . . . . . .
  - failed: . . . . . . . . . . . . . 0 . . . . . . .
- CI server (other)
  - median: . . . . . . . . . . . . . . . . . . . 3.8 .
  - failed: . . . . . . . . . . . . . . . . . . . 0 .

## Jobs (sampled runs with job detail)

### CI (pull_request, 19 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| server / server | 15 | 3.1 | 3.5 | 7 |
| Global PR Status | 18 | 3.0 | 4.2 | 0 |
| android / test | 13 | 2.6 | 3.8 | 6 |
| android / build-and-lint | 13 | 2.4 | 2.8 | 6 |
| lint / lint | 19 | 1.4 | 1.8 | 7 |
| changes | 19 | 0.1 | 0.1 | 7 |
| android | 6 | 0.0 | 0.0 | 0 |
| e2e | 1 | 0.0 | 0.0 | 0 |
| ios | 19 | 0.0 | 0.0 | 0 |
| server | 4 | 0.0 | 0.0 | 0 |

Slowest steps of server / server: Test and assemble 2.6 (p90 3.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of android / test: Run the tests 1.9 (p90 3.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| e2e / flows | 2 | 5.6 | 6.7 | 7 |
| server / server | 20 | 2.5 | 3.3 | 6 |
| android / test | 20 | 2.0 | 3.3 | 6 |
| android / build-and-lint | 20 | 1.6 | 3.3 | 7 |
| lint / lint | 20 | 1.5 | 2.1 | 7 |
| changes | 20 | 0.1 | 0.1 | 6 |
| ios | 20 | 0.0 | 0.0 | 0 |

Slowest steps of e2e / flows: Run the flows 2.4 (p90 2.5); Build the app and the fake server 2.3 (p90 3.4); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.3); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.2).

Slowest steps of server / server: Test and assemble 1.9 (p90 2.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of android / test: Run the tests 1.1 (p90 2.4); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.3); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI Android (other, 15 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 5.9 | 5.9 | 0 |
| android | 11 | 4.7 | 5.5 | 6 |
| test | 4 | 2.7 | 11.8 | 6 |

Slowest steps of android: Test, assemble and lint 3.8 (p90 4.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1).

Slowest steps of test: Times 9.4 (p90 9.4); Compile 1.8 (p90 1.8); Record the screenshots 1.2 (p90 2.0); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.6); Draw them again, to see that they come out the same 0.2 (p90 0.4).

### Accept screenshots (pull_request, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| accept-screenshots / accept | 3 | 0.3 | 0.3 | 5 |
| accept-screenshots / settle / all-checks | 3 | 0.1 | 0.1 | 6 |

Slowest steps of accept-screenshots / accept: Copy the checks to the new commit 0.1 (p90 0.1).

Slowest steps of accept-screenshots / settle / all-checks: Settle the Global PR Status check 0.1 (p90 0.1).

### CI server (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| server | 1 | 3.6 | 3.6 | 7 |

Slowest steps of server: Test and assemble 3.2 (p90 3.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1).
