# CI timings: nvor-labs/the-max-mix

Collected 2026-12-21T03:25:27Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| E2E reports and screenshots | `.github/workflows/e2e-publish.yml` | ci | other | 629 | 4 | 0.4 | 0.5 | +17% |
| Image bundle | `.github/workflows/image.yml` | release | pull_request | 400 | 3 | 0.3 | 2.3 | +15% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 392 | 39 | 1.0 | 2.1 | +11% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 392 | 58 | 1.2 | 1.8 | -2% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 231 | 0 | 2.4 | 3.2 | +52% |
| Image bundle | `.github/workflows/image.yml` | release | push | 231 | 3 | 3.0 | 4.6 | -7% |
| Lint | `.github/workflows/lint.yml` | ci | push | 231 | 4 | 2.1 | 4.0 | +10% |
| Tests | `.github/workflows/tests.yml` | ci | push | 231 | 4 | 1.2 | 4.8 | -3% |
| Image bundle | `.github/workflows/image.yml` | release | other | 102 | 0 | 0.1 | 0.1 | +33% |
| Release | `.github/workflows/release.yml` | release | other | 60 | 2 | 3.3 | 4.7 | -22% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | other | 45 | 0 | 0.3 | 0.3 | +12% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | push | 38 | 0 | 0.2 | 0.3 | +29% |
| Promote | `.github/workflows/promote.yml` | other | other | 37 | 3 | 4.4 | 7.3 | -7% |
| CodeQL | `.github/workflows/codeql.yml` | ci | pull_request | 32 | 0 | 1.5 | 1.6 | too few runs |
| E2E | `.github/workflows/e2e.yml` | other | other | 14 | 0 | 1.4 | 1.6 | too few runs |
| Accept screenshots | `.github/workflows/accept-screenshots.yml` | ci | pull_request | 10 | 0 | 0.5 | 0.9 | +17% |
| CodeQL | `.github/workflows/codeql.yml` | ci | other | 3 | 0 | 1.8 | 1.9 | too few runs |
| Audit | `.github/workflows/audit.yml` | other | other | 2 | 0 | 0.3 | 0.4 | too few runs |
| Stale words | `.github/workflows/stale-words.yml` | other | other | 2 | 1 | 0.5 | 0.5 | too few runs |
| Flutter proof | `.github/workflows/flutter-proof.yml` | other | other | 0 | 0 | 1.5 | 1.6 | too few runs |
| Kiosk shell | `.github/workflows/kiosk-shell.yml` | other | other | 0 | 0 | 5.6 | 5.6 | too few runs |

## Daily trend (oldest first, 2026-12-01 to 2026-12-21)

Successful-run median in minutes, then failures; `.` is a day without runs.

- E2E reports and screenshots (other)
  - median: 0.5 . 0.4 0.5 0.5 0.4 0.5 0.5 0.6 0.4 0.3 0.3 0.4 . 0.3 0.5 . 0.4 0.4 0.4 0.4
  - failed: 1 . 0 1 0 0 0 0 0 2 0 0 0 . 0 0 . 0 0 0 0
- Image bundle (pull_request)
  - median: 0.2 . 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2 1.4 . 0.3 3.5 . 4.2 0.3 0.2 0.2
  - failed: 0 . 0 0 0 0 1 2 0 0 0 0 0 . 0 0 . 0 0 0 0
- Lint (pull_request)
  - median: 0.8 . 0.9 0.8 0.7 1.3 0.8 0.8 1.5 0.9 0.8 0.8 0.9 . 0.8 0.9 . 2.3 1.1 0.8 1.7
  - failed: 10 . 0 4 6 0 2 0 0 3 4 4 3 . 1 0 . 1 1 0 0
- Tests (pull_request)
  - median: 1.1 . 1.2 1.2 1.1 1.1 1.0 1.1 1.0 1.1 1.0 0.9 0.9 . 1.1 1.0 . 1.4 1.4 1.1 1.0
  - failed: 4 . 0 1 4 0 3 0 0 7 9 21 0 . 0 0 . 1 1 7 0
- CodeQL (push)
  - median: 1.5 . 1.7 1.6 1.5 1.5 1.5 1.6 1.5 1.6 1.6 1.5 1.5 . 1.7 1.8 . 2.3 2.5 2.4 .
  - failed: 0 . 0 0 0 0 0 0 0 0 0 0 0 . 0 0 . 0 0 0 .
- Image bundle (push)
  - median: 4.5 . 5.1 4.0 3.9 4.0 4.9 4.2 2.9 2.9 2.7 2.7 3.0 . 3.0 4.0 . 4.1 3.2 2.8 .
  - failed: 2 . 0 1 0 0 0 0 0 0 0 0 0 . 0 0 . 0 0 0 .
- Lint (push)
  - median: 1.6 . 1.6 1.6 1.5 1.4 1.6 1.5 1.6 1.7 1.6 1.6 1.8 . 1.9 1.9 . 2.4 2.2 1.9 .
  - failed: 4 . 0 0 0 0 0 0 0 0 0 0 0 . 0 0 . 0 0 0 .
