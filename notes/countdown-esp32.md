# countdown-esp32

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

ESP32 e-paper firmware (PlatformIO, espressif32 pinned at 8.0.0, Arduino core 3.x). `firmware.yml` on PR and push: `test`
(native unit tests + gcovr 95% line gate + Codecov, ~0.7 min) and a `build` matrix prod/dev (two hardware envs each,
~2.4 min, the critical path). `release.yml` (v* tag push, or dispatch that tags main's head) checks the commit is on main, rebuilds via
firmware.yml `workflow_call` (version names files only) and publishes 8 binaries + SHA256SUMS; no secrets. No OTA:
boards are flashed by USB, so a release is the end of the GitHub path; rollback = flash an older release's app-only file.
`provision.yml` tests provision/ (path-filtered, rare). Global PR Status pattern in place. vendor/countdown-api is a
submodule (headers only: firmware reads only its cpp/), moved by `bump-countdown-api.yml` (since 2026-12-07), a rewrite
rather than a copy of countdown's (force-pushes the branch, no push trigger). No lib_deps (all libs in lib/), no
linters. provision/ is a small uv project (no Python pin, tag-pinned actions). README setup works on a fresh copy.
Runtime: setup() joins Wi-Fi (saved net 5 min, then set-up portal 5 min, then ESP.restart), registers, then loop() polls
the broker (10 s HTTP timeouts, 60 s retry, Retry-After capped at 1 h). Each poll carries up to 50 log lines and an
`esp32` metrics line (uptime_s, free_heap, min_free_heap, free_psram, wifi_rssi, reset_reason, logs_dropped);
countdown-server forwards them to VictoriaLogs/VictoriaMetrics. No task watchdog: every panel wait is bounded.

## Decisions

- 2026-10 espressif32 pinned (8.0.0 broke the build once, platformio.ini comment): moves by hand, with a board test.
- Both prod and dev built on every PR so a broken -dev env shows before release (firmware.yml comment).

## Rejected ideas

- 2026-12-10 Promote main's push-run artifacts instead of rebuilding on release: binaries differ only by
  __DATE__/__TIME__ (69 bytes); saves ~2.5 min per ~weekly release, adds artifact lookup and diverges from the estate.
- 2026-12-10 Path filter on firmware.yml: 4 of the last 40 merged PRs were renovate/provision-only; ~20 runner-min
  total, not worth the extra config.

## Recent findings

- **runtime-and-observability** (2026-12-10): every recovery path is bounded and logged; no crash/hang PRs; no
  secrets logged. Gap: the `esp32_*` metrics reach VictoriaMetrics but countdown-server's only dashboard
  (screens.json, 11 queries) reads none of them. Post-setup Wi-Fi relies on driver auto-reconnect only (unproven,
  no incident). Issue: runtime-and-observability report of 2026-12-10.

- **structure-and-build-tooling** (2026-12-10): 9 bump PRs in 3 days, each a hand click (auto-merge 10-158 s after
  opening); 8/9 changed nothing under cpp/. Same fix as countdown #420 (auto-merge, shared workflow). README:379 and
  wifi.html:9 point at countdown-server/authentik-assets, deleted 2026-11-08. Fresh-copy `pio test -e native`: 148/148,
  17 s. Issue: structure-and-build-tooling report of 2026-12-10.
- **tests-and-checks** (2026-12-10): build jobs cache only `~/.platformio/.cache` (archives, 1.1 GB), so every run
  unpacks 4.2 GB of toolchains: 53-68 s per build job (10/10 jobs); #60 (12-10) caches the unpacked packages instead. 0 failures in 21 days. PIO core installed
  unpinned (`pip install --upgrade platformio`), no breakage seen. Issue: tests-and-checks report of 2026-12-10.
- **releases-and-deployment** (2026-12-10): 6/6 release runs green first try (2.5-3.1 min); 5 hand tags, 1 dispatch;
  tag timing is the owner's. Rebuild matches main's artifact but for the compile timestamp. README Releases section
  points updaters at the merged (erasing) image. Issue: releases-and-deployment report of 2026-12-10.
