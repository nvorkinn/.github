# devi

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Kotlin Multiplatform: Ktor server (`:server`, image by Jib, Deploy on push to main), Compose app (`:app:shared`,
Android, iOS), shared `:core`. Public, nvor-labs, Global PR Status (`create_global_pr_status.yml` + `all-checks.yml`).
`ci.yml` has a `changes` job (dorny/paths-filter) feeding reusable `ci-server.yml`, `ci-android.yml` (jobs `test`,
`build-and-lint`), `ci-ios.yml`, and `ci-e2e.yml` (Maestro on an emulator, push to main or by hand only);
iOS (macos-26) runs only on workflow_dispatch since #47 (12-22); none dispatched by 12-24. `ci-lint.yml` (actionlint, zizmor,
check-compose, spotless+detekt) runs inside CI. Build settings shared through `build-logic/` (#37); lefthook pre-commit. Gradle via
setup-gradle (writes caches on main only); configuration cache kept by separate actions/cache steps (d440097, 12-29).
Screenshot tests (Roborazzi) fail on diffs by design; the `accept-screenshots` label commits new ones and copies checks.
Deploy (now `release.yml` on a `v*` tag or by hand, PR to nvor-labs/cluster; the next lines describe the old deploy.yml): Jib image tagged by commit SHA -> ghcr, deploy over SSH Docker
context via Tailscale, secrets from OpenBao by OIDC (`secrets-map.json`), `compose up --wait`; Trivy scan off the path.
Rollback per README: re-run the deploy job of an earlier run (no rebuild, 30 days). The apps have no release pipeline:
debug builds, installed by hand. Runtime (docker-compose.yml): server + mosquitto sidecar on nikolai-server, `unless-stopped`,
TCP-only healthchecks (no HTTP route), json-file 10m x3, no memory limits; follows countdown's brokers (MQTT, backoff
1 s..1 min), SSH to hosts/tablets (bounded), Tailscale, FCM. ContainerWatcher pushes alerts for unhealthy countdown
containers, so devi is an alerter; nothing watches devi itself. App pings `/rpc` every 15 s and reconnects (#33).
Repo was created 12-20; 36 PRs in the first three days, mostly auto-merged.

## Decisions

- 2026-12-21 iOS off pull requests (#16): too much overhead; PR check went from median ~9.4 min to 1-3 min.
- 2026-12-21 AGP held below 9.5.0 (#25, renovate.json `allowedVersions`): IntelliJ can't sync 9.5. Not a CI reason;
  AGP 9.5.3 built iOS green on main 3 times.
- Renovate weekly (Mon before 6am London) "to limit macOS CI runs" (renovate.json description). Reason void since
  #47: Renovate PRs no longer reach macOS.
- 2026-12-22 iOS only by hand (#47): "iOS breakage won't show until someone does that".

## Rejected ideas

- 2026-12-22 Drop the `changes` job: it now skips Android or server on about half of PR runs (12-21..22, 23 runs).
- 2026-12-22 iOS on Renovate PRs (raised 12-21): #13's toolchain built green on main, and 2/21 main iOS jobs never got
  a macOS runner, so a gated Renovate PR would stall. Re-raise only if a Renovate merge breaks iOS on main.
- 2026-12-29 Merge queue or strict up-to-date branches: 1 semantic merge break in 111 main pushes (12-09..29).

## Recent findings

- **structure-and-build-tooling** (2026-12-24): README still opens with the KMP template (missing jvmMain) and repeats
  CLAUDE.md's commands (9/10 CLAUDE.md PRs also edited README). 1bb93d7 compiles for the iOS simulator on Linux (1m50
  cold); unused shared deps + empty proguard removed still build iOS sim and Android debug/release. docs/superpowers:
  9 unreferenced plan/spec files for shipped features. See #19.

- **runtime-and-observability** (2026-12-24): logback.xml still `YYYY` (logback 1.6.10 prints 2026-12-27..31 as 2027)
  and root `trace`: ApplicationTest writes 683 app log lines (400 per-WebSocket-frame, kRPC call args incl. Firebase
  installation IDs; no tokens) vs 67 at `info`, 12/12 pass. Per-library mutes added instead (lettuce, then hivemq).
  Outbound calls all bounded; server-side WS pings dropped as a rec since the app pings. See #20.

- **releases-and-deployment** (2026-12-23): merge -> running median 2.2 min (Deploy, 40 sampled). 4/58 runs failed
  first time (1 initial setup, 2 OpenBao policy missing a new secret, 1 Gradle "Binary store" flake); all re-run by
  hand 5-18 min after failing, old container kept serving. Jib is reproducible (58 tags, 25 digests) but compose recreates on
  every new tag: 33/58 deploys restarted the server (~5 s down) for an identical image. JsonFile has no
  ignoreUnknownKeys: rollback across 734b809 would empty notifications.json. See the issue.

- **tests-and-checks** (2026-12-29): 12-29 added R8 release + lintRelease, typed detekt, Kover floors to ci-android
  (the "+41%" flag is scope, not slowdown); build-and-lint 335-483 s on 5 PR runs, all config-cache misses from
  build-script churn. Steady state caches fine (52550158511: config cache reused, 65 from cache). Config-cache
  actions/cache steps save on PRs: one ClassNotFoundException dev.detekt.cli.Main flake (52485103140 attempt 1).
  accept-screenshots forces "android / test" green, and the coverage floors are skipped when tests fail. Main broke
  once (#102, stale base, detekt LongMethod). See the issue.
