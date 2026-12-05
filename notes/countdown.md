# countdown

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Python (uv workspace: `shared/`, `renderer/`, `providers/`) that draws frames for the e-paper screens into Redis;
`api/` is the countdown-api submodule (store contract), moved by `bump-countdown-api.yml` (branch
`chore/bump-countdown-api` reused for every bump PR). Public repo, so runner minutes are free.

CI: `tests.yml` on pull_request and push to main, 8 parallel jobs, no `needs:`, no concurrency group. Critical path
is `snapshots` (pixel goldens in the digest-pinned `dev/snapshots.Dockerfile`, image layers in GHA cache scope
`snapshots`), then `test` (Redis-backed). `renderer-image`/`providers-image` build the Dockerfiles, smoke-test, and run
a blocking Trivy scan (the only scan; release/promote don't scan). `lint.yml` (zizmor, hadolint, actionlint,
shellcheck) is tiny. Global PR Status pattern in place (all-checks waits for Tests, Lint, CodeQL, GHAS). Releases: tag made by
hand (`gh release create`, often seconds after a countdown-server release) -> `release.yml` builds per-arch images
(registry cache), tags by version, attests, deploys dev (~2.3 min). `promote.yml` (dispatch + `approve-prod`) deploys
prod by the same tag, no rebuild; rollback = promote an older tag. Deploys run from the runner over
`DOCKER_HOST=ssh://`, pull by tag. The dev host is shared with countdown-server's dev deploy, and both deploys prune
images at the end. Renovate (shared preset,
daily grouped PR) since 2026-12-04, replacing Dependabot.

Runtime (dev and prod hosts, beside countdown-server and its Redis, host networking): 15 provider containers, 2 render
workers (mem_limit 512m) and a ticker, all `unless-stopped`, json-file 10m x3, no health checks (as countdown-server's
own providers). Logs -> countdown-server's Fluent Bit -> VictoriaLogs; workers' OTLP metrics (last_success,
expired_panels, api.status, problem, queued) -> VictoriaMetrics, "Screens" dashboard in countdown-server. No alert rules
in any readable repo. Every HTTP call has a timeout; Redis loss is retried (workers back off 1-30 s); a render past 20 s
kills the worker (faulthandler) and compose restarts it.

Build tooling: one uv.lock for everything, lint tools included (`lint` group; ruff/ty pre-commit hooks are local `uv run
--frozen`). Images install only the release's wheels (`dev/build_dist.sh`: `uv build` + `uv export` ->
`pip --require-hashes`, then pip removed). uv itself floats in CI (setup-uv without `version:`), as in every estate
repo; Python 3.14 is set in ~8 places, by hand on purpose (renovate.json5). `bump-countdown-api.yml` is a near copy
of the same file in countdown-server (identical bar the path) and the-max-mix (no `uv lock`).

## Decisions

- Trivy blocks PRs on purpose: `.trivyignore` entries carry `exp:` so an accepted finding "fails CI again" when it
  expires; fixes go in the Dockerfiles (pip removed, `apt-get upgrade`) rather than ignores.
- Production is promoted by hand, when the owner chooses (promote.yml header): 4 promotes vs 39 releases in 21 days
  is the design, not a pipeline delay.
- Snapshot image python base is pinned by digest and kept out of Renovate: a new base can change the goldens' pixels.
- Images never install from an index, only the release's wheels (README "The store contract").

## Rejected ideas

- 2026-12-05 Trivy off the PR path onto a schedule: 8/19 PR failures in 21 days were new CVEs on bot PRs, but the owner
  fixed them in 26 min when present (longer waits were overnight/idle), the blocking is the recorded design, and
  release has no scan to take over the gate. Re-raise only if scan failures start costing active waiting time.
- 2026-12-05 Push alerting (vmalert rules on the pool's `problem`/`last_success` metrics): no recorded outage or
  incident PR, and the estate has no alerting tool (media-stack rejected one too). Re-raise if an outage is noticed late.
- 2026-12-05 Capping the render queue: the enqueue flag's TTL equals the tick (60 s), so jobs pile up only while no
  worker drains and the ticker runs; workers restart on their own and the script is countdown-api's contract.
- 2026-12-05 Concurrency group on tests.yml: only 3/114 PR runs overlapped a superseded run, and minutes are free.

## Recent findings

- **tests-and-checks** (2026-12-05): PR time-to-green ~1.3 min median, set by `snapshots`. Flaky
  `tests/test_render_queue.py` race (3 red runs incl. 1 on main; reproduced 6/40, 0/40 with the timestamp before
  enqueue). PR runs write the snapshot layer cache (mean 24.7 s on input-changing runs, 52/76 PRs run once). Issue:
  tests-and-checks report of 2026-12-05.
- **structure-and-build-tooling** (2026-12-05): layout and pins sound; `uv sync --frozen` 0 s median in CI. Every
  submodule bump PR needs a hand action (27 in 3 weeks; auto-merge enabled a median 0.5 min after opening). Fresh clone
  without submodule fails `uv sync` (reproduced); pyproject-runner and pyyaml unused. Bump workflow copied in 3 repos,
  3 hand ports, no drift. Issue: structure-and-build-tooling report of 2026-12-05.
- **runtime-and-observability** (2026-12-05): no change needed. Timeouts on every HTTP call, bounded retries with
  backoff, Redis loss retried, restarts by compose, metrics and dashboard exist; no incident PRs. Deploy's `--wait`
  sees containers "Up 1-2 s" only (run 47531837452). Gaps are push alerting (none estate-wide) and two overclaiming
  comments (runner.py:9, http_session.py:17). Issue: runtime-and-observability report of 2026-12-05 (closed).
- **releases-and-deployment** (2026-12-05): merge->release median 7 min (hand tags), release 2.3 min, promote 1.8 min
  + approval. 3 dev-deploy failures (2 here, 1 countdown-server) each at the moment the other repo's deploy pruned
  images on the shared dev host; countdown-server's `retry_lost_lease` exists but misses the ingest-error variant,
  countdown has none. OpenBao cut secrets 22-27 s -> 2-3 s. Issue: releases-and-deployment report of 2026-12-05.
