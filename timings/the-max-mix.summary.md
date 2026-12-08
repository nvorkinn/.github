# CI timings: nvorkinn/the-max-mix

Collected 2026-12-08T14:31:32Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 917 | 238 | 0.8 | 1.0 | -43% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 917 | 217 | 1.1 | 1.2 | +5% |
| CodeQL | `.github/workflows/codeql.yml` | ci | pull_request | 781 | 0 | 1.5 | 1.6 | +19% |
| E2E reports and screenshots | `.github/workflows/e2e-publish.yml` | ci | other | 774 | 4 | 0.5 | 0.7 | -48% |
| Image bundle | `.github/workflows/image.yml` | release | pull_request | 428 | 4 | 0.2 | 3.1 | +17% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 378 | 0 | 1.5 | 1.8 | -2% |
| Lint | `.github/workflows/lint.yml` | ci | push | 378 | 8 | 1.5 | 1.8 | +15% |
| Tests | `.github/workflows/tests.yml` | ci | push | 378 | 12 | 1.1 | 1.2 | +9% |
| Image bundle | `.github/workflows/image.yml` | release | other | 219 | 0 | 0.1 | 0.1 | +14% |
| Image bundle | `.github/workflows/image.yml` | release | push | 187 | 3 | 4.2 | 6.0 | -7% |
| Release | `.github/workflows/release.yml` | release | other | 122 | 2 | 3.7 | 4.6 | -18% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | other | 50 | 0 | 0.2 | 0.3 | +7% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | push | 36 | 0 | 0.2 | 0.3 | +17% |
| E2E | `.github/workflows/e2e.yml` | other | other | 21 | 4 | 1.4 | 1.6 | too few runs |
| Promote | `.github/workflows/promote.yml` | other | other | 5 | 0 | 9.0 | 9.3 | too few runs |
| Audit | `.github/workflows/audit.yml` | other | other | 3 | 2 | 0.2 | 0.2 | too few runs |
| CodeQL | `.github/workflows/codeql.yml` | ci | other | 3 | 0 | 1.7 | 1.8 | too few runs |
| Flutter proof | `.github/workflows/flutter-proof.yml` | other | other | 3 | 0 | 1.5 | 1.6 | too few runs |
| Stale words | `.github/workflows/stale-words.yml` | other | other | 2 | 1 | 0.5 | 0.5 | too few runs |
| Kiosk shell | `.github/workflows/kiosk-shell.yml` | other | other | 1 | 0 | 5.6 | 5.6 | too few runs |

## Daily trend (oldest first, 2026-11-18 to 2026-12-08)

Successful-run median in minutes, then failures; `.` is a day without runs.

- Lint (pull_request)
  - median: 1.6 1.5 1.7 1.6 1.6 1.4 1.4 1.4 1.4 1.3 1.6 1.5 0.8 0.8 . 0.9 0.8 0.7 1.3 0.8 0.8
  - failed: 2 30 9 10 36 12 72 1 3 10 23 5 3 10 . 0 4 6 0 2 0
- Tests (pull_request)
  - median: 2.0 1.8 1.5 1.6 1.5 1.1 1.0 1.0 1.0 1.0 1.0 1.1 1.1 1.1 . 1.2 1.2 1.1 1.1 1.0 1.1
  - failed: 3 61 12 13 26 17 36 1 2 10 16 4 4 4 . 0 1 4 0 3 0
- CodeQL (pull_request)
  - median: 0.9 1.1 1.1 1.0 1.1 1.1 1.1 1.1 1.4 1.3 1.4 1.3 1.4 1.4 . . . . . . .
  - failed: 0 0 0 0 0 0 0 0 0 0 0 0 0 0 . . . . . . .
- E2E reports and screenshots (other)
  - median: . . . . . 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 . 0.4 0.5 0.5 0.4 0.5 0.5
  - failed: . . . . . 0 1 0 0 0 1 0 0 1 . 0 1 0 0 0 0
- Image bundle (pull_request)
  - median: . . . . . . 2.4 0.2 0.2 0.2 0.2 0.2 0.2 0.2 . 0.2 0.2 0.2 0.2 0.2 0.2
  - failed: . . . . . . 1 0 0 0 0 0 0 0 . 0 0 0 0 1 2
