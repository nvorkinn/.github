# CI timings: nvor-labs/devi

Collected 2026-12-30T04:19:41Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 268 | 41 | 3.9 | 6.8 | +69% (regression) |
| Publish screenshots | `.github/workflows/publish-screenshots.yml` | release | other | 136 | 0 | 0.3 | 0.6 | +38% |
| CI | `.github/workflows/ci.yml` | ci | push | 120 | 6 | 4.4 | 6.5 | +17% |
| CI Android | `.github/workflows/ci-android.yml` | other | other | 20 | 4 | 4.7 | 5.9 | -54% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 16 | 0 | 0.8 | 0.9 | +0% |
| Accept screenshots | `.github/workflows/accept-screenshots.yml` | ci | pull_request | 8 | 0 | 0.7 | 0.7 | too few runs |
| Dependency submission | `.github/workflows/dependency-submission.yml` | ci | push | 8 | 0 | 1.2 | 1.4 | too few runs |
| CI end to end | `.github/workflows/ci-e2e.yml` | other | other | 5 | 0 | 6.5 | 46.0 | too few runs |
| CI lint | `.github/workflows/ci-lint.yml` | other | other | 5 | 0 | 0.7 | 1.0 | too few runs |
| CI | `.github/workflows/ci.yml` | ci | other | 5 | 1 | 20.8 | 20.8 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 3 | 0 | 2.5 | 2.7 | too few runs |
| CI iOS | `.github/workflows/ci-ios.yml` | other | other | 1 | 0 | - | - | too few runs |
| CI server | `.github/workflows/ci-server.yml` | other | other | 1 | 0 | 3.8 | 3.8 | too few runs |
| Image scan | `.github/workflows/image-scan.yml` | release | other | 1 | 0 | 0.9 | 0.9 | too few runs |

## Daily trend (oldest first, 2026-12-10 to 2026-12-30)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: . . . . . . . . . . 9.6 3.1 3.3 1.4 . . . . 3.4 3.0 3.5
  - failed: . . . . . . . . . . 0 2 7 0 . . . . 15 10 7
- Publish screenshots (other)
  - median: . . . . . . . . . . . . . . . . . . . 0.3 0.4
  - failed: . . . . . . . . . . . . . . . . . . . 0 0
- CI (push)
  - median: . . . . . . . . . . 14.9 15.2 4.6 1.6 . . . . 3.1 4.6 5.3
  - failed: . . . . . . . . . . 0 3 1 0 . . . . 1 0 1
- CI Android (other)
  - median: . . . . . . . . . . . . 4.9 . . . . . 2.9 . .
  - failed: . . . . . . . . . . . . 2 . . . . . 2 . .
- CodeQL (push)
  - median: . . . . . . . . . . . . . . . . . . . 0.8 0.8
  - failed: . . . . . . . . . . . . . . . . . . . 0 0
- Accept screenshots (pull_request)
  - median: . . . . . . . . . . . . . . . . . . 0.6 0.7 0.7
  - failed: . . . . . . . . . . . . . . . . . . 0 0 0
- Dependency submission (push)
  - median: . . . . . . . . . . . . . . . . . . . 1.2 1.6
  - failed: . . . . . . . . . . . . . . . . . . . 0 0
- CI end to end (other)
  - median: . . . . . . . . . . . . . . . . . . . 6.5 .
  - failed: . . . . . . . . . . . . . . . . . . . 0 .
- CI lint (other)
  - median: . . . . . . . . . . . . . . . . . . . 0.7 .
  - failed: . . . . . . . . . . . . . . . . . . . 0 .
- CI (other)
  - median: . . . . . . . . . . . . . . . . . . - . 20.8
  - failed: . . . . . . . . . . . . . . . . . . 1 . 0
- Release (other)
  - median: . . . . . . . . . . . . . . . . . . . 2.7 2.5
  - failed: . . . . . . . . . . . . . . . . . . . 0 0
- CI iOS (other)
  - median: . . . . . . . . . . . . - . . . . . . . .
  - failed: . . . . . . . . . . . . 0 . . . . . . . .
- CI server (other)
  - median: . . . . . . . . . . . . . . . . . . 3.8 . .
  - failed: . . . . . . . . . . . . . . . . . . 0 . .
- Image scan (other)
  - median: . . . . . . . . . . . . . . . . . . . 0.9 .
  - failed: . . . . . . . . . . . . . . . . . . . 0 .

## Jobs (sampled runs with job detail)

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| android / build-and-lint | 12 | 5.6 | 7.9 | 6 |
| Global PR Status | 19 | 4.1 | 6.7 | 0 |
| server / server | 14 | 3.4 | 4.1 | 6 |
| android / test | 12 | 3.1 | 3.5 | 6 |
| lint / lint | 20 | 1.0 | 1.9 | 6 |
| lint / scan | 19 | 0.3 | 0.3 | 6 |
| changes | 20 | 0.1 | 0.1 | 7 |
| android | 8 | 0.0 | 0.0 | 0 |
| e2e | 20 | 0.0 | 0.0 | 0 |
| e2e-changes | 20 | 0.0 | 0.0 | 0 |
| ios | 20 | 0.0 | 0.0 | 0 |
| server | 6 | 0.0 | 0.0 | 0 |

Slowest steps of android / build-and-lint: Assemble and lint 3.9 (p90 5.7); Run detekt with types 1.1 (p90 1.6); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Upload the detekt findings 0.1 (p90 0.1).

Slowest steps of server / server: Test, assemble and measure coverage 2.5 (p90 3.2); Run detekt with types 0.5 (p90 0.6); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Upload the detekt findings 0.1 (p90 0.1).

