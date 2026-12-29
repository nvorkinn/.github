# media-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Media server config (private repo) for two servers. Since #78/#79 (2026-12-23) Nikolai's apps run on the k3s cluster:
root `kustomization.yaml` + `k3s/`, applied from `main` by Argo CD (cluster `apps/media.yaml`, automated prune and
selfHeal), so a push to main no longer runs any workflow here. Katrine's server (`media-server`) stays on Compose:
`deploy.yml` runs on `v*` tags only, from the self-hosted runner (`.github/scripts/deploy.sh`), secrets from OpenBao per
`secrets-map.json`. `homepage/`, `decluttarr/`, `maintainerr/` are shared app config (Compose bind mounts, k3s
configMapGenerator). Every image pinned by digest; Renovate (shared preset, weekly) reads `k3s/*.yaml` via a
`kubernetes` manager entry. `.gitignore` is an allowlist (`/*` plus `!` entries), unique in the estate; its original reason (app state in the checkout) lapsed 11-02. Since #86 (12-28) `ci.yml`
(PR only) runs `kubectl kustomize . | kubeconform` with the cluster's pins (cluster CI skips other repos' Applications). Runtime: Compose (Katrine) has `unless-stopped` everywhere, a healthcheck only on gluetun (maintainerr's from its image), log caps from
the daemon (server-config#65). k3s: readiness probes on all but flaresolverr/decluttarr, no liveness, memory requests
but no limits; pod logs reach VictoriaLogs via cluster's Fluent Bit; Maintainerr rules are a PostSync Job (backoffLimit 3).
No alerting in either repo (Argo health shows on Homepage's tile since #84).

## Decisions

- Merging to `main` reaches Nikolai's apps first (now via Argo CD), which is the test server; Katrine's only moves when
  a tag is pushed (README, `deploy.yml` header). This is the repo's test gate instead of CI.
- Renovate runs weekly (`before 6am on monday`), not the preset's daily, because each merge restarts services on every
  server. No repo-level group since #69.

## Rejected ideas

- PR check running `docker compose config` (2026-11-30, re-checked 2026-12-04; still no Compose fault 12-27): glue is now ~3 lines (dummy values
  for `secrets-map.json` names + `settings/<server>.env`, rc=0 both servers), but of 63 merged PRs only #29 had a
  fault it might have caught, none since. Re-raise only if broken deploys from static config errors recur.
- Estate lint workflow (actionlint + shellcheck) as a PR check (2026-12-04): the one deploy fault since the runner
  move (#63, `grep` exit 1 under pipefail inside a `bash -c` string, fixed by #64 84 s later) passes shellcheck
  0.11.0 (rc=0). Re-raise if workflow or script faults that linters flag reach `main`.
- `docker compose up --wait` in deploy.sh, as countdown-server does (2026-12-05): `maintainerr-config` is one-shot
  (`restart: "no"`) and `--wait` fails on any exited container (rc=1, reproduced with compose 5.1.3), so it needs
  per-service exclusion. No deploy has left an unhealthy container that we know of. Re-raise if one does.
- Monitoring/alerting service (Uptime Kuma, Gatus, ntfy) or autoheal sidecar (2026-12-05): no such tool in any readable
  estate repo and no recorded outage; Docker's `unless-stopped` covers crashes. Re-raise if an outage goes unnoticed.
- Alert on a deploy stuck in the queue (2026-12-29): the 12-27 runner outage was noticed (v2.18.0 cancelled by hand,
  server-config releases tried), so it falls under the monitoring rejection above. Re-raise if a tag sits unnoticed.
- Renovate customManager for ci.yml's KUBERNETES_VERSION/KUBECONFORM_IMAGE/CRDS_CATALOG_REF (2026-12-29): they are
  hand-copied from cluster's ci.yml and must track the real cluster; separate bumps per repo would drift. Re-raise if
  they fall out of step with cluster.
- Releasing to Katrine's server automatically after a green main deploy: the hand-made tag is the test gate (Decisions).

## Recent findings

- **runtime-and-observability** (2026-12-29): #70 done (#76 check, log caps). #76 caught v2.16.0 (run 50997585090):
  configure.py's direct Sonarr call refused 1.6 s after Sonarr started; Maintainerr kept running so its health wait gave
  no slack (v2.15.0 passed only because Maintainerr restarted too: 10.3 s). Hits Renovate PRs bumping sonarr/radarr
  without maintainerr (12-07, 12-21). k3s Job retries, unaffected. #83: qBittorrent DNS broken in the Gluetun pod up to
  4.4 d (12-23 to 12-27); no probe sees it, when it was noticed unknown. See the runtime-and-observability issue.
- **structure-and-build-tooling** (2026-12-29): 12-05 items fixed (#69 dropped the images group and the copied Caddy
  comment). No build path (CI 0.3 min, deploy 0.2 min). The allowlist .gitignore dates from a7625ec1, when compose
  mounted `./config/<app>` state inside the checkout; state moved to /srv/appdata in 3aa493d1 (11-02) and deploy.sh
  runs from a tar copy without .git, so the reason has lapsed (4 of the last 40 PRs edited it; #78 outage). busybox
  in k3s/nrk.yaml is tag-only (#79), Renovate won't add the digest. actionlint.yaml still names `nikolai-server`.
  Compose/k3s image pins duplicated but moved together by Renovate; no hand PR touched both since #78. See the
  structure-and-build-tooling issue.
- **tests-and-checks** (2026-12-27): #78 merged without `kustomization.yaml`/`k3s/` (allowlist .gitignore); Argo had
  no manifests 40.6 min (cluster#31 10:15:57 -> #79 10:56:32). `kubectl kustomize .` fails on #78's tree (rc=1), passes
  HEAD; pinned kubeconform (cluster's pins + CRDs catalog) 55/55 valid. cluster Lint job 14-23 s. Tag deploy v2.16.0
  failed on maintainerr-config connection refused, retagged same commit as v2.17.0 (green). See the tests-and-checks issue.
- **releases-and-deployment** (2026-12-29): Katrine's server stuck on v2.17.0 (12-22). v2.18.0 queued 2.5 h with no
  runner, cancelled; v2.19.0 (8 image bumps, first post-#78 deploy.yml/deploy.sh) queued 19.7 h at 00:14 12-29, so it
  hits GitHub's 24 h self-hosted queue limit. server-config Release failed 14 and 4 min after each tag (media-server
  likely down; cause unreadable). v2.16.0 failure was fixed by a new tag on the same commit, not a re-run. Argo CD
  polls media-stack main (no reconciliation override; webhooks unreadable). See the releases-and-deployment issue.
