# CI timings: nvor-labs/devi

Collected 2027-01-01T03:26:23Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CI | `.github/workflows/ci.yml` | ci | pull_request | 307 | 60 | 1.8 | 5.7 | -50% |
| Publish screenshots | `.github/workflows/publish-screenshots.yml` | release | other | 192 | 0 | 0.3 | 0.4 | -25% |
| CI | `.github/workflows/ci.yml` | ci | push | 136 | 9 | 5.3 | 7.2 | +33% (regression) |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 26 | 1 | 0.8 | 0.9 | +7% |
| CI Android | `.github/workflows/ci-android.yml` | other | other | 20 | 4 | 4.7 | 5.9 | -54% |
| Accept screenshots | `.github/workflows/accept-screenshots.yml` | ci | pull_request | 16 | 0 | 0.7 | 0.9 | -2% |
| Dependency submission | `.github/workflows/dependency-submission.yml` | ci | push | 9 | 0 | 1.2 | 1.6 | too few runs |
| CI iOS | `.github/workflows/ci-ios.yml` | other | other | 7 | 3 | 17.5 | 30.3 | too few runs |
| CI end to end | `.github/workflows/ci-e2e.yml` | other | other | 6 | 0 | 6.4 | 45.6 | too few runs |
| CI lint | `.github/workflows/ci-lint.yml` | other | other | 5 | 0 | 0.7 | 1.0 | too few runs |
| CI | `.github/workflows/ci.yml` | ci | other | 5 | 1 | 20.8 | 20.8 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 5 | 0 | 2.5 | 2.8 | too few runs |
| CI server | `.github/workflows/ci-server.yml` | other | other | 1 | 0 | 3.8 | 3.8 | too few runs |
| Image scan | `.github/workflows/image-scan.yml` | release | other | 1 | 0 | 0.9 | 0.9 | too few runs |

## Daily trend (oldest first, 2026-12-12 to 2027-01-01)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CI (pull_request)
  - median: . . . . . . . . 9.6 3.1 3.3 1.4 . . . . 3.4 3.0 4.2 0.8 1.8
  - failed: . . . . . . . . 0 2 7 0 . . . . 15 10 18 1 7
- Publish screenshots (other)
  - median: . . . . . . . . . . . . . . . . . 0.3 0.3 0.3 0.2
  - failed: . . . . . . . . . . . . . . . . . 0 0 0 0
- CI (push)
  - median: . . . . . . . . 14.9 15.2 4.6 1.6 . . . . 3.1 4.6 5.5 0.7 7.2
  - failed: . . . . . . . . 0 3 1 0 . . . . 1 0 1 3 0
- CodeQL (push)
  - median: . . . . . . . . . . . . . . . . . 0.8 0.8 - .
  - failed: . . . . . . . . . . . . . . . . . 0 0 1 .
- CI Android (other)
  - median: . . . . . . . . . . 4.9 . . . . . 2.9 . . . .
  - failed: . . . . . . . . . . 2 . . . . . 2 . . . .
- Accept screenshots (pull_request)
  - median: . . . . . . . . . . . . . . . . 0.6 0.7 0.7 . 0.6
  - failed: . . . . . . . . . . . . . . . . 0 0 0 . 0
- Dependency submission (push)
  - median: . . . . . . . . . . . . . . . . . 1.2 1.6 2.2 .
  - failed: . . . . . . . . . . . . . . . . . 0 0 0 .
- CI iOS (other)
  - median: . . . . . . . . . . - . . . . . . . 30.3 4.7 .
  - failed: . . . . . . . . . . 0 . . . . . . . 3 0 .
- CI end to end (other)
  - median: . . . . . . . . . . . . . . . . . 6.5 . 5.1 .
  - failed: . . . . . . . . . . . . . . . . . 0 . 0 .
- CI lint (other)
  - median: . . . . . . . . . . . . . . . . . 0.7 . . .
  - failed: . . . . . . . . . . . . . . . . . 0 . . .
- CI (other)
  - median: . . . . . . . . . . . . . . . . - . 20.8 . .
  - failed: . . . . . . . . . . . . . . . . 1 . 0 . .
- Release (other)
  - median: . . . . . . . . . . . . . . . . . 2.7 2.5 . .
  - failed: . . . . . . . . . . . . . . . . . 0 0 . .
- CI server (other)
  - median: . . . . . . . . . . . . . . . . 3.8 . . . .
  - failed: . . . . . . . . . . . . . . . . 0 . . . .
- Image scan (other)
  - median: . . . . . . . . . . . . . . . . . 0.9 . . .
  - failed: . . . . . . . . . . . . . . . . . 0 . . .

## Jobs (sampled runs with job detail)

### CI (pull_request, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 12 | 2.0 | 5.4 | 0 |
| android / build-and-lint | 6 | 1.8 | 5.2 | 2 |
| server / server | 9 | 1.8 | 3.6 | 6 |
| android / test | 6 | 1.3 | 2.6 | 4 |
| lint / lint | 7 | 1.1 | 1.1 | 5 |
| investigator / investigator | 1 | 0.8 | 0.8 | 5 |
| lint / scan | 16 | 0.4 | 0.5 | 6 |
| lint / static-lint | 9 | 0.2 | 0.3 | 7 |
| lint / kotlin-lint | 9 | 0.1 | 0.4 | 2 |
| changes | 16 | 0.1 | 0.1 | 6 |
| android | 10 | 0.0 | 0.0 | 0 |
| e2e | 16 | 0.0 | 0.0 | 0 |
| e2e-changes | 16 | 0.0 | 0.0 | 0 |
| ios | 16 | 0.0 | 0.0 | 0 |
| server | 7 | 0.0 | 0.0 | 0 |

