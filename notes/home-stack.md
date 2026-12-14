# home-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Docker Compose stack (Home Assistant, Caddy via caddy-docker-proxy, Pocket ID, Tinyauth, Matrix, Beszel, ...) on
Nikolai's server. Merging to `main` deploys (`deploy.yml`, self-hosted). PR checks: `checks.yml` (caddy image build +
module check, compose render + Tinyauth/vars scripts, yamllint + actionlint) on three self-hosted runners on the same
server (`home-stack-nikolai-1..3`, 0 hosted minutes; compose also defines server-config's 2 and media-stack's 1 runner); `dns.yml` (DNSControl check + preview, ubuntu-latest,
path-filtered to `dns/**`, `secrets-map.json`, itself). Global PR Status pattern in place; all-checks lists DNS and
Checks. Deploy = OpenBao OIDC secrets + `deploy.sh` (`compose up -d --build --remove-orphans`, own runner brought up
afterwards by a helper container); no registry, tags or releases here. Every `workflow_dispatch` Deploy is
github-dashboard's Release (v* tags only since its 2ea2c7f4, 12-05) via a fine-grained PAT owned by nvorkinn, so the
actor reads nvorkinn but nothing is manual; compose runs the dashboard's mutable `:main` with `pull_policy: always`.
Secrets from OpenBao since 2026-12-01 (was Vaultwarden). Renovate shared preset since 2026-12-04. `passport/`
(since #89, 2026-12-13): Kotlin/Gradle embassy slot watcher, compose service `embassy-watcher` built on deploy;
Dockerfile `test` stage runs its tests in checks.yml, so runners need no JDK.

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
- 2026-12-12 `compose up --wait` in deploy.sh: ephemeral runners exit after every job, so it can fail spuriously;
  no deploy left a broken container in 21 d. Re-raise if one does.
- 2026-12-12 auto-retry of Deploy on Docker-daemon errors: 1 in 42 runs (below the estate's "more than once").

## Recent findings

- **structure-and-build-tooling** (2026-12-14): layout, README commands and secrets/settings all consistent, no dead
  files. 4 compose images tag-only (beszel, beszel-agent, whisper, piper) though renovate.json5 says digests; preset
  has no pinDigests. 4 workflow env pins no manager reads (DNSControl 5.7.2 vs 5.12.0). passport's Renovate detection
  unverified (Dashboard predates #89). See the structure-and-build-tooling issue.

- **tests-and-checks** (2026-12-11): Checks 14-25 s per PR, 53-66 s when caddy's Dockerfile changes; DNS 8-9 s
  since OpenBao (was 32-40 s). Failures: 4 yamllint findings, 1 OpenBao role claim (#69, migration), 1 Docker daemon
  unreachable (rerun passed). One 330 s run (47236953687) where jobs completed minutes after their last step. No
  change advised; see the tests-and-checks issue (filed closed).
- **releases-and-deployment** (2026-12-12): merge -> running ~1 min (push Deploy median ~48 s since OpenBao, 13-70 s,
  slow runs = Renovate image pulls); dashboard deploys 18-23 s (were 42-49 s with Vaultwarden). 1 failure in 21 d:
  Docker daemon unreachable (46167594648, 11-28), not rerun, dashboard release live 19 h later with the next push.
  README:96 and compose.yaml:309 still say dashboard pushes deploy (now tags only). Runner image bump (#81, 12-12)
  recreated server-config and media-stack runners mid-deploy; their runs unreadable, effect unknown. See the
  releases-and-deployment issue.
