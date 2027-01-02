# countdown-server

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

The broker (Python, gunicorn, uv; `vendor/countdown-api` is the contract submodule, bumped by
`bump-countdown-api.yml` on one reused branch `chore/bump-countdown-api`, which relocks uv.lock since 7335ca33,
2026-12-05); the infra images (caddy, fluent-bit, victoria-metrics, sqlite-web) are upstream ones since 2026-12-24.
Public repo, so runner minutes are free.

CI: `tests.yml` on PR and push to main: `changes` (dorny/paths-filter; PRs run `e2e` (browser tests), `ty` (+deptry)
and the broker image build only for what they change, main runs everything), `test` in 3 pytest-shard shards (`-n auto`,
Redis and Mosquitto via docker, Codecov), `image` (broker only since f717eadf/62f7c651, 2026-12-23/24: the infra images
went to upstream; amd64 on PRs, + arm64 on push; buildx GHA cache, `cache-to` on push only; Trivy blocking, config
checks, starts its services). PR critical path: the slowest shard (~80 s, longest job in 16/20 PR runs), then broker
image (~60-90 s). `testpaths = ["tests"]` since #858, so vendor tests no longer run. The broker image builds pmtiles from pinned Go source
(a0d8f813). `lint.yml` = pre-commit (Biome via npm ci). CodeQL on push and weekly only. Claude Code Review on PRs (skips
Renovate). Cloudflare plans on PRs touching infra/cloudflare. Global PR Status in place (all-checks waits for Tests,
Cloudflare, Lint, Claude Code Review, GHAS). Concurrency cancels superseded PR runs. Release uses registry cache,
not GHA.

Release path (GitOps since 12-22..28, Docker deploy removed 8569bf38): hand `gh release create` (49/50 tag pushes since
12-10) -> `release.yml` per-arch builds (registry cache) -> `image` join -> `deploy (dev, cluster)` = nvor-labs/cluster
`bump.yml` (PR on reused `bump/countdown-server`, PAT `COUNTDOWN_API_BUMP_TOKEN`; hand merge; Argo CD auto-sync on
main, default poll). `promote.yml` (dispatch, `approve-prod`) -> same `bump.yml` for prod (`bump/countdown-server-prod`),
no rebuild; rollback = promote an older tag (+ restore the `.bak` if a migration lies between). Promotes now follow
almost every release within minutes. k3s: 1 replica, `Recreate`, DB on hostPath `/opt/countdown-server/data`.
Migrations forward-only; db.py refuses an unknown revision before backing up and keeps one `.bak` (by design, docstring).

