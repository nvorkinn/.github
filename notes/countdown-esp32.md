# countdown-esp32

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

ESP32 e-paper firmware (PlatformIO, espressif32 pinned at 8.0.0, Arduino core 3.x). `firmware.yml` on PR and push: `test`
(native unit tests + gcovr 95% line gate + Codecov, ~0.7 min) and a `build` matrix prod/dev (two hardware envs each,
~2.4 min, the critical path). `release.yml` calls firmware.yml via `workflow_call` and publishes binaries.
`provision.yml` tests provision/ (path-filtered, rare). Global PR Status pattern in place. vendor/countdown-api is a
submodule (headers only).

## Decisions

- 2026-10 espressif32 pinned (8.0.0 broke the build once, platformio.ini comment): moves by hand, with a board test.
- Both prod and dev built on every PR so a broken -dev env shows before release (firmware.yml comment).

## Rejected ideas

- 2026-12-10 Path filter on firmware.yml: 4 of the last 40 merged PRs were renovate/provision-only; ~20 runner-min
  total, not worth the extra config.

## Recent findings

- **tests-and-checks** (2026-12-10): build jobs cache only `~/.platformio/.cache` (archives, 1.1 GB), so every run
  unpacks 4.2 GB of toolchains: 53-68 s per build job (10/10 jobs). 0 failures in 21 days. PIO core installed
  unpinned (`pip install --upgrade platformio`), no breakage seen. Issue: tests-and-checks report of 2026-12-10.
