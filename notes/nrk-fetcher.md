# nrk-fetcher

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Private Python (uv) app: subscribes to NRK TV programmes, downloads with yt-dlp, files them for Jellyfin; FastAPI web
UI. Runs as one Docker image (uv build stage + python slim with Debian ffmpeg). CI: Tests (ruff `check`, `test` pytest
against the fake service, `image` builds and starts the image on the fake service), Lint (zizmor, actionlint,
hadolint), Global PR Status required by the repo ruleset (approve: true). Release on `v*` tags / dispatch builds, smoke-tests and
pushes the image with buildx (no GHA cache) and writes the digest into the GitHub Release; nothing deploys from here:
media-stack pins tag+digest and Renovate there proposes bumps. Releases are made by hand in the GitHub UI (the
dispatch button was used once, v0.1.2). GHCR keeps every released version (rollback = re-pin in media-stack). Low cadence: 20 PRs ever, 3 in 2026-12-01..21, none after 12-05.

## Decisions

## Rejected ideas

- 2026-12-21 buildx GHA cache for the `image` job: Build is 42-56 s, of which ffmpeg apt 19.5 s and image export
  ~15 s (export stays with a cache); caches are evicted after 7 idle days and the repo goes weeks without a PR
  (`actions/caches` empty on 12-21); PRs merge minutes to hours after the ~1 min check. Re-raise only if PR cadence
  becomes weekly or more and someone waits on the check.

## Recent findings

One entry per theme, replaced on each review of it.

- **tests-and-checks** (2026-12-21): Tests `image` job is the path (median 62.5 s on 8 PR runs; Global PR Status
  67-156 s); 0 failures, 0 reruns; no change needed (issue filed closed).
- **releases-and-deployment** (2026-12-21): Release 6/6 green, median 104 s (93-113, 3 runs), Build 39-58 s +
  push 15-19 s; merge-to-release 19 min / 8.5 h / 5 d; nothing unreleased. media-stack now 404 to the reviewer token,
  so the downstream (Renovate weekly) leg is unmeasured. No change needed (issue filed closed).
