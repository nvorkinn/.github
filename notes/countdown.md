# countdown

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Python (uv workspace: `shared/`, `renderer/`, `providers/`) that draws frames for the e-paper screens into Redis;
`api/` is the countdown-api submodule (store contract), moved by `bump-countdown-api.yml` (branch
`chore/bump-countdown-api` reused for every bump PR). Public repo, so runner minutes are free.

CI: `tests.yml` on pull_request and push to main, 4 parallel jobs (`test`, `snapshots`, `renderer-image`,
`providers-image`), no `needs:`; superseded PR runs of Tests and Lint are cancelled (#493). `snapshots` pulls `ghcr.io/nvorkinn/countdown-snapshots:<hash of
Dockerfile, uv.lock, pyprojects>` when main has published it (only push builds/publishes), else builds
(`dev/snapshots.Dockerfile`, layer cache scope `snapshots`, written on push only). `test` runs pytest against Redis
from its image (no apt since #430). Image jobs build the Dockerfiles, smoke-test, and run a blocking Trivy scan (the
only scan). `lint.yml` is one job since #427/#428: `uv sync`, then ruff, ty, deptry, pre-commit, actionlint, zizmor,
shellcheck, hadolint. uv cache (#440, 12-10): `actions/cache` keyed `uv-<os>-<arch>-<hash .tool-versions>-<hash
uv.lock>`, fallback without uv.lock, saved by `test` only after `uv cache prune --ci` (~9 MB), restored by Lint; image
jobs, bump and release run setup-uv without cache, release without `uv sync` (4a5b709b). Python 3.15 since #434
(2026-12-08); `lupa` (fakeredis[lua], needed: render_queue Lua scripts run on fakeredis in tests) has no cp315 wheel,
so it builds from source (~2.5-3 min) on a uv cache miss and in every snapshot image build. `bikes.yml` (Go provider,
path-filtered) and `accept-screenshots.yml` (label) since 12-11/12. Global PR Status pattern in place (all-checks
waits for Tests, Lint, CodeQL, GHAS, Bikes provider, Accept screenshots); CodeQL Analyze (python) ends within ~6 s of
`test` on PRs. Releases (k3s since 12-22..28, Docker deploy removed ce7a7c98): tag made by hand (`gh release
create`, often seconds after a countdown-server release) -> `release.yml` builds per-arch images (registry cache),
tags by version, attests, then calls nvor-labs/cluster `bump.yml` (pinned sha, PAT `COUNTDOWN_API_BUMP_TOKEN`),
which opens a PR moving `countdown/kustomization.yaml` newTag; a person merges it, Argo CD (auto-sync, prune,
selfHeal, tracks cluster main, default poll) rolls dev. `promote.yml` (dispatch + `approve-prod`) calls the same
bump.yml for `prod/countdown` (separate k3s cluster): another hand-merged PR. No rebuild; rollback = promote an older
tag. The bump job runs in environment dev/prod, so the GitHub deployment turns success when the PR opens, not when
Argo syncs. Renovate (shared preset, daily grouped PR) since 2026-12-04, replacing Dependabot.

Runtime (nvor-labs/cluster `countdown/`, dev and prod k3s, prod one node): 22 provider Deployments (Recreate, 1 replica,
96/256Mi), render-worker StatefulSet (2, 256/512Mi), ticker (64/256Mi); read-only FS, no probes (no livenessProbe
anywhere in cluster), default restart. Redis in-cluster: no persistence, maxmemory 128mb, readiness ping only. Logs:
JSON on stderr -> cluster Fluent Bit -> VictoriaLogs (`device`/`worker` field, no screen location). Workers' OTLP
metrics -> VictoriaMetrics ("Screens" dashboard); providers export no metrics but publish a retained MQTT state per
cycle (`v1/providers/<id>/state`, 7-day expiry, since #535 / cluster a73ab51, 12-29) which Devi reads (no UI, no age
check yet). Devi's ContainerWatcher now reads Argo CD's resource tree (k3s), so crash loops reach FCM. Every HTTP call
has a timeout; Redis loss retried (workers back off 1-30 s; providers' runner client has no read timeout by design,
config.py:25); a render past 20 s kills the worker (faulthandler) and kubelet restarts it. No alert rules anywhere.

Build tooling: one uv.lock for everything, lint tools included (`lint` group; ruff/ty pre-commit hooks are local `uv run
--frozen`). Images install only the release's wheels (`dev/build_dist.sh`: `uv build` + `uv export` ->
`pip --require-hashes`, then pip removed). Python is pinned once in `.tool-versions` (#425; passed to the image builds
as UV_PYTHON, release bases float on `python:<v>-slim` on purpose, APT_UPGRADES); uv (0.14.0) sits in `.tool-versions`,
snapshots.Dockerfile and three `uv_build` ranges, which Renovate moves in one PR (6312405). Go provider
`providers/bikes`: `go` directive in go.mod (setup-go reads it) and the `golang:` tag in its Dockerfile, two pins;
Renovate moved only the image in #453, aligned by hand in #497. `bump-countdown-api.yml` relocks uv.lock and tidies
bikes' go.mod itself; it is a per-repo copy by decision (#420).

## Decisions

- Trivy blocks PRs on purpose: `.trivyignore` entries carry `exp:` so an accepted finding "fails CI again" when it
  expires; fixes go in the Dockerfiles (pip removed, `apt-get upgrade`) rather than ignores.
- Production is promoted by hand, when the owner chooses (promote.yml header): 4 promotes vs 39 releases to 12-22,
  6 of 10 since (k3s), is the design, not a pipeline delay.
- Snapshot image python base is pinned by digest; since #426 (2026-12-07) Renovate may bump it (and Python), reversing
  the earlier hands-only rule; a new base can still change the goldens' pixels.
- Dev cluster PRs are merged by hand, not by the release (f359a4f9, 2026-12-22; reason not recorded).
- Images never install from an index, only the release's wheels (README "The store contract").

## Rejected ideas

- 2026-12-15 Dropping `.tool-versions` from the uv cache fallback key: saves at most 42 s on uv-bump PRs, because the
  snapshot image rebuilds in parallel for 206-265 s, and nobody waits on those PRs. Re-raise if uv bumps stop touching
  the Dockerfile.

- 2026-12-05 Trivy off the PR path onto a schedule: 8/19 PR failures in 21 days were new CVEs on bot PRs, but the owner
  fixed them in 26 min when present (longer waits were overnight/idle), the blocking is the recorded design, and
  release has no scan to take over the gate. Re-raise only if scan failures start costing active waiting time.
- 2026-12-05 Push alerting (vmalert rules on the pool's `problem`/`last_success` metrics): no recorded outage or
  incident PR, and the estate has no alerting tool (media-stack rejected one too). Re-raise if an outage is noticed late.
- 2026-12-05 Capping the render queue: the enqueue flag's TTL equals the tick (60 s), so jobs pile up only while no
  worker drains and the ticker runs; workers restart on their own and the script is countdown-api's contract.
- 2026-12-19 (#420, owner) Auto-merging submodule bump PRs and one shared bump workflow: bump PRs stay hand-merged,
  the workflow stays a copy per repo.
- 2026-12-30 Renovate rule to bump go.mod's `go` directive with the golang image: one drift (12-12..19) cost nothing
  measurable. Re-raise if a Go toolchain mismatch breaks CI or the image.

## Recent findings

- **tests-and-checks** (2026-12-15): no change needed. The 3.15 uv-cache regression is fixed by #440 (PR Tests 60-106 s,
  Lint 20-33 s since). Slow runs left are snapshot rebuilds (206-267 s) on Renovate uv.lock/uv bumps. uv bumps also
  miss the uv cache (`.tool-versions` in key), at most 42 s more because the snapshot rebuild runs in parallel;
  nobody waits (merged 29 min-2.5 h after opening). Failures 12-11..14 all real or deliberate. Render-queue fix
  39536634 still unproven. Issue: tests-and-checks report of 2026-12-15 (closed).
- **structure-and-build-tooling** (2026-12-30): layout, pins and lock sound; Docker deploy removal left no dead refs;
  12-05 items fixed (#503) or settled (#420). Left: dev deps pytest-mock (no `mocker` anywhere) and pyinstrument
  referenced only in pyproject.toml; Redis version hand-copied into README.md:179 and providers/README.md:154 (8.10,
  stale vs tests.yml 8.12). Issue: structure-and-build-tooling report of 2026-12-30.
- **runtime-and-observability** (2026-12-30): k3s move kept the behaviour (exit -> restart, timeouts, backoff); no
  outage PR since 12-05 (12-19 hardening batch, #537 two Pocket ID ConnectionErrors on dev). Gap: provider MQTT state
  has no staleness check, so a stalled loop or dead publisher shows its last state up to 7 days; Devi already shows
  hosts' lastSeen. runner.py:11-12 still overclaims "Nothing in a cycle crashes". Issue: runtime-and-observability
  report of 2026-12-30.
- **releases-and-deployment** (2026-12-30): deploy is now GitOps (cluster PR + Argo CD); shared-host prune race and
  12-15 SSH promote failures gone with the Docker deploy. Tag -> prod PR merged median 9.7 min (6 promotes), release
  2.6 min, 0 failures. promote's dev gate passes when the dev PR opens: 5/6 promotes dispatched before it merged.
  Argo sync time unmeasurable from GitHub. Issue: releases-and-deployment report of 2026-12-30.