### Publish screenshots (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| publish | 20 | 0.2 | 0.2 | 6 |

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| e2e / flows | 14 | 4.3 | 5.5 | 6 |
| server / server | 20 | 2.5 | 3.9 | 6 |
| android / build-and-lint | 20 | 2.3 | 6.7 | 6 |
| android / test | 20 | 2.1 | 4.0 | 7 |
| lint / lint | 20 | 1.1 | 1.9 | 6 |
| lint / scan | 15 | 0.3 | 0.3 | 6 |
| e2e-changes | 20 | 0.1 | 0.1 | 7 |
| changes | 20 | 0.0 | 0.0 | 0 |
| e2e | 6 | 0.0 | 0.0 | 0 |
| ios | 20 | 0.0 | 0.0 | 0 |

Slowest steps of e2e / flows: Run the flows 2.2 (p90 2.4); Build the app and the fake server 1.2 (p90 2.3); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.3 (p90 0.4); Restore the emulator's snapshot 0.2 (p90 0.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2).

Slowest steps of server / server: Test, assemble and measure coverage 1.3 (p90 2.9); Run detekt with types 0.4 (p90 0.4); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Upload the detekt findings 0.1 (p90 0.1); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2).

Slowest steps of android / build-and-lint: Assemble and lint 1.4 (p90 5.4); Run detekt with types 0.9 (p90 1.5); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.4); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.3); Upload the Android lint findings 0.1 (p90 0.1).

### CI Android (other, 15 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 5.9 | 5.9 | 0 |
| android | 11 | 4.7 | 5.5 | 6 |
| test | 4 | 2.7 | 11.8 | 6 |

Slowest steps of android: Test, assemble and lint 3.8 (p90 4.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1).

Slowest steps of test: Times 9.4 (p90 9.4); Compile 1.8 (p90 1.8); Record the screenshots 1.2 (p90 2.0); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.6); Draw them again, to see that they come out the same 0.2 (p90 0.4).

### CodeQL (push, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (actions) | 16 | 0.6 | 0.7 | 6 |

Slowest steps of Analyze (actions): Run github/codeql-action/analyze@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.4 (p90 0.4); Run github/codeql-action/init@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.1 (p90 0.2).

### Accept screenshots (pull_request, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| accept-screenshots / accept | 8 | 0.3 | 0.3 | 6 |
| accept-screenshots / settle / all-checks | 8 | 0.1 | 0.1 | 6 |

Slowest steps of accept-screenshots / accept: Copy the checks to the new commit 0.1 (p90 0.1).

### Dependency submission (push, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| submit | 8 | 1.1 | 1.2 | 6 |

Slowest steps of submit: Resolve and submit the dependencies 0.8 (p90 1.0); Post Resolve and submit the dependencies 0.2 (p90 0.2).

### CI end to end (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| flows | 5 | 5.5 | 6.1 | 16 |

Slowest steps of flows: Build the app and the fake server 2.2 (p90 2.9); Make the emulator's snapshot 1.4 (p90 1.5); Run the flows 1.2 (p90 2.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Post Cache the emulator's snapshot 0.1 (p90 0.2).

### CI lint (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| lint | 5 | 0.6 | 0.8 | 6 |

Slowest steps of lint: Check formatting and run detekt 0.3 (p90 0.3); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.3).

### CI (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| ios / ios | 1 | 14.4 | 14.4 | 302 |
| e2e / flows | 1 | 3.1 | 3.1 | 7 |
| android / build-and-lint | 1 | 1.1 | 1.1 | 7 |
| lint / lint | 1 | 1.0 | 1.0 | 14 |
| android / test | 1 | 0.8 | 0.8 | 6 |
| server / server | 1 | 0.8 | 0.8 | 5 |
| lint / scan | 1 | 0.3 | 0.3 | 7 |
| changes | 1 | 0.0 | 0.0 | 0 |
| e2e-changes | 1 | 0.0 | 0.0 | 0 |

Slowest steps of ios / ios: Run simulator tests 7.2 (p90 7.2); Link the device framework 5.7 (p90 5.7); Build the app for the simulator 0.9 (p90 0.9); Post Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.3 (p90 0.3); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

Slowest steps of e2e / flows: Run the flows 2.0 (p90 2.0); Build the app and the fake server 0.4 (p90 0.4); Restore the emulator's snapshot 0.2 (p90 0.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Install Maestro 0.1 (p90 0.1).

Slowest steps of android / build-and-lint: Assemble and lint 0.4 (p90 0.4); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Upload the detekt findings 0.1 (p90 0.1); Upload the release build's Android lint findings 0.1 (p90 0.1).

### Release (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 3 | 1.2 | 1.2 | 15 |
| scan | 1 | 1.0 | 1.0 | 6 |
| scan / scan | 2 | 0.8 | 0.9 | 6 |
| attest | 2 | 0.2 | 0.2 | 6 |
| deploy / bump | 3 | 0.2 | 0.2 | 6 |
| release | 3 | 0.0 | 0.1 | 6 |
| tag | 3 | 0.0 | 0.1 | 7 |

Slowest steps of image: Build and push the image 0.8 (p90 0.8); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2).

Slowest steps of scan: Scan the image 0.6 (p90 0.6); Post Scan the image 0.2 (p90 0.2); Upload the findings 0.1 (p90 0.1).

Slowest steps of scan / scan: Scan the image 0.5 (p90 0.5); Post Scan the image 0.2 (p90 0.2); Upload the findings 0.1 (p90 0.1).

### CI server (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| server | 1 | 3.6 | 3.6 | 7 |

Slowest steps of server: Test and assemble 3.2 (p90 3.2); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1).

### Image scan (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| scan | 1 | 0.8 | 0.8 | 4 |

Slowest steps of scan: Scan the image 0.5 (p90 0.5); Post Scan the image 0.1 (p90 0.1); Upload the findings 0.1 (p90 0.1).