Slowest steps of android / build-and-lint: Assemble and lint 1.5 (p90 3.3); Run detekt with types 0.2 (p90 1.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Upload the detekt findings 0.1 (p90 0.1).

Slowest steps of server / server: Test, assemble and measure coverage 1.5 (p90 2.6); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.1 (p90 0.2); Run detekt with types 0.1 (p90 0.6).

### Publish screenshots (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| publish | 20 | 0.1 | 0.2 | 6 |

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| android / build-and-lint | 20 | 5.0 | 6.8 | 6 |
| e2e / flows | 15 | 4.3 | 5.9 | 6 |
| android / test | 20 | 3.0 | 4.1 | 7 |
| lint / lint | 16 | 1.2 | 1.5 | 6 |
| server / server | 20 | 1.1 | 3.7 | 6 |
| lint / scan | 20 | 0.3 | 0.4 | 6 |
| lint / static-lint | 4 | 0.3 | 0.4 | 6 |
| lint / kotlin-lint | 4 | 0.1 | 0.1 | 7 |
| e2e-changes | 20 | 0.1 | 0.1 | 6 |
| changes | 20 | 0.0 | 0.0 | 0 |
| e2e | 5 | 0.0 | 0.0 | 0 |
| ios | 20 | 0.0 | 0.0 | 0 |

Slowest steps of android / build-and-lint: Assemble and lint 3.0 (p90 4.4); Run detekt with types 0.9 (p90 1.5); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.3); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.3); Upload the Android lint findings 0.1 (p90 0.1).

Slowest steps of e2e / flows: Run the flows 2.3 (p90 2.6); Build the app and the fake server 1.2 (p90 2.4); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.3 (p90 0.3); Make room for the emulator 0.3 (p90 0.3); Restore the emulator's snapshot 0.2 (p90 0.3).

Slowest steps of android / test: Run the tests 2.4 (p90 3.2); Post Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.3); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2).

### CodeQL (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (actions) | 20 | 0.7 | 0.7 | 6 |

Slowest steps of Analyze (actions): Run github/codeql-action/analyze@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.4 (p90 0.4); Run github/codeql-action/init@536ab0cf61cdc964bbc218ac93b5274e7c297b2c 0.1 (p90 0.2).

### CI Android (other, 15 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 5.9 | 5.9 | 0 |
| android | 11 | 4.7 | 5.5 | 6 |
| test | 4 | 2.7 | 11.8 | 6 |

Slowest steps of android: Test, assemble and lint 3.8 (p90 4.7); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2); Upload the Android lint findings 0.1 (p90 0.1); Measure coverage 0.1 (p90 0.1); Run android-actions/setup-android@be39fa834029ff78f1a44aa3bb0819b8fc2bd8fd 0.1 (p90 0.1).

Slowest steps of test: Times 9.4 (p90 9.4); Compile 1.8 (p90 1.8); Record the screenshots 1.2 (p90 2.0); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.6); Draw them again, to see that they come out the same 0.2 (p90 0.4).

### Accept screenshots (pull_request, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| accept-screenshots / accept | 16 | 0.3 | 0.3 | 6 |
| accept-screenshots / settle / all-checks | 16 | 0.1 | 0.1 | 6 |

Slowest steps of accept-screenshots / accept: Copy the checks to the new commit 0.1 (p90 0.1).

### Dependency submission (push, 9 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| submit | 9 | 1.1 | 1.4 | 6 |

Slowest steps of submit: Resolve and submit the dependencies 0.8 (p90 1.0); Post Resolve and submit the dependencies 0.2 (p90 0.3).

### CI iOS (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| ios | 2 | 14.9 | 25.2 | 152 |
| Global PR Status | 1 | 0.2 | 0.2 | 0 |

Slowest steps of ios: Run simulator tests 8.3 (p90 12.6); Link the device framework 4.8 (p90 9.7); Build the app for the simulator 1.2 (p90 1.9); Post Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.5 (p90 0.5); Run actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 0.1 (p90 0.1).

### CI end to end (other, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| flows | 6 | 5.3 | 6.0 | 14 |

Slowest steps of flows: Build the app and the fake server 2.1 (p90 2.9); Run the flows 1.6 (p90 2.1); Make the emulator's snapshot 0.7 (p90 1.5); Make room for the emulator 0.4 (p90 0.4); Restore the emulator's snapshot 0.2 (p90 0.3).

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

### Release (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| image | 5 | 1.2 | 1.5 | 7 |
| scan | 1 | 1.0 | 1.0 | 6 |
| scan / scan | 4 | 0.9 | 0.9 | 6 |
| attest | 4 | 0.2 | 0.2 | 6 |
| deploy / bump | 5 | 0.1 | 0.2 | 6 |
| release | 5 | 0.0 | 0.1 | 6 |
| tag | 5 | 0.0 | 0.1 | 6 |

Slowest steps of image: Build and push the image 0.8 (p90 1.1); Run gradle/actions/setup-gradle@e8fca55a592a1b6a1217db26eec54c8faaf5aceb 0.2 (p90 0.2).

Slowest steps of scan: Scan the image 0.6 (p90 0.6); Post Scan the image 0.2 (p90 0.2); Upload the findings 0.1 (p90 0.1).

Slowest steps of scan / scan: Scan the image 0.5 (p90 0.6); Post Scan the image 0.1 (p90 0.2); Upload the findings 0.1 (p90 0.1).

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
