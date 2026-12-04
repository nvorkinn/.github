# media-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Docker Compose media server (private repo) for two servers. Since #63 (2026-12-01) `deploy.yml` deploys from a
self-hosted runner on each server (`.github/scripts/deploy.sh`): push to `main` deploys Nikolai's server, a `v*` tag
deploys Katrine's (`media-server`). Secrets come from OpenBao per `secrets-map.json` via the shared
`openbao-secrets` action; per-server values are in `settings/<server>.env`. Doco-CD was removed in #65. `homepage/`,
`decluttarr/`, `maintainerr/` are app config. Renovate groups image updates weekly. No PR checks: the only workflow is
the deploy (category release, 0 hosted minutes); `.github/actionlint.yaml` exists but no lint workflow.

## Decisions

- Merging to `main` deploys to Nikolai's server, which is the test server; Katrine's only moves when a tag is pushed
  (README, `deploy.yml` header). This is the repo's test gate instead of CI.
- Renovate groups minor/patch/digest updates into one weekly PR because each merge restarts services on every server
  (`renovate.json`).

## Rejected ideas

- PR check running `docker compose config` (2026-11-30, re-checked 2026-12-04): glue is now ~3 lines (dummy values
  for `secrets-map.json` names + `settings/<server>.env`, rc=0 both servers), but of 63 merged PRs only #29 had a
  fault it might have caught, none since. Re-raise only if broken deploys from static config errors recur.
- Estate lint workflow (actionlint + shellcheck) as a PR check (2026-12-04): the one deploy fault since the runner
  move (#63, `grep` exit 1 under pipefail inside a `bash -c` string, fixed by #64 84 s later) passes shellcheck
  0.11.0 (rc=0). Re-raise if workflow or script faults that linters flag reach `main`.

## Recent findings

- **tests-and-checks** (2026-12-04): still no PR checks; PRs mergeable at once (#63–#65 open-to-merge 2.6/0.75/0.6
  min). Deploy runs 13–15 s on push, 13–67 s on tags, self-hosted. One deploy failure (run 46702176876, #63), runtime
  only. No change advised; see the tests-and-checks issue.
