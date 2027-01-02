# CI timings: nvor-labs/the-max-mix

Collected 2027-01-02T03:23:04Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| E2E reports and screenshots | `.github/workflows/e2e-publish.yml` | ci | other | 452 | 0 | 0.3 | 0.3 | -8% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 253 | 10 | 0.8 | 1.2 | -10% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 253 | 36 | 1.1 | 1.3 | +4% |
| Image bundle | `.github/workflows/image.yml` | release | pull_request | 252 | 1 | 0.2 | 4.0 | +94% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 193 | 0 | 2.5 | 2.8 | +12% |
| Image bundle | `.github/workflows/image.yml` | release | push | 193 | 0 | 3.9 | 6.8 | +23% |
| Lint | `.github/workflows/lint.yml` | ci | push | 193 | 0 | 2.0 | 2.2 | +8% |
| Tests | `.github/workflows/tests.yml` | ci | push | 193 | 5 | 1.2 | 1.5 | +3% |
| Release | `.github/workflows/release.yml` | release | other | 50 | 0 | 3.4 | 4.3 | -16% |
| Promote | `.github/workflows/promote.yml` | other | other | 36 | 1 | 4.6 | 7.8 | -26% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | push | 26 | 0 | 0.3 | 0.5 | +11% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | other | 25 | 0 | 0.3 | 0.6 | -18% |
| Accept screenshots | `.github/workflows/accept-screenshots.yml` | ci | pull_request | 22 | 0 | 0.7 | 1.0 | -10% |
| Audit | `.github/workflows/audit.yml` | other | other | 3 | 1 | 0.3 | 0.4 | too few runs |
| CodeQL | `.github/workflows/codeql.yml` | ci | other | 3 | 0 | 1.8 | 2.2 | too few runs |
| Stale words | `.github/workflows/stale-words.yml` | other | other | 3 | 2 | 0.4 | 0.5 | too few runs |
| Image bundle | `.github/workflows/image.yml` | release | other | 1 | 0 | 0.1 | 0.1 | too few runs |
| CodeQL | `.github/workflows/codeql.yml` | ci | pull_request | 0 | 0 | 1.5 | 1.6 | too few runs |
| E2E | `.github/workflows/e2e.yml` | other | other | 0 | 0 | 1.4 | 1.6 | too few runs |
| Flutter proof | `.github/workflows/flutter-proof.yml` | other | other | 0 | 0 | 1.5 | 1.6 | too few runs |
| Kiosk shell | `.github/workflows/kiosk-shell.yml` | other | other | 0 | 0 | 5.6 | 5.6 | too few runs |

## Daily trend (oldest first, 2026-12-13 to 2027-01-02)

Successful-run median in minutes, then failures; `.` is a day without runs.

- E2E reports and screenshots (other)
  - median: 0.4 . 0.3 0.5 . 0.4 0.4 0.4 0.5 0.4 0.4 0.4 0.3 0.3 0.5 0.4 0.4 0.4 0.4 0.3 0.3
  - failed: 0 . 0 0 . 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
- Lint (pull_request)
  - median: 0.9 . 0.8 0.9 . 2.3 1.1 0.8 1.7 0.8 0.8 0.9 1.7 1.9 1.7 0.8 0.9 0.9 0.8 0.8 0.8
  - failed: 3 . 1 0 . 1 1 0 0 0 0 0 0 0 0 0 4 0 0 0 0
- Tests (pull_request)
  - median: 0.9 . 1.1 1.0 . 1.4 1.4 1.1 1.0 1.1 1.0 1.4 1.0 0.9 1.2 1.3 1.2 1.2 1.1 1.1 1.3
  - failed: 0 . 0 0 . 1 1 7 2 1 4 3 0 0 0 7 0 0 0 9 1
- Image bundle (pull_request)
  - median: 1.4 . 0.3 3.5 . 4.2 0.3 0.2 0.2 0.5 0.3 0.2 0.2 0.3 0.3 0.3 0.6 0.3 0.3 0.2 0.5
  - failed: 0 . 0 0 . 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0
- CodeQL (push)
  - median: 1.5 . 1.7 1.8 . 2.3 2.5 2.4 2.4 2.6 2.4 2.4 2.3 2.8 2.3 2.4 2.4 2.5 2.4 2.5 2.7
  - failed: 0 . 0 0 . 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
- Image bundle (push)
  - median: 3.0 . 3.0 4.0 . 4.1 3.2 2.8 3.8 3.6 2.9 3.5 3.3 3.4 3.0 3.5 3.3 4.0 3.9 3.9 4.2
  - failed: 0 . 0 0 . 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