- Tests (push)
  - median: 1.2 . 1.1 1.1 1.1 1.0 1.1 1.1 1.1 1.1 0.9 0.9 1.1 . 1.1 1.1 . 1.4 1.3 1.1 .
  - failed: 0 . 0 0 1 0 0 0 0 0 1 0 0 . 0 0 . 0 2 0 .
- Image bundle (other)
  - median: 0.1 . 0.1 0.1 0.1 0.1 0.1 0.1 . . . . . . . . . . . . .
  - failed: 0 . 0 0 0 0 0 0 . . . . . . . . . . . . .
- Release (other)
  - median: 3.4 . 3.2 3.6 3.7 . . 4.2 4.9 3.8 3.5 3.2 2.8 . 2.9 . . . 3.1 2.7 .
  - failed: 0 . 0 0 0 . . 2 0 0 0 0 0 . 0 . . . 0 0 .
- Bump countdown-api (other)
  - median: 0.4 . 0.2 0.3 0.2 0.2 0.3 0.2 0.3 0.3 0.3 0.3 . . 0.3 . . . 0.4 . .
  - failed: 0 . 0 0 0 0 0 0 0 0 0 0 . . 0 . . . 0 . .
- Bump countdown-api (push)
  - median: 0.2 . 0.2 0.2 0.3 0.3 0.2 0.2 0.3 0.3 0.2 0.2 . . 0.3 . . . 0.3 . .
  - failed: 0 . 0 0 0 0 0 0 0 0 0 0 . . 0 . . . 0 . .
- Promote (other)
  - median: . . . . . . . 9.0 4.0 4.5 5.0 4.1 4.3 . 4.4 4.2 . . 4.3 4.1 .
  - failed: . . . . . . . 0 0 1 1 0 0 . 0 0 . . 0 1 .
- CodeQL (pull_request)
  - median: 1.4 . . . . . . . . . . . . . . . . . . . .
  - failed: 0 . . . . . . . . . . . . . . . . . . . .
- E2E (other)
  - median: 1.4 . . . . . . . . . . . . . . . . . . . .
  - failed: 0 . . . . . . . . . . . . . . . . . . . .
- Accept screenshots (pull_request)
  - median: . . . . . . . . . . . 0.5 . . . . . . . 0.6 .
  - failed: . . . . . . . . . . . 0 . . . . . . . 0 .
- CodeQL (other)
  - median: . . . . 1.3 . . . . . . . 1.9 . . . . . 2.3 . .
  - failed: . . . . 0 . . . . . . . 0 . . . . . 0 . .
- Audit (other)
  - median: . . . . . . 0.2 . . . . . . . 0.4 . . . . . .
  - failed: . . . . . . 0 . . . . . . . 0 . . . . . .
- Stale words (other)
  - median: . . . . . . 0.5 . . . . . . . - . . . . . .
  - failed: . . . . . . 0 . . . . . . . 1 . . . . . .
- Flutter proof (other)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .
- Kiosk shell (other)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### E2E reports and screenshots (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| screenshots | 20 | 0.2 | 0.3 | 6 |

### Image bundle (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 1 | 2.4 | 2.4 | 4 |
| Global PR Status | 6 | 1.2 | 1.3 | 0 |
| build / artefacts | 1 | 0.4 | 0.4 | 14 |
| plan | 20 | 0.1 | 0.2 | 6 |
| build | 19 | 0.0 | 0.0 | 0 |

Slowest steps of build / bundle: Build the bundle 1.8 (p90 1.8); Check the promoted bundle 0.2 (p90 0.2); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1); Install the build tools 0.1 (p90 0.1).

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 6 | 1.4 | 1.8 | 0 |
| Lint | 20 | 0.6 | 0.7 | 6 |
| Type-aware lint | 20 | 0.5 | 1.6 | 6 |
| baseline-only / check | 13 | 0.1 | 0.1 | 7 |

Slowest steps of Lint: Run npm run format:check 0.1 (p90 0.2); Run npm run lint:spelling 0.1 (p90 0.1).

Slowest steps of Type-aware lint: Run npm run lint 0.2 (p90 1.2); Run npm run typecheck 0.2 (p90 0.2).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 7 | 1.2 | 2.4 | 0 |
| tests | 20 | 0.9 | 1.1 | 6 |
| e2e / test | 20 | 0.7 | 0.8 | 6 |
| visual | 20 | 0.7 | 0.8 | 7 |
| wizard | 20 | 0.2 | 0.3 | 6 |
| baseline-only / check | 16 | 0.1 | 0.1 | 6 |

Slowest steps of tests: Run npm run test:coverage 0.7 (p90 0.8).

Slowest steps of e2e / test: Run npm run test:e2e 0.4 (p90 0.5).

### CodeQL (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 20 | 2.2 | 2.5 | 6 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 6 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.9 (p90 2.2); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.5); Initialize CodeQL 0.2 (p90 0.2).

