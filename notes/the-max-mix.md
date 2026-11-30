# the-max-mix

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

A Spotify touchscreen kiosk for Raspberry Pi. `web/` is the React app (Vite), `server/` the kiosk's Node service,
`shared/` code both use, `e2e/` Playwright tests against the built app with Spotify faked, `image/` the Pi's A/B
update image (RAUC bundle built by `image/build.sh`, not pi-gen). `vendor/countdown-api` is a submodule, bumped by
`bump-countdown-api.yml`.

CI (`.github/workflows/`):

- PR checks: `tests.yml` (unit tests with coverage, plus `e2e.yml` in 4 Playwright shards balanced by
  `e2e/shard-timings.json` via `scripts/e2e-shard.ts`), `lint.yml` (a `plan` job picks the checks the changed files
  need on PRs; pushes to main run all), `codeql.yml`, and `image.yml` (unsigned check bundle on PRs only when `image/`
  changes). All gated by the Global PR Status pattern (see playbook).
- `baseline-only.yml`: lets Tests and Lint skip everything but e2e when a push changes only screenshot baselines.
- `e2e-publish.yml`: merges shard reports and posts screenshot diffs to `gh-pages` after Tests, off the required path.
- node_modules is cached keyed on `.nvmrc` and `package-lock.json`, shared by Tests, Lint and Stale words; Release
  only restores it.
- Bundles (`bundle.yml`) build on `ubuntu-24.04-arm` with a cached Raspberry Pi OS base layer, rebuilt when its inputs
  change or weekly.
- Releases: `release.yml` on `v*` tags deploys the web app over Tailscale and publishes the signed bundle; `image.yml`
  publishes the `dev` bundle on every push to main. `flash-image.yml` is manual.
- Weekly, not PR checks: `audit.yml`, `stale-words.yml`. `ansible.yml` is gone (last run 2026-11-24); its runs still sit
  in the timings window.
- Repo is public: hosted-runner minutes are free, so cost here means concurrency, not money.

## Decisions

- e2e runs without traces; tracing every test took a third or more of the run (`e2e.yml`). Dispatch `e2e.yml` for a
  traced report.
- Tests runs `test:coverage` instead of `npm test`, so unit tests don't run twice.
- Playwright runs without retries (`e2e/playwright.config.ts`): a flaky test fails the job instead of hiding. Don't
  propose retries; fix the test.

## Rejected ideas

None recorded yet.

## Recent findings

- tests-and-checks, 2026-11-30: PR push to last required workflow green p50 ~87 s (8 shas since the Lint planner
  landed 2026-11-29). CodeQL js-ts (~83 s) is now the critical path, Tests ~61 s, Lint ~45 s. Main Tests failures
  27/433, mostly single e2e flakes; sign-in and soloist flakes fixed 11-27, `status.spec.ts` "shared … cooldown"
  still flaking (main 11-24, 11-28). Image bundle PR builds (p50 216 s) not drilled yet. See the tests-and-checks issue.
