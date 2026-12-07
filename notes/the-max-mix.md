# the-max-mix

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

A Spotify touchscreen kiosk for Raspberry Pi. `web/` is the React app (Vite), `server/` the kiosk's Node service,
`shared/` code both use, `e2e/` Playwright tests against the built app with Spotify faked, `image/` the Pi's A/B
update image (RAUC bundle built by `image/build.sh`, not pi-gen). `vendor/countdown-api` is a submodule (contract types,
generated client, fixtures; build and tests fail without it), bumped by `bump-countdown-api.yml`, a near copy of the
same workflow in countdown and countdown-server.

Build tooling: npm workspaces = `web` only. `server/` has its own package.json + lockfile so `bundle.yml` can
`npm ci --omit=dev` a self-contained server for the Pi; the root re-lists the server's packages so tests and tsc run
from the root, and `scripts/check-version-ranges.ts` (lint:package-json) fails if the two disagree. Node: `.nvmrc` (24)
feeds every setup-node; the Pi gets NodeSource node_24.x. ShellCheck, editorconfig-checker and actionlint are curl'd
binaries pinned with SHA-256 in `lint.yml` env (Renovate can't bump them), cached on a key naming the versions and
downloaded with `--retry-all-errors` on a miss (6a7f49d1, 2026-12-04). Renovate extends the shared preset
`github>nvorkinn/.github#vX` since #851.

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
- Releases: `v*` tags are pushed by hand (version = tag name; package.json stays 0.0.0). `release.yml` deploys the web
  app to nikolai-server over Tailscale (rsync + symlink swap, ~34 s after the tag) and in parallel builds the signed
  bundle (`bundle.yml`, ref baked into the bundle, so a dev bundle can't be promoted unchanged), then publishes the
  GitHub release (~3.4 min). Every Pi, on every channel, checks once a night (`kiosk-update-nightly.timer`, 04:30
  + up to 10 min), installs in the background and offers a 20 s restart countdown in the app; Check for updates does
  the same at once. Install test is version equality, not ordering. Pis serve their own copy of the app.
  Rollback: dispatch `release.yml` with an older tag (reuses that release's bundle, marks it latest); never exercised.
  `image.yml` publishes the `dev` bundle on every push to main. `flash-image.yml` is manual.
- Release's "+385%"/"+429% regression" flag is the signed bundle joining the release on 2026-11-24, not a slowdown.
- Signing key and Tailscale both use GitHub OIDC (OpenBao since 2026-12-01; key fetch 20 s -> 1-2 s). The summary's
  "Fetch the signing key from Vaultwarden" row is the old step name.
- Weekly, not PR checks: `audit.yml`, `stale-words.yml`. `ansible.yml` is gone (last run 2026-11-24); its runs still sit
  in the timings window.
- Repo is public: hosted-runner minutes are free, so cost here means concurrency, not money.
- Runtime (Pi): `kiosk.service` (Cage + Chromium via `kiosk-session`, which relaunches Chromium every 1 s) and the
  user unit `kiosk-server.service` (Node; spawns Soloist), both `Restart=always`, 2 s; no `StartLimit*`, `MemoryMax` or
  process-level crash handlers, so an uncaught error restarts kiosk-server (and Soloist with it). App heartbeat
  watchdog restarts a silent Chromium (3 min, backoff to 1 h). `kiosk-health` checks only the boot after an update. HW
  watchdog 15 s. Journal persistent, 64 MB, on /data; app errors reach it via `POST /log`. Nothing reports off the Pi;
  `sudo kiosk-status` over SSH/Tailscale is the diagnostic. Node's stdout and stderr both land at journal priority
  info, so `-p warning` filters show none of them.

## Decisions

- e2e runs without traces; tracing every test took a third or more of the run (`e2e.yml`). Dispatch `e2e.yml` for a
  traced report.
- Tests runs `test:coverage` instead of `npm test`, so unit tests don't run twice.
- ESLint cache key has no fallback across lockfile or tsconfig changes (`lint.yml` comment: type-aware rules depend on
  what the key hashes). PRs that change the lockfile lint from scratch (~55-85 s).
- Pis update nightly only, on every channel, with an on-screen restart countdown (#844, 2026-12-05, Nikolai's
  choice): time from release to a Pi is up to a day by design.
- `image.yml` moves a channel's tag before uploading and retries a failed move once after 30 s, keeping the error
  (1dab7706, #846), rather than moving it last and non-fatally.
- Playwright runs without retries (`e2e/playwright.config.ts`): a flaky test fails the job instead of hiding. Don't
  propose retries; fix the test.

- Lint binaries are not npm devDependencies (`lint.yml` comment): the npm wrappers download the same releases unchecked
  on every job, and actionlint's npm build is an unofficial lagging WebAssembly port.
- `.github/actionlint.yaml` declares `ubuntu-26.04-arm` until actionlint knows it (1.7.12 is still latest on 2026-12-05).

## Rejected ideas

- CodeQL `paths-ignore` for test files (2026-11-30): moot since CodeQL left PRs.
- Promote the `dev` bundle to a release instead of rebuilding (2026-12-04): the tag is baked into the bundle
  (`image/build.sh` release.env, manifest version), and saving ~2.5 min of CI is nothing next to a nightly install.
- Tag automatically on merge (2026-12-04): the hand-made tag is the gate to production (SECURITY.md, README); measured
  merge-to-tag lag is now under a minute for 5 of the last 6 tags.
- Check stable Pis more often (2026-12-05): superseded by the nightly-only decision (#844).
- Shard the unit tests (2026-12-03, kept 2026-12-07): ~15-20 s off a ~70 s path at the cost of a second job's setup and
  merged coverage reports.

## Recent findings

- tests-and-checks, 2026-12-07: PR push to last required workflow p50 70 s (n=28, 12-04 to 12-06), bimodal: 19 SHAs
  46-75 s (Tests `tests` job last), 9 at 117-224 s (PR image bundle when `image/`, `image.yml` or `bundle.yml`
  change, incl. Renovate action bumps; or Lint's ESLint cache miss on Renovate lockfile PRs). Lint tool downloads now
  cached and retried: 0 downloads in 39 sampled runs. Main Tests 1/95 failures since 11-28: one burst of vitest
  timeouts in 4 server fs test files (run 47527754435, 12-05), seen nowhere else since 11-16. No change needed; issue
  closed.
- releases-and-deployment, 2026-12-05: release path unchanged and healthy (tag -> published p50 ~3.5 min, 0 failures
  since 11-15); Pis now update nightly by design, so CI time doesn't set time to production. Tag-move fix landed
  (8/8 main runs green since; too few to prove it). `server/README.md` update-stream paragraph still describes the old
  reboot-at-once and a `restarting` state. See the releases-and-deployment issue (#838).
- structure-and-build-tooling, 2026-12-05: layout settled since the 11-27 restructure; Renovate and Node pins match the
  estate. README local setup omits the submodule init (fresh-clone build fails, reproduced); 42 of 347 cspell words
  unused, so the weekly Stale words run (failed 11-30) fails again until pruned; Audit passes `moderate` on today's
  lockfiles (2 low). See the structure-and-build-tooling issue.
- runtime-and-observability, 2026-12-05: recovery design is sound (restarts, heartbeat watchdog, A/B health check,
  capped journal); past incidents #822 (HA socket half-open 17 h) and 2ba186a (clock jump) fixed. #822's 30 s ping
  calls ws `ping()` while still CONNECTING, which throws and kills kiosk-server (reproduced with ws 8.23.1); kiosk-status
  and README miss the nightly update unit and rollback lines. See the runtime-and-observability issue.