- Lint (push)
  - median: 1.8 . 1.9 1.9 . 2.4 2.2 1.9 1.9 1.8 1.6 1.9 1.8 2.0 2.1 1.9 1.9 2.1 2.0 2.0 2.1
  - failed: 0 . 0 0 . 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
- Tests (push)
  - median: 1.1 . 1.1 1.1 . 1.4 1.3 1.1 1.5 1.0 1.4 1.1 1.3 1.4 1.1 1.1 1.1 1.2 1.3 1.1 1.1
  - failed: 0 . 0 0 . 0 2 0 1 0 1 0 0 0 0 1 0 0 0 0 0
- Release (other)
  - median: 2.8 . 2.9 . . . 3.1 2.7 . 3.9 3.5 2.8 . . 3.4 3.7 4.1 3.3 . 3.5 2.9
  - failed: 0 . 0 . . . 0 0 . 0 0 0 . . 0 0 0 0 . 0 0
- Promote (other)
  - median: 4.3 . 4.4 4.2 . . 4.3 4.1 . 5.4 5.0 4.8 . . 4.7 6.2 16.3 5.3 . 3.7 .
  - failed: 0 . 0 0 . . 0 1 . 0 0 0 . . 0 0 0 0 . 0 .
- Bump countdown-api (push)
  - median: . . 0.3 . . . 0.3 . 0.3 0.3 . 0.5 0.3 . 0.2 0.3 0.3 0.3 0.2 0.3 .
  - failed: . . 0 . . . 0 . 0 0 . 0 0 . 0 0 0 0 0 0 .
- Bump countdown-api (other)
  - median: . . 0.3 . . . 0.4 . 0.3 0.3 . 0.4 0.6 . 0.3 0.5 0.4 0.3 0.4 0.3 .
  - failed: . . 0 . . . 0 . 0 0 . 0 0 . 0 0 0 0 0 0 .
- Accept screenshots (pull_request)
  - median: . . . . . . . 0.6 0.8 . 0.8 0.6 . . . 0.8 . . . 0.6 0.8
  - failed: . . . . . . . 0 0 . 0 0 . . . 0 . . . 0 0
- Audit (other)
  - median: . . 0.4 . . . . . - . . . . . . 0.3 . . . . .
  - failed: . . 0 . . . . . 1 . . . . . . 0 . . . . .
- CodeQL (other)
  - median: 1.9 . . . . . 2.3 . . . . . . 2.2 . . . . . . .
  - failed: 0 . . . . . 0 . . . . . . 0 . . . . . . .
- Stale words (other)
  - median: . . - . . . . . - . . . . . . 0.4 . . . . .
  - failed: . . 1 . . . . . 1 . . . . . . 0 . . . . .
- Image bundle (other)
  - median: . . . . . . . . . . . . . . . . . 4.8 . . .
  - failed: . . . . . . . . . . . . . . . . . 0 . . .
- CodeQL (pull_request)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .
- E2E (other)
  - median: . . . . . . . . . . . . . . . . . . . . .
  - failed: . . . . . . . . . . . . . . . . . . . . .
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
| screenshots | 20 | 0.2 | 0.3 | 2 |

### Lint (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 13 | 1.4 | 4.6 | 0 |
| Type-aware lint | 20 | 0.6 | 1.0 | 2 |
| Lint | 20 | 0.6 | 0.7 | 2 |

Slowest steps of Type-aware lint: Run npm run lint 0.2 (p90 0.5); Run npm run typecheck 0.2 (p90 0.3).

Slowest steps of Lint: Run npm run format:check 0.2 (p90 0.2); Run npm run lint:spelling 0.1 (p90 0.1).

### Tests (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 1.2 | 4.1 | 0 |
| tests | 20 | 1.1 | 1.2 | 2 |
| e2e / test | 20 | 0.7 | 0.9 | 2 |
| visual | 20 | 0.7 | 0.8 | 2 |
| wizard | 20 | 0.2 | 0.3 | 2 |

Slowest steps of tests: Run npm run test:coverage 0.8 (p90 1.0).

Slowest steps of e2e / test: Run npm run test:e2e 0.5 (p90 0.7).

### Image bundle (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 5 | 3.5 | 3.6 | 4 |
| Global PR Status | 4 | 1.2 | 1.5 | 0 |
| build / artefacts | 5 | 0.3 | 0.3 | 2 |
| plan | 20 | 0.1 | 0.2 | 2 |
| build | 15 | 0.0 | 0.0 | 0 |

Slowest steps of build / bundle: Build the bundle 1.8 (p90 1.9); Build and check the cards 1.0 (p90 1.0); Check the promoted bundle 0.2 (p90 0.3); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1); Install the build tools 0.1 (p90 0.2).

