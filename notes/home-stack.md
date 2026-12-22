# home-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Docker Compose stack (Home Assistant, Caddy via caddy-docker-proxy, Pocket ID, Tinyauth, Matrix, Beszel, ...) on
Nikolai's server. Merging to `main` deploys (`deploy.yml`, self-hosted). PR checks: `checks.yml` (caddy image build + module check, n8n image build + start with its workflows, embassy-watcher
test stage, compose render + Tinyauth/vars scripts, yamllint + actionlint), all on the nvor-labs org runner pool in
compose.yaml (`nvor-labs-nikolai-1..4`, label nikolai-server, ephemeral, host Docker socket, since #85/#88 12-13;
serves every nvor-labs repo; 0 hosted minutes); `dns.yml` (DNSControl check + preview, ubuntu-latest,
path-filtered to `dns/**`, `secrets-map.json`, itself). Global PR Status pattern in place; all-checks lists DNS and
Checks. Deploy = OpenBao OIDC secrets + `deploy.sh` (`compose up -d --build --remove-orphans`, own runner brought up
afterwards by a helper container); no registry, tags or releases here. Every `workflow_dispatch` Deploy is
github-dashboard's Release (v* tags only since its 2ea2c7f4, 12-05) via a fine-grained PAT owned by nvorkinn, so the
actor reads nvorkinn but nothing is manual; compose runs the dashboard's mutable `:main` with `pull_policy: always`.
Secrets from OpenBao since 2026-12-01 (was Vaultwarden). Renovate shared preset since 2026-12-04. `passport/`
(since #89, 2026-12-13): Kotlin/Gradle embassy slot watcher, compose service `embassy-watcher` built on deploy;
Dockerfile `test` stage runs its tests in checks.yml, so runners need no JDK.
Runtime: every service `unless-stopped`, no limits or logging options; only pocket-id has a healthcheck. The watcher
(5 min loop, OkHttp callTimeout 60 s/30 s, Xmx128m) alerts via Home Assistant on state changes only. No alert rules in
the repo; Beszel alert config lives in its DB. Host Docker config is in server-config (404 to the reviewer's token).

## Decisions

- 2026-11-07 Checks run self-hosted with buildx deliberately not set up (c15ae800, checks.yml comment): the default
  Docker driver keeps the xcaddy layers on the server, so Caddy rebuilds only when its Dockerfile changes. Replaced a
  GHA-cache attempt (443dd2de, d3ec3430).
- yamllint max 120 with `allow-non-breakable-inline-mappings`; the pinned `create-global-pr-status.yml` uses line
  (123 chars) carries `yamllint disable-line`.

## Rejected ideas

- 2026-12-11 pre-commit yamllint hook to catch line-length locally: 4 lint failures in ~40 PR runs, each fixed in
  1-8 min; adds local tooling the repo doesn't have. Re-raise if lint failures start costing PRs real time.
- 2026-12-11 path filter on the caddy job: ~13 s on a self-hosted runner, no hosted minutes, and the slow case
  (Dockerfile change) must run anyway.
- 2026-12-22 path filter on the n8n job: needs a changed-files gate the estate doesn't use; PRs merge minutes after
  checks finish. Re-raise if the steady-state n8n job exceeds ~1 min on PRs that don't touch n8n.
- 2026-12-12 `compose up --wait` over every service in deploy.sh: ephemeral runners exit after every job, so it can
  fail spuriously. Re-raised 12-14 in narrower form (wait only on services with a healthcheck) after the Pocket ID v3
  crash-loop deployed green.
- 2026-12-12 auto-retry of Deploy on Docker-daemon errors: 1 in 42 runs (below the estate's "more than once").

## Recent findings

- **runtime-and-observability** (2026-12-14): Pocket ID v2.19.3 -> v3.0.0 (#81, 12-12 03:31) crash-looped on a
  data-dir owner; Deploy 48925557371 green; two more green before #83 (08:51), hand-fix time unknown. Repro (compose 5.1.3):
  `up --wait --no-recreate` on a healthchecked crash-looper fails in ~4 s, on one without a healthcheck returns 0;
  0.6 s when healthy. Watcher design sound. See the runtime-and-observability issue.
- **structure-and-build-tooling** (2026-12-14): layout, README commands and secrets/settings all consistent, no dead
  files. 4 compose images tag-only (beszel, beszel-agent, whisper, piper) though renovate.json5 says digests; preset
  has no pinDigests. 4 workflow env pins no manager reads (DNSControl 5.7.2 vs 5.12.0). passport's Renovate detection
  unverified (Dashboard predates #89). See the structure-and-build-tooling issue.

- **tests-and-checks** (2026-12-22): n8n job (#97, 12-22) is now the Checks critical path: 93-99 s in its only 2 runs,
  both pulling a new base (Build 56-65 s = pull ~31-37 s + image unpack 22-25 s; Start 23-27 s); other jobs 9-17 s.
  Steady state with the base cached unmeasured: check it first next time. First n8n run failed on docker.n8n.io 429
  (switched to docker.io). embassy-watcher Test 94-106 s only when passport gradle files change. 5 jobs on 4 runners: one
  queues ~20 s, off the path. PRs merge 6+ min after opening, so nobody waits on checks. No change; issue filed closed.
- **releases-and-deployment** (2026-12-12): merge -> running ~1 min (push Deploy median ~48 s since OpenBao, 13-70 s,
  slow runs = Renovate image pulls); dashboard deploys 18-23 s (were 42-49 s with Vaultwarden). 1 failure in 21 d:
  Docker daemon unreachable (46167594648, 11-28), not rerun, dashboard release live 19 h later with the next push.
  README:96 and compose.yaml:309 still say dashboard pushes deploy (now tags only). Runner image bump (#81, 12-12)
  recreated server-config and media-stack runners mid-deploy; their runs unreadable, effect unknown. See the
  releases-and-deployment issue.
