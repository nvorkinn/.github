# media-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Docker Compose media server (private repo) for two servers. Since #63 (2026-12-01) `deploy.yml` deploys from a
self-hosted runner on each server (`.github/scripts/deploy.sh`): push to `main` deploys Nikolai's server, a `v*` tag
deploys Katrine's (`media-server`). Secrets come from OpenBao per `secrets-map.json` via the shared
`openbao-secrets` action; per-server values are in `settings/<server>.env`. Doco-CD was removed in #65. `homepage/`,
`decluttarr/`, `maintainerr/` are app config, bind-mounted from the per-commit deploy copy. No build and no local
tooling: every image is pinned by digest; `maintainerr/configure.py` is stdlib-only in a pinned python image. Renovate
extends the shared preset since #66. `.gitignore` is an allowlist (`/*` plus `!` entries), unique in the estate, left
from when the repo sat next to app state. No PR checks: the only workflow is the deploy (category release, 0 hosted
minutes); `.github/actionlint.yaml` exists but no lint workflow. Runtime: every long-running service `unless-stopped`; health checks
only on gluetun, gluetun-norway (compose) and maintainerr, nrk-fetcher (image). No logging options, limits or alerting
in the repo; host Docker settings live in server-config/home-stack (not readable by the reviewer's token).

## Decisions

- Merging to `main` deploys to Nikolai's server, which is the test server; Katrine's only moves when a tag is pushed
  (README, `deploy.yml` header). This is the repo's test gate instead of CI.
- Renovate runs weekly (`before 6am on monday`), not the preset's daily, because each merge restarts services on every
  server (`renovate.json`). #66 also kept a docker-compose minor/patch/digest group; see structure finding.

## Rejected ideas

- PR check running `docker compose config` (2026-11-30, re-checked 2026-12-04): glue is now ~3 lines (dummy values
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
- Releasing to Katrine's server automatically after a green main deploy: the hand-made tag is the test gate (Decisions).

## Recent findings

- **runtime-and-observability** (2026-12-05): restart policies fine; `maintainerr-config` (configure.py) is the one
  silent failure: deploy ends <1 s after it starts (5/5 runs), exit code and log unread; failed once before (#56).
  `docker compose wait` fails on an already-exited container (rc=1, compose 5.1.3); `docker logs -f` + `docker wait`
  work. No image prune (digest-pinned images aren't dangling) or log caps in repo; host side unknown. See the
  runtime-and-observability issue.
- **structure-and-build-tooling** (2026-12-05): no build path to speed up. The kept `media stack images` group splits
  the preset's single weekly PR in two (no other repo has a group rule; majors were merged 1–5 min after the routine
  PR). Caddy comment copied 8x in docker-compose.yml; homepage kubernetes/proxmox.yaml equal Homepage's skeleton.
  .gitignore allowlist judged not worth changing. See the structure-and-build-tooling issue.
- **tests-and-checks** (2026-12-04): still no PR checks; PRs mergeable at once (#63–#65 open-to-merge 2.6/0.75/0.6
  min). Deploy runs 13–15 s on push, 13–67 s on tags, self-hosted. One deploy failure (run 46702176876, #63), runtime
  only. No change advised; see the tests-and-checks issue.
- **releases-and-deployment** (2026-12-05): merge -> Nikolai's 12–15 s; tag by hand -> Katrine's 13 s (67 s when
  pulling 9 images). Merge-to-release median ~19 min over 10 releases, max 57.8 h (v2.12.0, no runtime change). Same
  commit and digests promoted, no builds. Every deploy recreates homepage, decluttarr, maintainerr-config (per-commit
  bind-mount dir). Dispatch rollback never run (0 dispatch runs). No change advised; see the releases-and-deployment issue.
