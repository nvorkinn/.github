# countdown-server

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

The broker (Python, gunicorn, uv; `vendor/countdown-api` is the contract submodule, bumped by
`bump-countdown-api.yml` on one reused branch `chore/bump-countdown-api`, which relocks uv.lock since 7335ca33,
2026-12-05) plus infra images (caddy arm64-only, fluent-bit, victoria-metrics/logs, sqlite-web). Public repo, so
runner minutes are free.

CI: `tests.yml` on PR and push to main: `test` in 3 pytest-shard shards (Redis via docker, Codecov), `ty` (+deptry),
`image` matrix x5 (buildx with GHA cache scope `image-<name>`, Trivy blocking, config checks; broker also starts its
services). Critical path is `test image (broker)` (~75 s, leads the slowest shard by a median ~15 s). The broker build
fetches geodata (dbip, places, zctas, mta, LA Metro from gitlab.com) in per-file stages keyed on server ETags.
`lint.yml` = pre-commit (Biome via npm ci). CodeQL on push and weekly only. Claude Code Review on PRs (skips
Renovate). Cloudflare plans on PRs touching infra/cloudflare. Global PR Status in place (all-checks waits for Tests,
Cloudflare, Lint, Claude Code Review, GHAS). Concurrency cancels superseded PR runs. Release uses registry cache,
not GHA.

## Decisions

- Trivy blocks PRs; `.trivyignore` entries carry an expiry (tests.yml comment), as in countdown.
- Bump PRs stay red until the server serves what the new contract adds (contract tests); that is the check working.

## Rejected ideas

## Recent findings

- **tests-and-checks** (2026-12-05): PR time-to-green ~1.4 min, set by the broker image job. 93 PR failures in 21
  days are real (bump contract/lockfile, new CVEs, dev work); flakes: clips test (fixed d5c23b1f), one 429 from
  gitlab.com in the LA Metro fetch (no retry). PR runs write buildx cache (broker export median 4 s; cache 10.86 GB,
  PR refs 5.64 GB). Issue: tests-and-checks report of 2026-12-05.