- CodeQL (push)
  - median: 2.0 1.8 1.8 1.8 2.0 2.0 2.0 2.1 1.5 1.4 1.6 1.5 1.5 1.5 . 1.7 1.6 1.5 1.5 1.5 1.6
  - failed: 0 0 0 0 0 0 0 0 0 0 0 0 0 0 . 0 0 0 0 0 0
- Lint (push)
  - median: 1.3 1.5 1.6 1.6 1.7 1.5 1.4 1.4 1.4 1.4 1.5 1.5 1.5 1.6 . 1.6 1.6 1.5 1.4 1.6 1.5
  - failed: 0 0 0 0 0 0 3 1 0 0 0 0 0 4 . 0 0 0 0 0 0
- Tests (push)
  - median: 1.8 1.4 1.3 1.2 1.2 1.1 1.0 1.0 1.0 1.0 1.1 1.0 1.2 1.2 . 1.1 1.1 1.1 1.0 1.1 1.1
  - failed: 0 0 1 0 1 0 4 0 2 2 1 0 0 0 . 0 0 1 0 0 0
- Image bundle (other)
  - median: . . . . . . 0.1 0.1 0.1 0.1 0.1 0.1 0.1 0.1 . 0.1 0.1 0.1 0.1 0.1 0.1
  - failed: . . . . . . 0 0 0 0 0 0 0 0 . 0 0 0 0 0 0
- Image bundle (push)
  - median: . . . . . . 4.5 4.4 4.6 4.1 3.6 3.6 3.5 4.5 . 5.1 4.0 3.9 4.0 4.9 4.2
  - failed: . . . . . . 0 0 0 0 0 0 0 2 . 0 1 0 0 0 0
- Release (other)
  - median: 1.7 0.7 0.7 0.7 0.6 0.7 0.7 5.0 4.7 4.3 3.4 4.6 4.3 3.4 . 3.2 3.6 3.7 . . 4.2
  - failed: 0 0 0 0 0 0 0 0 0 0 0 0 0 0 . 0 0 0 . . 2
- Bump countdown-api (other)
  - median: . . . 0.2 0.2 0.2 0.2 . 0.2 0.3 0.2 0.2 0.3 0.4 . 0.2 0.3 0.2 0.2 0.3 0.2
  - failed: . . . 0 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 0 0
- Bump countdown-api (push)
  - median: . . . . 0.3 0.3 0.3 . 0.3 0.2 0.2 0.2 0.3 0.2 . 0.2 0.2 0.3 0.3 0.2 0.2
  - failed: . . . . 0 0 0 . 0 0 0 0 0 0 . 0 0 0 0 0 0
- E2E (other)
  - median: . 1.3 . . . 1.6 . . . . . . . 1.4 . . . . . . .
  - failed: . 1 . . . 3 . . . . . . . 0 . . . . . . .
- Promote (other)
  - median: . . . . . . . . . . . . . . . . . . . . 9.0
  - failed: . . . . . . . . . . . . . . . . . . . . 0
- Audit (other)
  - median: . . . . . - . . . . . . - . . . . . . 0.2 .
  - failed: . . . . . 1 . . . . . . 1 . . . . . . 0 .
- CodeQL (other)
  - median: . . . 1.7 . . . . . . 1.7 . . . . . . 1.3 . . .
  - failed: . . . 0 . . . . . . 0 . . . . . . 0 . . .
- Flutter proof (other)
  - median: . . . . . . 1.5 . . . . . . . . . . . . . .
  - failed: . . . . . . 0 . . . . . . . . . . . . . .
- Stale words (other)
  - median: . . . . . . . . . . . . - . . . . . . 0.5 .
  - failed: . . . . . . . . . . . . 1 . . . . . . 0 .
- Kiosk shell (other)
  - median: . . . . . . 5.6 . . . . . . . . . . . . . .
  - failed: . . . . . . 0 . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 1.3 | 2.8 | 0 |
| Type-aware lint | 20 | 0.6 | 0.8 | 2 |
| Lint | 20 | 0.5 | 0.6 | 2 |
| baseline-only / check | 20 | 0.1 | 0.1 | 2 |

Slowest steps of Type-aware lint: Run npm run lint 0.3 (p90 0.4); Run npm run typecheck 0.2 (p90 0.2).

