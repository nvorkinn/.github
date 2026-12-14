# cloud-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Compose stack on the Oracle host: Caddy and OpenBao (auto-unseal through OCI Vault), the estate's secret store. `deploy.yml`
runs on every push to main (no path filter) over an SSH Docker context and force-recreates caddy and openbao each
time, because Compose misses inline-config changes. `openbao/` (mapping.tsv, roles.json, policies) is applied by hand
with `configure.sh`; no workflow reads it. `dns.yml` (DNSControl 5.7.2 from the GitHub release, unpinned by cache)
previews on PRs touching `dns/**` or itself and pushes from main. No Global PR Status, no other PR checks; branch
protection unreadable with the reviewer token (403). Renovate: shared preset only.

## Decisions

- Cloudflare token is a GitHub secret, not OpenBao: this repo runs OpenBao, so its DNS mustn't depend on it (dns.yml).

## Rejected ideas

- 2026-12-14 PR check for compose.yaml (`docker compose config`): the only Deploy failure in 38 runs (11-08, #5) was a
  bind mount over the SSH context, which config passes; fixed in 3 min by #6. Re-raise if a config-level fault reaches main.
- 2026-12-14 mapping.tsv/roles.json consistency check: fix-ups (#19, #20, #22) were role-binding semantics no lint sees.
- 2026-12-14 caching the DNSControl binary: install step 1-5 s, 0 failures in 10 runs.

## Recent findings

- **tests-and-checks** (2026-12-14): DNS is the only check, 6-12 s, 0 failures; PRs merge in a median 3.0 min (37 PRs).
  No change advised (issue filed closed). For releases: 21/37 PRs change nothing Deploy uses, yet each merge
  recreates OpenBao (no observed failures elsewhere; unmeasured).
