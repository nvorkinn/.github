# devi

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Kotlin Multiplatform: Ktor server (`:server`, image by Jib, Deploy on push to main), Compose app (`:app:shared`,
Android, iOS), shared `:core`. Public, nvor-labs, Global PR Status (`create_global_pr_status.yml` + `all-checks.yml`).
`ci.yml` has a `changes` job (dorny/paths-filter) feeding reusable `ci-server.yml`, `ci-android.yml`, `ci-ios.yml`;
iOS waits for both Linux jobs and runs on push to main only (macos-26, device framework link ~4-7 min). Gradle via
setup-gradle (writes caches on main only); `GRADLE_CACHE_ENCRYPTION_KEY` passed to every job since #34 (12-22).
Repo was created 12-20; 36 PRs in the first three days, mostly auto-merged.

## Decisions

- 2026-12-21 iOS off pull requests (#16): too much overhead; PR check went from median ~9.4 min to 1-3 min.
- 2026-12-21 AGP held below 9.5.0 (#25, renovate.json `allowedVersions`): IntelliJ can't sync 9.5. Not a CI reason;
  AGP 9.5.3 built iOS green on main 3 times.
- Renovate weekly (Mon before 6am London) "to limit macOS CI runs" (renovate.json description).

## Rejected ideas

- 2026-12-22 Drop the `changes` job: it now skips Android or server on about half of PR runs (12-21..22, 23 runs).
- 2026-12-22 iOS on Renovate PRs (raised 12-21): #13's toolchain built green on main, and 2/21 main iOS jobs never got
  a macOS runner, so a gated Renovate PR would stall. Re-raise only if a Renovate merge breaks iOS on main.

## Recent findings

- **tests-and-checks** (2026-12-22): PR check median 88 s (23 runs), Android job is the path (~147 s). Config-cache
  key since #34 saved no entry (0 in actions/caches, 4/4 runs "no cached configuration"). Cache at 10.5 GB cap, oldest
  entry ~2.5 h old; no PR-path misses seen. Main iOS: 7/18 queued 5-10 min, 2/21 never acquired.
