# countdown-server

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

The broker (Python, gunicorn, uv; `vendor/countdown-api` is the contract submodule, bumped by
`bump-countdown-api.yml` on one reused branch `chore/bump-countdown-api`, which relocks uv.lock since 7335ca33,
2026-12-05) plus infra images (caddy arm64-only, fluent-bit, victoria-metrics/logs, sqlite-web). Public repo, so
runner minutes are free.

CI: `tests.yml` on PR and push to main: `changes` (dorny/paths-filter; PRs run `e2e` (browser tests), `ty` (+deptry)
and each image's build only for what they change, main runs everything), `test` in 3 pytest-shard shards (Redis via
docker, Codecov), `image` matrix (buildx, GHA cache scope `image-<name>`, mode=max, `cache-to` on push only since
90ee489f; Trivy blocking, config checks; broker also starts its services). Critical path is `test image (broker)`
(~60-100 s on a cache hit, level with the slowest shard). The broker image builds the pmtiles CLI from pinned Go source
(a0d8f813, 2026-12-11): the release binary carries 47 fixed HIGH CVEs (Dockerfile comment); on a miss that stage
costs 85-98 s. The broker build fetches geodata in per-file stages keyed on server ETags.
`lint.yml` = pre-commit (Biome via npm ci). CodeQL on push and weekly only. Claude Code Review on PRs (skips
Renovate). Cloudflare plans on PRs touching infra/cloudflare. Global PR Status in place (all-checks waits for Tests,
Cloudflare, Lint, Claude Code Review, GHAS). Concurrency cancels superseded PR runs. Release uses registry cache,
not GHA.

Release path: tag made by hand (`gh release create`, 82/84 in 21 days; often within seconds of a countdown release,
35/84 within 3 min) -> `release.yml` per-arch builds (registry cache) -> `images` join -> `deploy (dev)` (starts with
the builds, waits for the tag's images, pulls and `up --wait` over `DOCKER_HOST=ssh://`, then `image prune -af`).
`promote.yml` (dispatch, `approve-prod`) deploys prod by the same tag, no rebuild; rollback = promote an older tag.
Secrets from OpenBao since e342dff4 (2026-12-01; 21-26 s -> 3-6 s). Dev host shared with countdown's dev deploy.
The broker's migrations are forward-only; the only pre-migration copy is `data/broker.db.bak-<revision>` (db.py).

Runtime: compose runs the broker (1 gunicorn gthread worker, 32 threads; healthcheck = DB query) and six providers on
the same image, all on `broker/providers/loop.py` (cycle errors logged, next tick retries; no healthcheck, by design:
stale data expires and shows as "Not available" on the screens dashboard). CI's `check_image_starts.py` starts every
service on the image. Logs json-file 10m x3 -> Fluent Bit -> VictoriaLogs (1 week); no alert rules.

Build tooling: one uv.lock (`default-groups = ["dev", "lint"]`, lint tools run from it via local pre-commit hooks;
Biome from package-lock.json, runner's preinstalled Node). uv 0.13.13 and Python 3.15 pinned in `.tool-versions`
(#701, #704, 2026-12-08), read by setup-uv in CI and the image builds. Renovate (shared preset, no group rules)
replaced Dependabot 2026-12-04 (#658); `cloneSubmodules` since 0fecbd92. CI's Redis is read from docker-compose.yml.
tflint hook exists only locally. setup-uv cache keyed on uv.lock alone (7d13e725, 2026-12-10). lupa is gone: tests run a
Python stand-in for the enqueue script on fakeredis (6035764d, 2026-12-10), so a setup-uv miss now costs little (runs
80-114 s, 80 MB entry). bump-countdown-api.yml's setup-uv saves a 0 MB entry under another key.

## Decisions

- Python's minor/major moves by hand in .tool-versions (renovate.json5): untested versions can lack wheels.
- Trivy blocks PRs; `.trivyignore` entries carry an expiry (tests.yml comment), as in countdown.
- Production is promoted by hand when the owner chooses (4 promotes vs 84 releases in 21 days): design, not delay.
- Bump PRs stay red until the server serves what the new contract adds (contract tests); that is the check working.
  They are the largest share of PR failures (39 of 86 since 11-23), with Trivy blocks on newly published CVEs.
- pmtiles is built from source, not taken as the release binary, for Trivy (Dockerfile:40-47).

## Rejected ideas

- 2026-12-07 Push alerting / an uptime monitor for the broker: none in the estate (playbook); no incident here went
  unnoticed for lack of one. Re-raise only with an outage found late.

## Recent findings

- **releases-and-deployment** (2026-12-05): merge->release median 2.5 min (hand tags), release ~2.2 min, promote
  ~2.3 min + approval (13-16 s). Failures: 4 on 11-16 from the change (db-viewer unhealthy x3, missing secret), 1 on
  12-04 from countdown's prune on the shared host ("failed commit on ref ... ingest", which `retry_lost_lease` doesn't
  match). Rollback across a migration fails (Alembic CommandError, reproduced) after `_back_up` deleted the only
  pre-migration copy. Issue: releases-and-deployment report of 2026-12-05.
- **tests-and-checks** (2026-12-11): lupa compile gone (6035764d). New slow mode: broker `Build image` rebuilding the
  pmtiles stage (RUN 85-98 s; PR Tests 188-193 s vs 80-116 s). It hit reading index-image-broker #198 (written by a
  full build) and missed twice reading #199 (written 15:21 by an all-cached build); blobs still present, Dockerfile and
  golang digest unchanged; cause unknown. Cache 10.7 GB (>10 GB) but no eviction misses. No flakes (3 reruns/400).
  Issue: tests-and-checks report of 2026-12-11.
- **structure-and-build-tooling** (2026-12-06): Renovate has updated no Python dependency since replacing
  Dependabot: pep621 detects none of the unconstrained deps, and the filelock security fix failed ("artifact update
  failed"; `uv lock` needs the submodule, countdown has `cloneSubmodules: true`). Broker image ships the `lint` group
  (`--no-dev` keeps default group `lint`; +34 MB compressed per arch since v3.77.0). tests.yml Redis 8.10 vs compose
  8.12; tflint never in CI. Issue: structure-and-build-tooling report of 2026-12-06.
- **runtime-and-observability** (2026-12-07): no change needed. Every outbound call has a timeout, failures are logged
  and retried next cycle, start-up is checked in CI and by `up --wait`; Release 63/63 green in 21 days. Only nit: the
  `LOG_REQUEST_HEADERS` tracer logs query strings (one-time codes) and Remote-Email when on; off since 2026-10-13.
  Issue: runtime-and-observability report of 2026-12-07 (closed).
