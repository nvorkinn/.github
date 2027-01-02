# countdown-api

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

The Redis store contract (`store.yaml`, `lua/`) for countdown, countdown-server, the-max-mix and countdown-esp32,
which vendor it as a submodule; every push to main dispatches a bump to each (`dispatch-submodule-bumps.yml`).
`generate.py` writes the committed `src/countdown_api` (pydantic models, TS types and client) and `cpp/countdown_api`
(openapi-generator, Java) and `go/countdownapi` (oapi-codegen, Go). Public repo, so runner minutes are free. Uses Global PR Status (all-checks lists Create
Global PR Status, CI, Regenerate). CI is one job `build` (~40-60 s): generated-code check, go mod tidy, tsc, node tests, Biome, Ruff,
pytest (one C++ compile in `test_cpp.py`), wheel build and import. Regenerate (PR, path-filtered on contract inputs)
pushes regenerated code to the PR branch with `COUNTDOWN_API_BUMP_TOKEN` so CI runs on it. Most contract PRs come from
Claude agents, which push store.yaml without regenerating. No releases or tags: a push to main is the release. It runs Pages (one
job, ~22 s, publishes the Scalar reference, read only via README; `deploy-pages` retried once after 15 s since
c2cffa20) and Dispatch submodule bumps (fine-grained PAT `COUNTDOWN_API_BUMP_TOKEN`, ~12 s) to the 4 consumers,
whose bump PRs open ~30 s later and Nikolai merges by enabling auto-merge (median 2-5 min). Rollback = revert on main.
Nothing runs from this repo: its runtime is the TS client `client.ts` (fetch, used by the-max-mix web), the enqueue
Lua script (run in countdown's/countdown-server's Redis) and the key TTLs, which bound every per-entity data key.

## Decisions

- 2026-11-23 C++ generation added to CI (797852f5): Java + openapi-generator + C++ tests; doubled the check from
  ~25-30 s to ~45-60 s together with the schema test below. Deliberate.

- Generated Python is linted with Ruff ALL like the rest (pyproject.toml comment); don't propose excluding it.

- 2026-12-07 nvorkinn/.github bumped to v1.10.0 by hand (#161) to save Renovate a PR.

## Rejected ideas

- 2027-01-02 (reviewer, not raised) Replacing openapi-typescript now: no measured cost yet; re-raise if the TS 5 check
  breaks, a the-max-mix bump PR needs a type fix, or an advisory hits it. npm `overrides` for its peer: one-off hack.

- 2027-01-02 (reviewer, not raised) Agents running generate.py before pushing, or CI skipping the check on
  contract PRs: saves ~50 s per contract push nobody waits on; needs Java+Go in agent sandboxes or diverging CI logic.

- 2026-12-09 pytest-xdist for the contract tests: locally 36 -> 23 s, against 36 -> 2 s from removing the quadratic
  schema check; not worth a dependency after that fix.

- 2026-12-10 Default timeout in the generated client's `request()`: timeouts are each caller's choice (the-max-mix
  passes `signal` where it matters), no hang ever recorded. Re-raise on a hung-call incident.

## Recent findings

- **runtime-and-observability** (2026-12-10): no change needed. Every growable per-entity key has a TTL; no-TTL keys
  scale with devices/subscriptions. client.ts:100 has no default timeout (callers pass `signal`; 5 of 10 checked
  the-max-mix callers don't), no retries, no logging; :104 JSON.parse throws on a malformed JSON error body. No
  incident PRs. Issue: runtime-and-observability report of 2026-12-10 (closed).

- **structure-and-build-tooling** (2027-01-02): 12-10 items all fixed (#178-#180). openapi-typescript 7.13.0
  deprecated on npm (maintenance mode, peer typescript ^5.x), so the typescript-major rule is permanent; CI checks with
  TS 5.9.3, the-max-mix with ~6.0.3, gap cost 0 in 26 bump PRs since 12-12. Node 26/Java 25 literals in ci+regenerate
  are Renovate-detected and bumped together. README omits `node --test`. Issue: structure-and-build-tooling report of
  2027-01-02.

- **releases-and-deployment** (2027-01-02): no change needed. Pages 34/34 in 21 days; the retry fired 4 times,
  all recovered. Dispatch 7/34 failed 12-13..12-15, all 403 on nvorkinn/the-max-mix after its transfer (the-max-mix
  ~45 h without a bump), fixed by 822b19c0. No reverts since 12-12. Issue: releases-and-deployment report of
  2027-01-02 (closed).

- **tests-and-checks** (2027-01-02): CI PR 17/55 failed in 21 days, 0 flakes: 13 generated-code check on agent
  commits before Regenerate's push (expected; Regenerate now pushes with the PAT, 063e7ff, and its commits get CI),
  2 Ruff E501 on Regenerate's own commits (openapi-codegen wraps a description for one indent, `ruff format` adds a
  level when the annotation line is too long), 2 real. Contract push to green via Regenerate 1.5-2.3 min. "Latest
  +34%" = Go cache misses on Renovate go.sum PRs (check step 23 s vs 4-9 s). Quadratic schema test fixed.
  Issue: tests-and-checks report of 2027-01-02.
