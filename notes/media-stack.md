# media-stack

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Docker Compose media server (private repo) for two servers, deployed by Doco-CD polling the repo every 5 minutes.
Nikolai's server deploys `main` (`docker-compose.yml` + `docker-compose.nikolai.yml`); Katrine's deploys a tag named in
`doco-cd/compose.katrine.yaml`. Per-server values and Vaultwarden secrets come from `.doco-cd.*.yml`. `homepage/`,
`decluttarr/`, `maintainerr/` (rules.json + configure.py, applied at deploy) are app config. Renovate groups image
updates weekly. No GitHub Actions: no `.github/` directory, 0 workflows and 0 runs ever (checked 2026-11-30).

## Decisions

- Merging to `main` deploys to Nikolai's server, which is the test server; Katrine's only moves when a tag is named
  (README "Release to Katrine's server"). This is the repo's test gate instead of CI.
- Renovate groups minor/patch/digest updates into one weekly PR because each merge restarts services on every server
  (`renovate.json`).

## Rejected ideas

- 2026-11-30 PR check running `docker compose config`: needs every `${VAR:?}` and secret supplied from `.doco-cd.*.yml`
  by repo-specific glue, and of 60 merged PRs only #29 (fixed 7 min later by #30) had a fault it might have caught.
  Re-raise only if broken deploys from static config errors recur.

## Recent findings

- **tests-and-checks** (2026-11-30): no CI; PRs are mergeable at once (open-to-merge median 1.0 min, n=50 own PRs;
  62.7 min, n=10 Renovate, waiting on manual merge). Follow-up fixes in history were runtime faults a static check
  wouldn't catch. No change advised; see the tests-and-checks issue.
