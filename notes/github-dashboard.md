# github-dashboard

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Public repo. Preact page (`web/`) plus a Node relay (`relay/`), one Docker image. PR checks: Tests (`check` Biome+tsc,
`test` npm test+build, `image` docker build + health probe), Lint (actionlint, zizmor, hadolint, pinned binaries
downloaded each run), Preview (per-PR deploy, removed on close). Global PR Status (all-checks v1.13.0, `approve: true`)
is the only required check (ruleset on main). Release on `v*` tags or dispatch; it dispatches home-stack's deploy.
`.github/actionlint.yaml` declares `ubuntu-26.04` (Release's runner) until actionlint knows the label. Renovate shared
preset v1.13.0 since 12-04 (Dependabot before); no customManagers, so the lint tools' pinned versions don't move.

## Decisions

## Rejected ideas

## Recent findings

One entry per theme, replaced on each review of it.

- **tests-and-checks** (2026-12-19): push to green Global PR Status ~44 s (PR e699a9e2), critical path `test` (npm test
  10-18 s); 5 failures in 21 d all genuine (format, tsc, new runner label, zizmor pin comment), no flakes or retries.
  No change needed; issue filed closed. hadolint 2.15.1 (latest 2.17.0) and zizmor 1.31.1 (1.33.1) not tracked by
  Renovate: for the dependencies theme.