Runtime (k3s since 12-28; manifests in nvor-labs/cluster `countdown/`, prod overlay `prod/countdown/`): broker =
1 gunicorn gthread worker, 32 threads (one worker: in-memory throttles), readiness probe only (`/api/status/health`, a
DB count), memory request 256Mi, no limit; dev pinned to nikolai-server beside the home/* apps, prod on countdown-prod.
No liveness probe anywhere in the cluster (estate-wide readiness-only). Live feeds hold a thread each, up to 600 s, at
most 2 per device. bikes-map provider runs beside it; the 21 other providers run the countdown-providers image (limits
256Mi via kustomization). Provider states (retained MQTT, 7 d expiry) carry ran_at/interval_s/next_run for Devi. Logs:
JSON to stdout -> Fluent Bit DaemonSet -> VictoriaLogs; Telegraf reports container memory since 2027-01-01. No alert
rules; Devi is the only push alerter.

Build tooling: one uv.lock (`default-groups = ["dev", "lint"]`, lint tools run from it via local pre-commit hooks;
Biome from package-lock.json, runner's preinstalled Node; image installs `--no-default-groups`). uv.lock moves by
weekly Renovate lockFileMaintenance PRs (#761, #795, #818, #850). uv 0.13.13 and Python 3.15 pinned in `.tool-versions`
(#701, #704, 2026-12-08), read by setup-uv in CI and the image builds. Renovate (shared preset, no group rules)
replaced Dependabot 2026-12-04 (#658); `cloneSubmodules` since 0fecbd92. No compose file any more: the test job checks
out nvor-labs/cluster and reads Mosquitto's tag from it (c465b286, 12-28), but Redis is a hand pin (tests.yml
REDIS_IMAGE + Renovate customManager), as in countdown. terraform hooks (fmt, validate, tflint) run only locally (lint.yml
SKIP); tflint unpinned. scripts/fetch_geodata.py is stdlib-only, so CI runs it with the runner's python3. setup-uv cache keyed on uv.lock alone (7d13e725, 2026-12-10). lupa is gone: tests run a
Python stand-in for the enqueue script on fakeredis (6035764d, 2026-12-10), so a setup-uv miss now costs little (runs
80-114 s, 80 MB entry). bump-countdown-api.yml's setup-uv saves a 0 MB entry under another key.

## Decisions

- Python's minor/major moves by hand in .tool-versions (renovate.json5): untested versions can lack wheels.
- Trivy blocks PRs; `.trivyignore` entries carry an expiry (tests.yml comment), as in countdown.
- Production is promoted by hand when the owner chooses: design, not delay (now ~1 promote per release, 10 in 12-23..30).
- The release does not merge the dev cluster PR (auto-merge removed f359a4f9, 12-22; countdown the same).
- One pre-migration `.bak` only, same disk (db.py `_back_up` docstring): guards a bad migration, not a lost disk.
- Bump PRs stay red until the server serves what the new contract adds (contract tests); that is the check working.
  They are the largest share of PR failures (39 of 86 since 11-23), with Trivy blocks on newly published CVEs.
- pmtiles is built from source, not taken as the release binary, for Trivy (Dockerfile:40-47).

## Rejected ideas

- 2026-12-07 Push alerting / an uptime monitor for the broker: none in the estate (playbook); no incident here went
  unnoticed for lack of one. Re-raise only with an outage found late (still none, 2027-01-02).

## Recent findings

- **releases-and-deployment** (2026-12-31): GitOps path; published -> prod PR merged median 11.7 min (10), release
  run 138 s, dev PR merge median 3.3 min (18), Argo poll unmeasured. 0 failures since 12-28 (the 5 earlier ones were all
  in the removed Docker deploy). promote's dev check passes on PR open: 5/10 promotes dispatched before the dev merge,
  same as countdown #539. 12-05 rollback fix done (refuse before backup). Issue: releases-and-deployment report of 2026-12-31.
- **tests-and-checks** (2026-12-26): PR Tests ~100 s (median 1.7 min); owner merges a median 2 min after opening, so
  the check is the wait. pmtiles miss mode gone (Build image max 62 s in 40 runs). Shard time is vendor tests (go build
  ~22 s on one worker, shards 1-2) and three Redis-down tests (redis-py 8.2.1 default retry: 3.8 s per failed call;
  prod clients in app.py retry the same way, a runtime-theme question). Push "+79%" = queue 17-60 s + broker layer
  rebuilds. Flakes: TTL test fixed 12-15 (3b0bb87a); one Docker Hub blob pull failure in 400 runs.
  Issue: tests-and-checks report of 2026-12-26.
- **structure-and-build-tooling** (2027-01-01): all four 12-06 findings fixed (lock maintenance PRs weekly,
  cloneSubmodules, `--no-default-groups`, Redis matches cluster 8.12). Left: Redis pinned by hand while Mosquitto is read
  from the cluster checkout; compose/Caddy-era leftovers (.gitignore env files, auth.py:230, config.py:175,
  architecture.md:139); README's pre-commit command fails on a fresh copy without Terraform. Settings docs overlap is
  small (2 variables). Issue: structure-and-build-tooling report of 2027-01-01.
- **runtime-and-observability** (2027-01-02): no change needed after the k3s move. Every blocking wait in the broker
  is bounded (Redis 1 s, SQLite 5 s, HTTP 4-28 s, Pocket ID lock 5 s), so a wedge a liveness probe would fix has no
  path; no runtime incident since 12-07. Watch: 32 threads vs feeds (2 per device), memory once Telegraf has data.
  Nits: `clients/mqtt.py` publisher thread unguarded, health docstring says Caddy. Issue: runtime-and-observability
  report of 2027-01-02 (closed).