Slowest steps of Lint: Run npm run format:check 0.2 (p90 0.2).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 5 | 2.2 | 3.1 | 0 |
| tests | 20 | 0.9 | 1.1 | 2 |
| e2e / test (1) | 20 | 0.6 | 0.6 | 2 |
| visual | 20 | 0.5 | 0.6 | 2 |
| e2e / test (2) | 20 | 0.5 | 0.6 | 2 |
| baseline-only / check | 20 | 0.1 | 0.1 | 2 |
| e2e / report | 20 | 0.0 | 0.0 | 0 |

Slowest steps of tests: Run npm run test:coverage 0.7 (p90 0.8).

Slowest steps of e2e / test (1): Run Playwright shard 0.3 (p90 0.4).

### CodeQL (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 2.1 | 2.6 | 0 |
| Analyze (javascript-typescript) | 20 | 1.4 | 1.5 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.1 (p90 1.2); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.4); Initialize CodeQL 0.2 (p90 0.2).

### E2E reports and screenshots (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| report / merge | 20 | 0.3 | 0.4 | 2 |
| screenshots | 20 | 0.2 | 0.3 | 1 |

### Image bundle (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 7 | 2.5 | 3.6 | 4 |
| Global PR Status | 7 | 1.9 | 4.3 | 0 |
| build / artefacts | 7 | 0.4 | 0.5 | 2 |
| plan | 20 | 0.1 | 0.2 | 2 |
| build | 13 | 0.0 | 0.0 | 0 |
| forget | 19 | 0.0 | 0.0 | 0 |
| publish | 19 | 0.0 | 0.0 | 0 |

Slowest steps of build / bundle: Build the bundle 1.6 (p90 1.7); Check the promoted bundle 0.3 (p90 0.3); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1); Install the build tools 0.1 (p90 0.1).

Slowest steps of build / artefacts: Fetch Linux Voice Assistant 0.2 (p90 0.2).

### CodeQL (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 20 | 1.4 | 1.6 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.1 (p90 1.4); Initialize CodeQL 0.1 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Type-aware lint | 20 | 1.3 | 1.6 | 2 |
| Lint | 20 | 0.6 | 0.6 | 2 |
| baseline-only / check | 20 | 0.1 | 0.1 | 2 |

Slowest steps of Type-aware lint: Run npm run lint 1.0 (p90 1.2); Run npm run typecheck 0.1 (p90 0.2).

Slowest steps of Lint: Run npm run format:check 0.1 (p90 0.2).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| tests | 20 | 1.0 | 1.1 | 2 |
| e2e / test (1) | 20 | 0.6 | 0.6 | 2 |
| e2e / test (2) | 20 | 0.5 | 0.7 | 2 |
| visual | 20 | 0.5 | 0.7 | 2 |
| baseline-only / check | 20 | 0.1 | 0.1 | 2 |
| e2e / report | 20 | 0.0 | 0.0 | 0 |

Slowest steps of tests: Run npm run test:coverage 0.8 (p90 0.8).

Slowest steps of e2e / test (1): Run Playwright shard 0.3 (p90 0.3).

Slowest steps of e2e / test (2): Run Playwright shard 0.2 (p90 0.3).

### Image bundle (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| forget | 20 | 0.1 | 0.1 | 2 |
| build | 20 | 0.0 | 0.0 | 0 |
| plan | 20 | 0.0 | 0.0 | 0 |
| publish | 20 | 0.0 | 0.0 | 0 |

### Image bundle (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| publish | 19 | 1.9 | 2.6 | 2 |
| build / bundle | 20 | 1.6 | 3.0 | 4 |
| build / artefacts | 20 | 0.4 | 0.6 | 2 |
| plan | 20 | 0.1 | 0.2 | 2 |
| forget | 19 | 0.0 | 0.0 | 0 |

Slowest steps of publish: Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 1.0 (p90 1.6); Publish to the channel 0.8 (p90 0.9).

Slowest steps of build / bundle: Build the bundle 1.0 (p90 1.2); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.2 (p90 0.2); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.2); Install the build tools 0.1 (p90 0.2).

Slowest steps of build / artefacts: Fetch Linux Voice Assistant 0.1 (p90 0.2).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle / bundle | 19 | 1.6 | 2.1 | 4 |
| publish | 20 | 1.0 | 2.1 | 2 |
| bundle / artefacts | 19 | 0.5 | 0.6 | 2 |
| release | 13 | 0.4 | 0.5 | 2 |
| check | 20 | 0.1 | 0.1 | 2 |
| bundle | 1 | 0.0 | 0.0 | 0 |

