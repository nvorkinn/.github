# openapi-codegen

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Python (>=3.14, uv, uv_build) generator for Pydantic models, requests clients and Flask blueprints from OpenAPI 3.x.
No runtime deps; PyYAML optional. `ci.yml` on PR and push: `test` matrix 3.14/3.15 (uv sync, ruff check, ruff
format, pytest) and `wheel` (builds the wheel and generates from it in a clean venv). All in ~25 s. CodeQL is GitHub
default setup (runs on PRs, ~48 s). Global PR Status pattern in place (all-checks waits for Create Global PR Status,
CI, CodeQL, GHAS; approves). `release.yml` on `v*` tags. Mostly Renovate PRs; merges are human-paced (minutes to hours).

## Decisions

## Rejected ideas

- 2026-12-10 Shortening the PR check: Global PR Status settles ~51 s after a push (CodeQL-bound) while PRs merge 2 min
  to 13 h after opening; nobody waits on it. Re-raise if PR volume or check time grows.

## Recent findings

- **tests-and-checks** (2026-12-10): no change needed. test (3.15) builds PyYAML 6.0.3 from source every run (7-15 s)
  because all CI jobs share one setup-uv key (runner Python 3.14.4) that never re-saves; off the critical path.
  Report filed closed.
