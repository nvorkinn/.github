# github-dashboard

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Public repo. Preact page (`web/`) plus a Node relay (`relay/`), one Docker image. PR checks: Tests (`check` Biome+tsc,
`test` npm test+build, `image` docker build + health probe), Lint (actionlint, zizmor, hadolint, pinned binaries
downloaded each run), Preview (per-PR deploy, removed on close). Global PR Status (all-checks v1.13.0, `approve: true`)
is the only required check (ruleset on main). Release on `v*` tags or dispatch: tag -> image (build, health probe,
push :<tag>/:latest/:main from the builder's cache) -> GitHub Release + `gh workflow run` of nvor-labs/home-stack
deploy.yml (fine-grained PAT HOME_STACK_DEPLOY_TOKEN, Actions rw on that repo only). Releases are made by hand in the
GitHub UI (minor bump each); the dispatch button has never run. home-stack's runs answer 404 to the reviewer token.
`.github/actionlint.yaml` declares `ubuntu-26.04` (Release's runner) until actionlint knows the label. Renovate shared
preset v1.13.0 since 12-04 (Dependabot before); no customManagers, so the lint tools' pinned versions don't move.

## Decisions

- Release and deploy only on a tag (2ea2c7f4, 12-05): a push used to send every merge to the server. Renovate merges
  therefore wait for the next hand release (7.6 h-3 d measured); intended.

## Rejected ideas

- Promote the Tests image instead of rebuilding in Release: the rebuild is ~14 s of a ~1.1 min hand-started run (12-19).

## Recent findings

One entry per theme, replaced on each review of it.

- **tests-and-checks** (2026-12-19): push to green Global PR Status ~44 s (PR e699a9e2), critical path `test` (npm test
  10-18 s); 5 failures in 21 d all genuine (format, tsc, new runner label, zizmor pin comment), no flakes or retries.
  No change needed; issue filed closed. hadolint 2.15.1 (latest 2.17.0) and zizmor 1.31.1 (1.33.1) not tracked by
  Renovate: for the dependencies theme.
- **releases-and-deployment** (2026-12-19): release click -> Release done 1.1 min median (14 tag runs, 0 failed, no
  re-runs) -> home-stack deploy ~20 s (its notes). One 3.2 min run (v1.47.0) was GHCR `pushing layers` 120 s, external.
  Feature merges released within 0.4 min-6 h; Renovate merges wait (unreleased on 12-19: #161 @hono/node-server patch,
  #162 diff2html patch). Release build's runtime `npm ci` 0 vulns. No change needed; issue filed closed.