### Image bundle (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 20 | 2.0 | 2.2 | 4 |
| build / artefacts | 20 | 0.3 | 0.3 | 6 |
| plan | 20 | 0.1 | 0.2 | 6 |

Slowest steps of build / bundle: Build the bundle 1.5 (p90 1.6); Check the promoted bundle 0.2 (p90 0.2); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1); Install the build tools 0.1 (p90 0.1).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Type-aware lint | 20 | 1.6 | 2.0 | 6 |
| Lint | 20 | 0.6 | 0.7 | 6 |
| baseline-only / check | 14 | 0.1 | 0.1 | 7 |

Slowest steps of Type-aware lint: Run npm run lint 1.2 (p90 1.5); Run npm run typecheck 0.2 (p90 0.2).

Slowest steps of Lint: Run npm run format:check 0.2 (p90 0.2); Run npm run lint:spelling 0.1 (p90 0.1).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| tests | 20 | 0.9 | 1.1 | 6 |
| visual | 20 | 0.7 | 0.7 | 6 |
| e2e / test | 20 | 0.7 | 0.8 | 6 |
| wizard | 20 | 0.2 | 0.3 | 6 |
| baseline-only / check | 14 | 0.1 | 0.1 | 6 |

Slowest steps of tests: Run npm run test:coverage 0.7 (p90 0.8).

Slowest steps of visual: Run npm run test:visual 0.4 (p90 0.5).

Slowest steps of e2e / test: Run npm run test:e2e 0.5 (p90 0.5).

### Image bundle (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| forget | 20 | 0.1 | 0.1 | 2 |
| build | 20 | 0.0 | 0.0 | 0 |
| plan | 20 | 0.0 | 0.0 | 0 |
| publish | 20 | 0.0 | 0.0 | 0 |

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle / bundle | 20 | 1.9 | 2.1 | 4 |
| bundle / artefacts | 20 | 0.3 | 0.5 | 2 |
| wizard | 20 | 0.3 | 0.4 | 2 |
| publish | 20 | 0.2 | 1.4 | 2 |
| check | 20 | 0.1 | 0.1 | 2 |

Slowest steps of bundle / bundle: Build the bundle 0.9 (p90 1.1); Upload the bundle to the release 0.7 (p90 0.8); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.1 (p90 0.2); Install the build tools 0.1 (p90 0.2); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1).

### Bump countdown-api (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 20 | 0.2 | 0.3 | 2 |

Slowest steps of bump: Move the submodule to countdown-api's main and open or update the PR 0.1 (p90 0.1).

### Bump countdown-api (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 20 | 0.2 | 0.2 | 2 |

Slowest steps of bump: Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 0.1 (p90 0.1).

### Promote (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| promote | 20 | 4.2 | 4.5 | 2 |

Slowest steps of promote: Build the cards 1.2 (p90 1.4); Make the stable bundle 0.7 (p90 0.8); Publish the stable release 0.7 (p90 0.8); Publish the flash-image pre-release 0.7 (p90 0.8); Download the beta bundle 0.4 (p90 0.6).

### CodeQL (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 8 | 2.1 | 2.6 | 0 |
| Analyze (javascript-typescript) | 20 | 1.4 | 1.5 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.1 (p90 1.2); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.4); Initialize CodeQL 0.2 (p90 0.2).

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

### Accept screenshots (pull_request, 10 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| accept-screenshots / accept | 10 | 0.3 | 0.4 | 4 |
| accept-screenshots / settle / all-checks | 8 | 0.1 | 0.1 | 6 |
| accept-screenshots / settle | 2 | 0.0 | 0.0 | 0 |

Slowest steps of accept-screenshots / accept: Copy the checks to the new commit 0.1 (p90 0.1).

### CodeQL (other, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 6 | 1.7 | 1.8 | 2 |
| Analyze (actions) | 6 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.4 (p90 1.4); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### Audit (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| audit | 2 | 0.3 | 0.3 | 2 |

### Stale words (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| stale-words | 1 | 0.4 | 0.4 | 2 |

Slowest steps of stale-words: Run actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce 0.2 (p90 0.2); Run npm run lint:stale-words 0.1 (p90 0.1).

### Flutter proof (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle | 3 | 1.4 | 1.6 | 2 |
| Global PR Status | 2 | 0.8 | 0.9 | 0 |

Slowest steps of bundle: Install Flutter and flutterpi_tool 0.9 (p90 0.9); Run flutterpi_tool build --arch=arm64 --cpu=pi5 --release 0.3 (p90 0.4); Run flutter analyze 0.1 (p90 0.1).

### Kiosk shell (other, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 1 | 5.3 | 5.3 | 4 |
| publish | 1 | 0.1 | 0.1 | 1 |

Slowest steps of build: Run cargo build --release 1.9 (p90 1.9); Post Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 1.4 (p90 1.4); Run cargo test 1.1 (p90 1.1); Install the build tools and WebKitGTK 0.6 (p90 0.6); Initialize containers 0.1 (p90 0.1).
