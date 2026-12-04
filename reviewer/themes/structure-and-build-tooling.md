How the repository is laid out and built: its directory structure, build and package tooling, dependency management,
local developer setup, and the configuration that holds them together. The question is what costs maintenance time
or makes a change harder than it needs to be, and where the repo diverges from the estate without a reason. CI
timings belong to tests-and-checks; use them here only as evidence (e.g. a dependency install that dominates a job).

## Survey first

1. Ask the `reader` for the layout: top-level directories and what each holds, the build entry points (Makefile,
   pyproject, package.json, Dockerfile, compose files, scripts), and how a developer runs, tests and lints locally.
2. List the tools and their versions (language runtime, package manager, linters, formatters, test runner) and where
   each version is pinned. Compare against the playbook and, when the playbook names a reference repo, against that
   repo. Divergence is a finding only if it costs something or has no recorded reason.
3. Look at the last weeks of history (`gh pr list --state merged`, `git log --stat` on the checkout) for friction:
   follow-up fix PRs, dependency bumps that needed hand edits, files that change together every time.

## What to check

- **Duplication**: the same setting, version or script in several places (a Python version in the Dockerfile, CI and
  pyproject; copied scripts between repos). Prefer one source of truth, or the estate's shared one.
- **Dependencies**: lock files present and used, Dependabot or Renovate configured and grouped like the rest of the
  estate, unused or duplicate dependencies (verify by grepping imports, not by name).
- **Dead weight**: files, scripts, config and docs nothing references any more. Verify each with a search before
  calling it dead; deleting it is an improvement.
- **Build reproducibility**: unpinned base images or tools, builds that depend on the runner's preinstalled software,
  steps that only work on one OS.
- **Local setup**: whether the README's run and test instructions match what the build actually does. Check the
  commands, not the prose.
- **Configuration sprawl**: settings split across many files or formats where one would do, or tool config that the
  tool no longer reads.

For each, say what the evidence shows and what fixing it would save. If an item doesn't apply, skip it; don't list
it.
