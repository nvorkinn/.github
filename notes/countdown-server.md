# countdown-server

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

The broker (Python, gunicorn, uv; `vendor/countdown-api` is the contract submodule, bumped by
`bump-countdown-api.yml` on one reused branch `chore/bump-countdown-api`, which relocks uv.lock since 7335ca33,
2026-12-05) plus infra images (caddy arm64-only, fluent-bit, victoria-metrics/logs, sqlite-web). Public repo, so
runner minutes are free.

CI: `tests.yml` on PR and push to main: `test` in 3 pytest-shard shards (Redis via docker, Codecov), `ty` (+deptry),
`image` matrix x5 (buildx with GHA cache scope `image-<name>`, Trivy blocking, config checks; broker also starts its
services; buildx `cache-to` on push only since 90ee489f). Critical path is `test image (broker)` (~75 s, leads the
slowest shard by ~5-15 s) on a setup-uv cache hit. The broker build
fetches geodata (dbip, places, zctas, mta, LA Metro from gitlab.com) in per-file stages keyed on server ETags.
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
tflint hook exists only locally. setup-uv cache: one key (Python + hash of every pyproject.toml/uv.lock, the
submodule's included), saved by whichever of ty/shards/lint finishes first, all installing the same groups; works
(hits after one miss). `fakeredis[lua]` pulls lupa 2.8, which has no x86_64 manylinux wheel on 3.15: every miss
compiles it (~2-2.5 min). Tests run the real enqueue Lua script on fakeredis (test_render_jobs.py:147-158), so the
extra is needed. bump-countdown-api.yml's setup-uv saves a 0 MB entry under another key (no submodule checkout).

## Decisions

- Python's minor/major moves by hand in .tool-versions (renovate.json5): untested versions can lack wheels.
- Trivy blocks PRs; `.trivyignore` entries carry an expiry (tests.yml comment), as in countdown.
- Production is promoted by hand when the owner chooses (4 promotes vs 84 releases in 21 days): design, not delay.
- Bump PRs stay red until the server serves what the new contract adds (contract tests); that is the check working.

## Rejected ideas

- 2026-12-08 Narrowing setup-uv's `cache-dependency-glob` to the root uv.lock: 1 of 52 submodule-only bumps in 21
  days changed the key; nearly all key changes come from the root lock. Dropping `fakeredis[lua]`: tests need it.
- 2026-12-07 Push alerting / an uptime monitor for the broker: none in the estate (playbook); no incident here went
  unnoticed for lack of one. Re-raise only with an outage found late.

## Recent findings

- **releases-and-deployment** (2026-12-05): merge->release median 2.5 min (hand tags), release ~2.2 min, promote
  ~2.3 min + approval (13-16 s). Failures: 4 on 11-16 from the change (db-viewer unhealthy x3, missing secret), 1 on
  12-04 from countdown's prune on the shared host ("failed commit on ref ... ingest", which `retry_lost_lease` doesn't
  match). Rollback across a migration fails (Alembic CommandError, reproduced) after `_back_up` deleted the only
  pre-migration copy. Issue: releases-and-deployment report of 2026-12-05.
- **tests-and-checks** (2026-12-08): Tests +208% / Lint +1186% flags are setup-uv misses after Python 3.15 (#704)
  compiling lupa: miss runs 206-268 s vs hits 67-81 s, Lint pre-commit 118-166 s vs 6-9 s. ~26 key changes in 21 days
  (11 Dependabot, now gone). No lupa release with cp315 wheels yet (2.9 unreleased). 12-08 failures real. Issue:
  tests-and-checks report of 2026-12-08 (closed).
- **structure-and-build-tooling** (2026-12-06): Renovate has updated no Python dependency since replacing
  Dependabot: pep621 detects none of the unconstrained deps, and the filelock security fix failed ("artifact update
  failed"; `uv lock` needs the submodule, countdown has `cloneSubmodules: true`). Broker image ships the `lint` group
  (`--no-dev` keeps default group `lint`; +34 MB compressed per arch since v3.77.0). tests.yml Redis 8.10 vs compose
  8.12; tflint never in CI. Issue: structure-and-build-tooling report of 2026-12-06.
- **runtime-and-observability** (2026-12-07): no change needed. Every outbound call has a timeout, failures are logged
  and retried next cycle, start-up is checked in CI and by `up --wait`; Release 63/63 green in 21 days. Only nit: the
  `LOG_REQUEST_HEADERS` tracer logs query strings (one-time codes) and Remote-Email when on; off since 2026-10-13.
  Issue: runtime-and-observability report of 2026-12-07 (closed).
