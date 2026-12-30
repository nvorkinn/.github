# countdown

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Python (uv workspace: `shared/`, `renderer/`, `providers/`) that draws frames for the e-paper screens into Redis;
`api/` is the countdown-api submodule (store contract), moved by `bump-countdown-api.yml` (branch
`chore/bump-countdown-api` reused for every bump PR). Public repo, so runner minutes are free.

CI: `tests.yml` on pull_request and push to main, 4 parallel jobs (`test`, `snapshots`, `renderer-image`,
`providers-image`), no `needs:`, no concurrency group. `snapshots` pulls `ghcr.io/nvorkinn/countdown-snapshots:<hash of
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

Runtime (k3s, dev and prod clusters, beside countdown-server): providers Deployments (Recreate, 1 replica),
render-worker StatefulSet (2 replicas) and a ticker; images pinned by tag, no probes. Logs -> countdown-server's Fluent Bit -> VictoriaLogs; workers' OTLP metrics (last_success,
expired_panels, api.status, problem, queued) -> VictoriaMetrics, "Screens" dashboard in countdown-server. No alert rules
in any readable repo. Every HTTP call has a timeout; Redis loss is retried (workers back off 1-30 s); a render past 20 s
kills the worker (faulthandler) and compose restarts it.

Build tooling: one uv.lock for everything, lint tools included (`lint` group; ruff/ty pre-commit hooks are local `uv run
--frozen`). Images install only the release's wheels (`dev/build_dist.sh`: `uv build` + `uv export` ->
`pip --require-hashes`, then pip removed). uv and Python are pinned once in `.tool-versions` (uv 0.13.13, python 3.15; #425), which
Renovate may bump (#426). `bump-countdown-api.yml` is a near copy
of the same file in countdown-server (identical bar the path) and the-max-mix (no `uv lock`).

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
- 2026-12-05 Concurrency group on tests.yml: only 3/114 PR runs overlapped a superseded run, and minutes are free.

## Recent findings

- **tests-and-checks** (2026-12-15): no change needed. The 3.15 uv-cache regression is fixed by #440 (PR Tests 60-106 s,
  Lint 20-33 s since). Slow runs left are snapshot rebuilds (206-267 s) on Renovate uv.lock/uv bumps. uv bumps also
  miss the uv cache (`.tool-versions` in key), at most 42 s more because the snapshot rebuild runs in parallel;
  nobody waits (merged 29 min-2.5 h after opening). Failures 12-11..14 all real or deliberate. Render-queue fix
  39536634 still unproven. Issue: tests-and-checks report of 2026-12-15 (closed).
- **structure-and-build-tooling** (2026-12-05): layout and pins sound; `uv sync --frozen` 0 s median in CI. Every
  submodule bump PR needs a hand action (27 in 3 weeks; auto-merge enabled a median 0.5 min after opening). Fresh clone
  without submodule fails `uv sync` (reproduced); pyproject-runner and pyyaml unused. Bump workflow copied in 3 repos,
  3 hand ports, no drift. Issue: structure-and-build-tooling report of 2026-12-05.
- **runtime-and-observability** (2026-12-05): no change needed. Timeouts on every HTTP call, bounded retries with
  backoff, Redis loss retried, restarts by compose, metrics and dashboard exist; no incident PRs. Deploy's `--wait`
  sees containers "Up 1-2 s" only (run 47531837452). Gaps are push alerting (none estate-wide) and two overclaiming
  comments (runner.py:9, http_session.py:17). Issue: runtime-and-observability report of 2026-12-05 (closed).
- **releases-and-deployment** (2026-12-30): deploy is now GitOps (cluster PR + Argo CD); shared-host prune race and
  12-15 SSH promote failures gone with the Docker deploy. Tag -> prod PR merged median 9.7 min (6 promotes), release
  2.6 min, 0 failures. promote's dev gate passes when the dev PR opens: 5/6 promotes dispatched before it merged.
  Argo sync time unmeasurable from GitHub. Issue: releases-and-deployment report of 2026-12-30.
