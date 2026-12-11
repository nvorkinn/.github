# home-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Docker Compose stack (Home Assistant, Caddy via caddy-docker-proxy, Pocket ID, Tinyauth, Matrix, Beszel, ...) on
Nikolai's server. Merging to `main` deploys (`deploy.yml`, self-hosted). PR checks: `checks.yml` (caddy image build +
module check, compose render + Tinyauth/vars scripts, yamllint + actionlint) on three self-hosted runners on the same
server (`home-stack-nikolai-1..3`, 0 hosted minutes); `dns.yml` (DNSControl check + preview, ubuntu-latest,
path-filtered to `dns/**`, `secrets-map.json`, itself). Global PR Status pattern in place; all-checks lists DNS and
Checks. Secrets from OpenBao since 2026-12-01 (was Vaultwarden). Renovate shared preset since 2026-12-04.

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

## Recent findings

- **tests-and-checks** (2026-12-11): Checks 14-25 s per PR, 53-66 s when caddy's Dockerfile changes; DNS 8-9 s
  since OpenBao (was 32-40 s). Failures: 4 yamllint findings, 1 OpenBao role claim (#69, migration), 1 Docker daemon
  unreachable (rerun passed). One 330 s run (47236953687) where jobs completed minutes after their last step. No
  change advised; see the tests-and-checks issue (filed closed).
