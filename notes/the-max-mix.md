# the-max-mix

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

A Spotify touchscreen kiosk for Raspberry Pi. `web/` is the React app (Vite), `server/` the kiosk's Node service,
`shared/` code both use, `e2e/` Playwright tests against the built app with Spotify faked, `image/` the Pi's A/B
update image (RAUC bundle built by `image/build.sh`, not pi-gen). `vendor/countdown-api` is a submodule, bumped by
`bump-countdown-api.yml`.

CI (`.github/workflows/`):

- PR checks: `tests.yml` (`tests`: unit tests with coverage; `visual`: component screenshots in Chrome; `e2e.yml` in 2
  Playwright shards balanced by `e2e/shard-timings.json` via `scripts/e2e-shard.ts`), `lint.yml` (`Lint`: every cheap
  check as its own step; `Type-aware lint`: ESLint and tsc), and `image.yml` (unsigned check bundle on PRs only when
  `image/` changes). All gated by the Global PR Status pattern (see playbook). A new PR commit cancels the previous
  Tests, Lint and Image runs. `e2e/README.md` holds the test map that decides unit vs visual vs e2e.
- CodeQL runs weekly and on pushes to main, not on PRs (since 2026-12-01, #800).
- `baseline-only.yml`: lets Tests and Lint skip everything but e2e when a push changes only screenshot baselines.
- `e2e-publish.yml`: merges shard reports and posts screenshot diffs to `gh-pages` after Tests, off the required path.
- node_modules is cached keyed on `.nvmrc` and `package-lock.json`, shared by Tests, Lint and Stale words; Release
  only restores it. `.eslintcache` is saved by main pushes and restored by PRs, keyed on lockfile and tsconfig.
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
- ESLint cache key has no fallback across lockfile or tsconfig changes (`lint.yml` comment: type-aware rules depend on
  what the key hashes). PRs that change the lockfile lint from scratch (~55-85 s).
- Playwright runs without retries (`e2e/playwright.config.ts`): a flaky test fails the job instead of hiding. Don't
  propose retries; fix the test.

## Rejected ideas

- CodeQL `paths-ignore` for test files (2026-11-30): moot since CodeQL left PRs.

## Recent findings

- tests-and-checks, 2026-12-03: after the 2026-12-01 restructure, PR push to last required workflow p50 75 s (n=19, one
  day); Tests `tests` job (unit + coverage) finishes last on most commits, Lint on lockfile-changing PRs. The cooldown
  e2e flake is gone (moved to a unit test); main Tests 0/57 failures since 11-28. Main Lint reds are mostly curl
  downloads of lint tools (HTTP 618/503). See the tests-and-checks issue.
