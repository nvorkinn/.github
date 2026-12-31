# CI timings: nvorkinn/openapi-codegen

Collected 2026-12-31T03:24:26Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 24 | 0 | 0.8 | 1.1 | -11% |
| CI | `.github/workflows/ci.yml` | ci | pull_request | 11 | 0 | 0.4 | 0.6 | too few runs |
| CI | `.github/workflows/ci.yml` | ci | push | 10 | 0 | 0.4 | 0.5 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 3 | 0 | 0.6 | 1.0 | too few runs |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 3 | 0 | 0.6 | 0.8 | too few runs |

## Daily trend (oldest first, 2026-12-11 to 2026-12-31)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CodeQL (other)
  - median: 0.8 . 0.9 0.8 0.8 0.9 . 1.2 . 1.2 0.9 . 1.2 . . . 0.9 0.9 . . .
  - failed: 0 . 0 0 0 0 . 0 . 0 0 . 0 . . . 0 0 . . .
- CI (pull_request)
  - median: 0.4 . 0.4 0.3 . 0.2 . 0.4 . . 0.6 . 0.5 . . . . 0.5 . . .
  - failed: 0 . 0 0 . 0 . 0 . . 0 . 0 . . . . 0 . . .
- CI (push)
  - median: 0.4 . 0.5 . 0.3 0.3 . 0.3 . . 0.4 . 0.4 . . . . 0.3 . . .
  - failed: 0 . 0 . 0 0 . 0 . . 0 . 0 . . . . 0 . . .
- Release (other)
  - median: . . . . 0.6 . . . . . . 1.0 . . . . . 1.0 . . .
  - failed: . . . . 0 . . . . . . 0 . . . . . 0 . . .
- GitHub Advanced Security (other)
  - median: . . . . . . . . . . . . . . . . . 0.7 . . .
  - failed: . . . . . . . . . . . . . . . . . 0 . . .

## Jobs (sampled runs with job detail)

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 9 | 0.9 | 1.2 | 0 |
| Analyze (python) | 20 | 0.8 | 0.9 | 6 |
| Analyze (actions) | 20 | 0.6 | 0.7 | 5 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.5 (p90 0.7); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (3.15) | 20 | 0.3 | 0.4 | 2 |
| test (3.14) | 20 | 0.2 | 0.2 | 2 |
| wheel | 20 | 0.1 | 0.2 | 2 |

Slowest steps of test (3.15): Install 0.1 (p90 0.2).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (3.15) | 20 | 0.3 | 0.5 | 2 |
| test (3.14) | 20 | 0.2 | 0.2 | 2 |
| wheel | 20 | 0.1 | 0.2 | 2 |

Slowest steps of test (3.15): Install 0.2 (p90 0.2).

### Release (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| release | 5 | 0.1 | 0.2 | 3 |
| build | 5 | 0.1 | 0.2 | 2 |
| verify-tag | 5 | 0.1 | 0.1 | 2 |

### GitHub Advanced Security (other, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 5 | 0.5 | 0.6 | 8 |

Slowest steps of github-advanced-security: Processing Request (Linux) 0.2 (p90 0.3); Prepare Copilot (Linux) 0.1 (p90 0.1).