### CodeQL (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 20 | 2.5 | 2.8 | 2 |
| Analyze (actions) | 20 | 0.7 | 0.8 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 2.3 (p90 2.5); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.4 (p90 0.5); Initialize CodeQL 0.1 (p90 0.2).

### Image bundle (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 20 | 3.2 | 3.3 | 4 |
| build / artefacts | 20 | 0.3 | 0.4 | 2 |
| plan | 20 | 0.1 | 0.2 | 2 |

Slowest steps of build / bundle: Build the bundle 1.6 (p90 1.7); Build and check the cards 0.9 (p90 1.0); Check the promoted bundle 0.2 (p90 0.3); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.2); Install the build tools 0.1 (p90 0.2).

Slowest steps of plan: Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 0.1 (p90 0.1).

### Lint (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Type-aware lint | 20 | 1.8 | 2.2 | 2 |
| Lint | 20 | 0.6 | 0.7 | 2 |

Slowest steps of Type-aware lint: Run npm run lint 1.4 (p90 1.7); Run npm run typecheck 0.2 (p90 0.3).

Slowest steps of Lint: Run npm run format:check 0.2 (p90 0.2); Run npm run lint:spelling 0.1 (p90 0.1).

### Tests (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| tests | 20 | 1.0 | 1.2 | 2 |
| e2e / test | 20 | 0.7 | 1.0 | 2 |
| visual | 20 | 0.7 | 0.8 | 2 |
| wizard | 20 | 0.2 | 0.2 | 2 |

Slowest steps of tests: Run npm run test:coverage 0.8 (p90 1.0).

Slowest steps of e2e / test: Run npm run test:e2e 0.4 (p90 0.7).

Slowest steps of visual: Run npm run test:visual 0.5 (p90 0.6).

### Release (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle / bundle | 20 | 2.4 | 3.2 | 4 |
| wizard | 20 | 0.3 | 0.4 | 6 |
| bundle / artefacts | 20 | 0.3 | 0.3 | 6 |
| publish | 20 | 0.2 | 0.3 | 6 |
| check | 20 | 0.1 | 0.1 | 6 |

Slowest steps of bundle / bundle: Upload the bundle to the release 1.0 (p90 1.4); Build the bundle 0.9 (p90 1.1); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.2); Install the build tools 0.1 (p90 0.1).

### Promote (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| promote | 20 | 4.9 | 8.2 | 6 |

Slowest steps of promote: Build the cards 1.2 (p90 1.4); Publish the flash-image pre-release 1.0 (p90 3.4); Publish the stable release 0.9 (p90 1.5); Make the stable bundle 0.8 (p90 0.9); Download the beta bundle 0.3 (p90 0.7).

### Bump countdown-api (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 20 | 0.1 | 0.2 | 6 |

### Bump countdown-api (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 20 | 0.2 | 0.3 | 7 |

Slowest steps of bump: Move the submodule to countdown-api's main and open or update the PR 0.1 (p90 0.1); Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 0.1 (p90 0.1).

### Accept screenshots (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| accept-screenshots / accept | 20 | 0.3 | 0.4 | 6 |
| accept-screenshots / settle / all-checks | 20 | 0.1 | 0.2 | 6 |

Slowest steps of accept-screenshots / accept: Copy the checks to the new commit 0.1 (p90 0.1).

### Audit (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| audit | 3 | 0.2 | 0.3 | 2 |

### CodeQL (other, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 7 | 1.8 | 2.1 | 2 |
| Analyze (actions) | 7 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.4 (p90 1.8); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### Stale words (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| stale-words | 2 | 0.3 | 0.4 | 4 |

Slowest steps of stale-words: Run actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce 0.1 (p90 0.2); Run npm run lint:stale-words 0.1 (p90 0.1).

### Image bundle (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 1 | 4.4 | 4.4 | 4 |
| machine | 1 | 0.9 | 0.9 | 4 |
| build / artefacts | 1 | 0.2 | 0.2 | 6 |
| forget | 19 | 0.1 | 0.1 | 2 |
| build | 19 | 0.0 | 0.0 | 0 |
| plan | 19 | 0.0 | 0.0 | 0 |
| publish | 19 | 0.0 | 0.0 | 0 |

Slowest steps of build / bundle: Build the bundle 1.5 (p90 1.5); Build the base layer 1.3 (p90 1.3); Build and check the cards 0.9 (p90 0.9); Check the promoted bundle 0.3 (p90 0.3); Install the build tools 0.1 (p90 0.1).

Slowest steps of machine: Run sudo mkdir -p /opt/mac-runner 0.3 (p90 0.3); The hook 0.3 (p90 0.3); The check fails without the firewall 0.2 (p90 0.2).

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
