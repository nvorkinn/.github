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
- Weekly, not PR checks: `audit.yml`, `stale-words.yml`.

## Decisions

- e2e runs without traces; tracing every test took a third or more of the run (`e2e.yml`). Dispatch `e2e.yml` for a
  traced report.
- Tests runs `test:coverage` instead of `npm test`, so unit tests don't run twice.

## Rejected ideas

None recorded yet.

## Recent findings

None yet.
