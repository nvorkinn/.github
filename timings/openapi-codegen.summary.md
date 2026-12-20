# CI timings: nvorkinn/openapi-codegen

Collected 2026-12-20T03:22:49Z; default branch `main`. Durations in minutes, wall clock. Runs and failures count the last 21 days; median and p90 come from the sampled recent runs. "Latest" is the median of the last 3 successful runs against the 14-day baseline before them. Contexts: `pull_request` (also merge queue), `push` to the default branch, `other` (tags, schedules, dispatches, other branches, workflow_run).

## Workflows

| Workflow | Path | Category | Context | Runs | Failed | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|
| CodeQL | `dynamic/github-code-scanning/codeql` | other | other | 36 | 0 | 0.8 | 1.2 | +34% |
| CI | `.github/workflows/ci.yml` | ci | pull_request | 17 | 0 | 0.4 | 0.5 | too few runs |
| CI | `.github/workflows/ci.yml` | ci | push | 17 | 0 | 0.4 | 0.5 | too few runs |
| Release | `.github/workflows/release.yml` | release | other | 3 | 0 | 0.5 | 0.6 | too few runs |
| GitHub Advanced Security | `dynamic/agents/github-advanced-security` | other | other | 2 | 0 | 0.5 | 0.5 | too few runs |

## Daily trend (oldest first, 2026-11-30 to 2026-12-20)

Successful-run median in minutes, then failures; `.` is a day without runs.

- CodeQL (other)
  - median: . . . . 0.9 0.8 0.8 . 0.8 . . 0.8 . 0.9 0.8 0.8 0.9 . 1.2 . .
  - failed: . . . . 0 0 0 . 0 . . 0 . 0 0 0 0 . 0 . .
- CI (pull_request)
  - median: . . . . 0.4 0.4 0.4 . 0.5 . . 0.4 . 0.4 0.3 . 0.2 . 0.4 . .
  - failed: . . . . 0 0 0 . 0 . . 0 . 0 0 . 0 . 0 . .
- CI (push)
  - median: . . . . 0.4 0.5 0.4 . 0.4 . . 0.4 . 0.5 . 0.3 0.3 . 0.3 . .
  - failed: . . . . 0 0 0 . 0 . . 0 . 0 . 0 0 . 0 . .
- Release (other)
  - median: . . . . 0.5 0.4 . . . . . . . . . 0.6 . . . . .
  - failed: . . . . 0 0 . . . . . . . . . 0 . . . . .
- GitHub Advanced Security (other)
  - median: . . . . 0.5 0.5 . . . . . . . . . . . . . . .
  - failed: . . . . 0 0 . . . . . . . . . . . . . . .

## Jobs (sampled runs with job detail)

### CodeQL (other, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 9 | 0.9 | 0.9 | 0 |
| Analyze (python) | 20 | 0.8 | 0.8 | 2 |
| Analyze (actions) | 20 | 0.6 | 0.7 | 2 |

Slowest steps of Analyze (python): Perform CodeQL Analysis 0.5 (p90 0.6); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.1 (p90 0.2).

### CI (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (3.15) | 20 | 0.3 | 0.4 | 2 |
| test (3.14) | 20 | 0.2 | 0.2 | 2 |
| wheel | 20 | 0.1 | 0.2 | 2 |

Slowest steps of test (3.15): Install 0.2 (p90 0.2).

### CI (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (3.15) | 20 | 0.4 | 0.5 | 2 |
| test (3.14) | 20 | 0.2 | 0.2 | 2 |
| wheel | 20 | 0.1 | 0.1 | 2 |

Slowest steps of test (3.15): Install 0.2 (p90 0.2).

### Release (other, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| release | 3 | 0.2 | 0.2 | 2 |
| build | 3 | 0.1 | 0.1 | 2 |
| verify-tag | 3 | 0.1 | 0.1 | 2 |

### GitHub Advanced Security (other, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| github-advanced-security | 2 | 0.3 | 0.4 | 7 |

Slowest steps of github-advanced-security: Prepare Copilot (Linux) 0.1 (p90 0.1); Processing Request (Linux) 0.1 (p90 0.1).