Slowest steps of bundle / bundle: Build the bundle 0.9 (p90 1.1); Fetch the signing key from Vaultwarden 0.3 (p90 0.3); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.2 (p90 0.2); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.2); Install the build tools 0.1 (p90 0.2).

Slowest steps of publish: Publish the GitHub release 0.6 (p90 0.9); Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 0.3 (p90 1.1); Point the beta channel at the release 0.1 (p90 0.1).

Slowest steps of bundle / artefacts: Fetch Linux Voice Assistant 0.2 (p90 0.2).

### Bump countdown-api (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 20 | 0.2 | 0.3 | 2 |

Slowest steps of bump: Move the submodule to countdown-api's main and open or update the PR 0.1 (p90 0.1).

### Bump countdown-api (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 20 | 0.2 | 0.2 | 2 |

### E2E (other, 18 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (1) | 18 | 0.9 | 1.0 | 2 |
| test (2) | 18 | 0.9 | 1.0 | 2 |
| test (3) | 15 | 0.8 | 1.0 | 2 |
| test (4) | 12 | 0.8 | 0.9 | 2 |
| report | 3 | 0.3 | 0.3 | 2 |
| report / merge | 15 | 0.3 | 0.5 | 2 |

Slowest steps of test (1): Run Playwright shard 0.7 (p90 0.8); Run npm run test:e2e -- --shard=1/3 0.7 (p90 0.7); Run npm run test:e2e -- --shard=1/2 0.6 (p90 0.6).

Slowest steps of test (2): Run npm run test:e2e -- --shard=2/2 0.9 (p90 0.9); Run npm run test:e2e -- --shard=2/3 0.7 (p90 0.8); Run Playwright shard 0.7 (p90 0.7).

Slowest steps of test (3): Run Playwright shard 0.7 (p90 0.8); Run npm run test:e2e -- --shard=3/3 0.6 (p90 0.6).

### Promote (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| promote | 1 | 5.0 | 5.0 | 2 |
| publish-flash-image | 1 | 2.7 | 2.7 | 2 |
| flash-image / build | 3 | 2.6 | 3.0 | 2 |
| publish | 4 | 1.9 | 3.0 | 2 |
| bundle | 4 | 1.8 | 3.1 | 2 |
| flash-image / publish | 3 | 1.6 | 3.8 | 1 |
| check | 4 | 0.1 | 0.1 | 2 |

Slowest steps of promote: Build the cards 1.6 (p90 1.6); Publish the flash-image pre-release 1.0 (p90 1.0); Publish the stable release 0.9 (p90 0.9); Make the stable bundle 0.7 (p90 0.7); Download the beta bundle 0.6 (p90 0.6).

Slowest steps of publish-flash-image: Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 1.7 (p90 1.7); Publish the flash-image pre-release 1.0 (p90 1.0).

Slowest steps of flash-image / build: Build the card 1.6 (p90 1.7); Download the bundle 0.6 (p90 0.8); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.3 (p90 0.3); Install the tools 0.1 (p90 0.1).

### Audit (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| audit | 1 | 0.2 | 0.2 | 2 |

### CodeQL (other, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 4 | 1.6 | 1.8 | 2 |
| Analyze (actions) | 4 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.3 (p90 1.4); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.2 (p90 0.2).

### Flutter proof (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle | 3 | 1.4 | 1.6 | 2 |
| Global PR Status | 2 | 0.8 | 0.9 | 0 |

Slowest steps of bundle: Install Flutter and flutterpi_tool 0.9 (p90 0.9); Run flutterpi_tool build --arch=arm64 --cpu=pi5 --release 0.3 (p90 0.4); Run flutter analyze 0.1 (p90 0.1).

### Stale words (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| stale-words | 1 | 0.4 | 0.4 | 2 |

Slowest steps of stale-words: Run actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce 0.2 (p90 0.2); Run npm run lint:stale-words 0.1 (p90 0.1).

### Kiosk shell (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 1 | 5.3 | 5.3 | 4 |
| publish | 1 | 0.1 | 0.1 | 1 |

Slowest steps of build: Run cargo build --release 1.9 (p90 1.9); Post Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 1.4 (p90 1.4); Run cargo test 1.1 (p90 1.1); Install the build tools and WebKitGTK 0.6 (p90 0.6); Initialize containers 0.1 (p90 0.1).
