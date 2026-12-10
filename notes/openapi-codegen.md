# openapi-codegen

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Python (>=3.14, uv, uv_build) generator for Pydantic models, requests clients and Flask blueprints from OpenAPI 3.x.
No runtime deps; PyYAML optional. `ci.yml` on PR and push: `test` matrix 3.14/3.15 (uv sync, ruff check, ruff
format, pytest) and `wheel` (builds the wheel and generates from it in a clean venv). All in ~25 s. Ruff pinned exactly (`ruff==0.17.6`) because the
README's lint guarantee for generated code names that version; ruff.toml holds its config. No .tool-versions: setup-uv
takes the latest uv. CodeQL is GitHub
default setup (runs on PRs, ~48 s). Global PR Status pattern in place (all-checks waits for Create Global PR Status,
CI, CodeQL, GHAS; approves). `release.yml` on hand-pushed `v*` tags (or dispatch): verify tag on main, build with
the version stamped from the tag, try the wheel, attach wheel/sdist/SHA256SUMS (no clobber). Consumers (countdown-api,
countdown via its lock) take the git tag, not the wheel, since countdown-api #112 (11-21, Dependabot couldn't fetch
release files); Renovate bumps the tag there. countdown-api generates only the models (`only=["models"]`,
generate.py:250), so the client and blueprint runtimes (runtime/*_base.py) run nowhere in the estate. Mostly Renovate PRs; merges are human-paced (minutes to hours).

## Decisions

- Release timing is the owner's: hand tags, as everywhere in the estate. Tooling-only releases (v2.3.0, v2.4.0) cost
  one auto-merged countdown-api bump each.

## Rejected ideas

- 2026-12-10 Shortening the PR check: Global PR Status settles ~51 s after a push (CodeQL-bound) while PRs merge 2 min
  to 13 h after opening; nobody waits on it. Re-raise if PR volume or check time grows.

## Recent findings

- **tests-and-checks** (2026-12-10): no change needed. test (3.15) builds PyYAML 6.0.3 from source every run (7-15 s)
  because all CI jobs share one setup-uv key (runner Python 3.14.4) that never re-saves; off the critical path.
  Report filed closed.
- **releases-and-deployment** (2026-12-10): no change needed. 8/8 release runs green first try (23-58 s). Renovate
  took v2.4.0 into countdown-api 23 min after release. Release assets unused since 11-21 (1-3 downloads each); the
  release.yml header still gives "depend on a released file" as the reason. Report filed closed.
- **structure-and-build-tooling** (2026-12-10): pre-commit's remote ruff hook is v0.17.0 (never bumped; Renovate's
  pre-commit manager is off) vs 0.17.6 in uv.lock, no lint difference on HEAD yet; the three uv siblings use local
  `uv run --frozen` hooks and .tool-versions. README Install still recommends the release wheel over the git tag that
  every consumer uses, and names pi-dashboard/auth-broker (renamed). Issue filed.
- **runtime-and-observability** (2026-12-10): no change needed. Library; nothing deployed or scheduled. The client
  runtime defaults to a 30 s timeout with no retries; the blueprint runtime catches only ApiHTTPError and logs once
  (key names only). Neither is used by any estate repo (tree check of all 9), and no incident issues or PRs. Revisit if
  a repo starts generating clients or blueprints. Report filed closed.
