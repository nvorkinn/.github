# cloud-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Compose stack on the Oracle host: Caddy and OpenBao (auto-unseal through OCI Vault), the estate's secret store. `deploy.yml`
runs on every push to main (no path filter) over an SSH Docker context and force-recreates caddy and openbao each
time, because Compose misses inline-config changes. `openbao/` (mapping.tsv, roles.json, policies) is applied by hand
with `configure.sh`; no workflow reads it. `dns.yml` (DNSControl 5.7.2 from the GitHub release, unpinned by cache)
previews on PRs touching `dns/**` or itself and pushes from main. No Global PR Status, no other PR checks; branch
protection unreadable with the reviewer token (403). Renovate: shared preset only (Dashboard sees caddy, openbao, checkout, preset; not DNSCONTROL_VERSION). OpenBao
has a `bao status` healthcheck and Deploy `--wait`s on it (#46, 12-15); `backup.sh` (host crontab 03:17 UTC, scp'd by hand on each change per README; needs age + /opt/cloud-stack/oci-venv, unversioned) stops OpenBao nightly for the copy.
OpenBao consumers: countdown, countdown-server, home-stack, media-stack, the-max-mix. Caddy runs mutable `2.11-alpine`.

## Decisions

- Cloudflare token is a GitHub secret, not OpenBao: this repo runs OpenBao, so its DNS mustn't depend on it (dns.yml).

## Rejected ideas

- 2026-12-14 PR check for compose.yaml (`docker compose config`): the only Deploy failure in 38 runs (11-08, #5) was a
  bind mount over the SSH context, which config passes; fixed in 3 min by #6. Re-raise if a config-level fault reaches main.
- 2026-12-14 mapping.tsv/roles.json consistency check: fix-ups (#19, #20, #22) were role-binding semantics no lint sees.
- 2026-12-15 path filter on Deploy: 21/24 deploys changed nothing it uses, but each costs a ~4 s OpenBao restart and no
  estate failure coincided with one. Re-raise if a consumer's secrets fetch fails during a cloud-stack deploy.
- 2026-12-16 dropping `.env` from .gitignore: unreferenced since SOPS left (#23), but guards a local secrets file.
- 2026-12-14 caching the DNSControl binary: install step 1-5 s, 0 failures in 10 runs.
- 2026-12-17 OpenBao audit device: stdout audit fills json-file logs (host rotation unknown) and a blocked audit device
  stops requests; no incident needed one.

## Recent findings

- **runtime-and-observability** (2026-12-17): nothing reports a failed nightly backup or a post-backup unseal:
  output only to host `backup.log` (README:65), OpenBao absent -> silent skip exit 0 (backup.sh:26-34), unseal after
  `docker start` unchecked (:32); bucket expires at 30 d. `/v1/sys/health` public (200, 0.33 s). Consumer fetch has
  timeouts/retries; 1 consumer run in the 03:17 window since 12-01 (ok). No audit device, no telemetry. See the
  runtime-and-observability issue.
- **tests-and-checks** (2026-12-14): DNS is the only check, 6-12 s, 0 failures; PRs merge in a median 3.0 min (37 PRs).
  No change advised (issue filed closed). For releases: 21/37 PRs change nothing Deploy uses, yet each merge
  recreates OpenBao (see releases-and-deployment).
- **releases-and-deployment** (2026-12-15): merge -> running = Deploy, 24 runs/21 d, 0 failures, median 0.5 min; no build,
  no tags. OpenBao down ~4.2 s per deploy (Recreate -> Started, run 49170060882), job ends 2.5 s later unchecked.
  `bao status` healthcheck + `--wait` reproduced (sealed fails in ~15 s). Rollback = revert + push. See the
  releases-and-deployment issue.
- **structure-and-build-tooling** (2026-12-16): 14 files, no build. DNSControl 5.7.2 (11-01) invisible to Renovate,
  5.12.0 out; deploy.yml checkout `@v7` vs SHA everywhere else; caddy tag-only. README:29 enumerates roles (6/8
  roles.json PRs also edited README); host backup.sh copy vs #23 (Vaultwarden removal) unverified. See the
  structure-and-build-tooling issue.
