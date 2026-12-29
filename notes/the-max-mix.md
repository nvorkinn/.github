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

- PR checks: `tests.yml` (`tests`: unit tests with coverage, vitest 6 workers; `visual`: component screenshots in
  Chrome; `wizard`: builds the phone wizard's static app; `e2e.yml` as one Playwright job, 4 workers, since #917
  2026-12-10: shards, blob merging and `e2e/shard-timings.json` are gone), `lint.yml` (`Lint`: every cheap
  check as its own step; `Type-aware lint`: ESLint and tsc), and `image.yml` (unsigned check bundle on PRs only when
  `image/` changes). All gated by the Global PR Status pattern (see playbook). A new PR commit cancels the previous
  Tests, Lint and Image runs. `e2e/README.md` holds the test map that decides unit vs visual vs e2e.
- CodeQL runs weekly and on pushes to main, not on PRs (since 2026-12-01, #800).
- `baseline-only.yml`: a gate job (`needs:`) before `tests`, `wizard` and both Lint jobs that skips them when a push
  changes only screenshot baselines. Superseded in practice by `accept-screenshots.yml` (label, shared workflow,
  commits baselines and copies checks without CI, 0eb016da 2026-12-12); `e2e/screenshots/` holds no files now.
- `e2e-publish.yml`: publishes the e2e report and posts screenshot diffs to `gh-pages` after Tests, off the required path.
- node_modules is cached keyed on `.nvmrc` and `package-lock.json`, shared by Tests, Lint and Stale words; Release
  only restores it. `.eslintcache` is saved by main pushes and restored by PRs, keyed on .nvmrc, lockfile and
  tsconfig and the exact Node version (`steps.node.outputs.node-version`, since #921), as ESLint drops entries on a
  Node mismatch. A push to main always lints from scratch, on purpose (`lint.yml` comment).
- Bundles (`bundle.yml`) build on `ubuntu-24.04-arm` with a cached Raspberry Pi OS base layer, rebuilt when its inputs
  change or weekly.
- Releases (since 2026-12-08, #882/#875/#894): a hand-pushed `vX.Y.Z-beta` tag runs `release.yml` (check tag on main,
  `bundle.yml` with the dev config, pre-release, then moves the rolling `beta` pre-release's bundle.txt). Promote
  (`promote.yml`, one job since 2b498caa, dispatch with the beta tag) re-signs the same bundle with production
  `config.json` (no rebuild), creates tag `vX.Y.Z` with GITHUB_TOKEN via `git/refs`, publishes it as a draft then
  latest (2f786a3f), then builds the flash-image cards and publishes them to the rolling `flash-image` pre-release.
  A stable `v*` push is refused. Repo moved nvorkinn -> nvor-labs on 2026-12-13. No web deploy any more (79030a9f): each
  Pi serves the app from its bundle. Channel comes from the countdown.run registry (stable reads
  releases/latest/download/bundle.txt, beta releases/download/beta/bundle.txt); `dev`/`branch-*` only via kiosk.env
  on test Pis, fed by `image.yml`. Every Pi installs nightly (04:30 + up to 10 min) with a 20 s restart countdown;
  install test is version equality. Release and Promote share concurrency group `release`.
  Rollback: dispatch `release.yml` with an older tag (beta tag re-points `beta`, stable tag marks it latest); beta
  path used once (12-08, 21 s), stable never; both only move pointers. A beta no longer re-marks latest when latest is
  stable (1c9bbdbb). A Promote that failed before the release was out leaves tag + draft and a re-run finishes them;
  after it, the tag is refused. Promote's check refuses a beta whose workflows differ from main's (403 otherwise) and makes the stable tag right
  after (#1081).
- Signing key from OpenBao via GitHub OIDC (since 2026-12-01; fetch 1-2 s); the summary's "Vaultwarden" row is the old
  step name. Since b634a2a4/2b498caa the jobs that run `image/build.sh` (Release's bundle, Promote) also hold
  `contents: write`, on purpose: passing the 1.1 GB bundle as artifacts took up to 4 min. GH_TOKEN goes only to gh
  steps, checkout has `persist-credentials: false`.
- Weekly, not PR checks: `audit.yml`, `stale-words.yml`. `ansible.yml` is gone (last run 2026-11-24); its runs still sit
  in the timings window.
- Repo is public: hosted-runner minutes are free, so cost here means concurrency, not money.
- Runtime (Pi): `kiosk.service` (Cage + Chromium via `kiosk-session`, which relaunches Chromium every 1 s) and the
  user unit `kiosk-server.service` (Node; spawns Soloist), both `Restart=always`, 2 s; no `StartLimit*`, `MemoryMax` or
  process-level crash handlers, so an uncaught error restarts kiosk-server (and Soloist with it). App heartbeat
  watchdog restarts a silent Chromium (3 min, backoff to 1 h). `kiosk-health` checks only the boot after an update. HW
  watchdog 15 s. Journal persistent, 64 MB, on /data; app errors reach it via `POST /log`, at real priority since #862.
  Off the Pi (#860/#863/#1045): the web app sends a health report (`web/src/countdown/health.ts`, every 15 min, silent
  on failure by design) to countdown-server, which publishes MQTT `v1/devices/<id>/status` for Devi (OFFLINE badge
  after 20 min, pull only), `kiosk_up` + vitals to VictoriaMetrics, errors, problem changes and failed nightly updates
  to VictoriaLogs (`service=countdown-kiosk`). No alert rules, no kiosk dashboard; a failed update is not in the MQTT
  status. `sudo kiosk-status` over Tailscale is the on-Pi diagnostic.

## Decisions

- e2e runs without traces; tracing every test took a third or more of the run (`e2e.yml`). Dispatch `e2e.yml` for a
  traced report.
- Tests runs `test:coverage` instead of `npm test`, so unit tests don't run twice.
- ESLint cache key has no fallback across lockfile or tsconfig changes (`lint.yml` comment: type-aware rules depend on
  what the key hashes). PRs that change the lockfile, tsconfig or ESLint config lint from scratch (Type-aware lint
  82-124 s vs 26-54 s on a hit, 5 of 20 PR runs on 12-19/20). Rules profile flat (top rule 7.3%, 2026-12-20).
- Pis update nightly only, on every channel, with an on-screen restart countdown (#844, 2026-12-05, Nikolai's
  choice): time from release to a Pi is up to a day by design.
- `image.yml` moves a channel's tag before uploading and retries a failed move once after 30 s, keeping the error
  (1dab7706, #846), rather than moving it last and non-fatally.
- Beta then promote (2026-12-08, #882): stable releases only via Promote from a beta, in one job that publishes the
  release before building the cards (2b498caa), so neither waits on artifact transfers.
- Playwright runs without retries (`e2e/playwright.config.ts`): a flaky test fails the job instead of hiding. Don't
  propose retries; fix the test.

- Lint binaries are not npm devDependencies (`lint.yml` comment): the npm wrappers download the same releases unchecked
  on every job, and actionlint's npm build is an unofficial lagging WebAssembly port.
- `.github/actionlint.yaml` declares `ubuntu-26.04-arm` until actionlint knows it (1.7.12 is still latest on 2026-12-05).
- Submodule bump PRs stay a manual merge and `bump-countdown-api.yml` stays a copy per repo (Nikolai, 2026-12-19,
  countdown #420 closed not planned). Don't re-raise without new evidence.
- #860's alerts (offline, missed nightly, stuck/failed update, crash loop) were trimmed on 2026-12-05: health ping
  plus update-failure logs only (countdown-server PR 684 closed). Re-raise only with a kiosk problem found late.
- Stale words is weekly, not a PR check (`stale-words.yml` comment): a second full cspell pass, and a stale word harms
  nothing. Only repo in the estate with this check or `audit.yml` (gh search code, 2026-12-27).

## Rejected ideas

- CodeQL `paths-ignore` for test files (2026-11-30): moot since CodeQL left PRs.
- Tag automatically on merge (2026-12-04, still holds 12-08): the hand-made beta tag and the Promote dispatch are the
  gates (SECURITY.md, README); merge-to-beta-tag lag 21-83 s for 3 of 5 tags on 12-08.
- Minimum beta age before Promote (2026-12-08): one-off logic, and would block hotfixes; how long a beta soaks is
  Nikolai's call (12-08 promotions came 17-97 s after the beta).
- Retry or time out the release uploads (2026-12-23, again 12-29): stalls finish on their own with no error, and
  nobody waits on them (Pis install nightly).
- Reuse main's `image.yml` bundle for the beta (2026-12-23): impossible, the tag is baked into the manifest and
  config.json and the check build is signed with a throwaway cert (bundle.yml:171-176, build.sh:329-361).
- Shard the unit tests (2026-12-03, kept 2026-12-07): ~15-20 s off a ~70 s path at the cost of a second job's setup and
  merged coverage reports.

## Recent findings

- tests-and-checks, 2026-12-20: #921's Node-version key fix works (8/8 sampled jobs Node 24.24.0; misses now only
  on key changes). PR push-to-Global-PR-Status p50 96 s (n=20), `tests` last; Lint "+188%" flag is two key-change
  misses among the latest three. baseline-only skipped 12/234 PR runs since 12-08, all before label accept (12-12),
  0/97 after, yet delays `tests` start (p50 18 s vs 7 s). Flakes: PersonSwitcher fixed 55d0b42b (unproven),
  sonos-listener timeout once on main 12-19 (cause unknown). See the tests-and-checks issue.
- releases-and-deployment, 2026-12-29: since 12-23, 9 betas and 7 promotions all green; #1057's race fix landed
  (#1081, 16b64d8e: tag POST right after the workflows check, promote.yml:95-105), not yet tested by an overlapping
  merge. Release/Promote "regressions" are upload time (Release upload median 38 s on 12-19/20 -> 58 s on 12-27..29,
  bundle 1089 -> 1158 MB on 12-22) plus silent `gh release upload` stalls (5 of 15 promotions since 12-22, 142-291 s,
  no errors). Merge-to-tag lag now 19 s-3 h (human gate). No change advised; see the closed releases-and-deployment issue.
- structure-and-build-tooling, 2026-12-27: README submodule init fixed. Stale words failed 12-15 and 12-21 (5 words
  unused again after the 12-05 prune). Audit failed 12-21 (run 50832624820): nested semver 6.3.1/5.7.2,
  GHSA-rfgr-cjwv-66j6 (12-15), untouched by 5 grouped Renovate PRs; `npm audit fix --package-lock-only` = 24 lock
  lines. Renovate PRs need hand edits only for lint-rule majors (2/11). See the structure-and-build-tooling issue.
- runtime-and-observability, 2026-12-29: #859's fixes landed (#861, #862). Since 12-05 the kiosks report off the Pi;
  incidents #1046 (Spotify text in reported errors) and #1048 (journal lookup 45 s+, errors dropped) were found and
  fixed the same day. Health-report failures are unlogged on the Pi but refusals show in countdown-server's access log;
  a failed nightly reaches only VictoriaLogs. No change advised (estate: no push alerts until a problem is found late).
