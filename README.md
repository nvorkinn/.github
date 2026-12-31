# .github

Shared by nvorkinn's repositories:

- `.github/workflows/`: reusable workflows: the Global PR Status checks, and `accept-screenshots.yml`, which commits the
  screenshots a pull request's tests drew as its new goldens when someone adds the `accept-screenshots` label,
  without running CI again. Its header says what the calling repository's test job has to upload.
- `actions/openbao-secrets`: a composite action that fetches a deploy's secrets from OpenBao into `.env` files, from the
  repository's own secrets map. The job logs in to OpenBao (`openbao.vorkinn.org`) with its GitHub OIDC token as a JWT
  role, so it needs `permissions: id-token: write` and no secrets in GitHub. The map names each value as `<path>#<key>`
  of the KV v2 mount `secret/`. Needs only curl and jq. See its `action.yml` for the inputs;
  `tests/test-fetch-secrets.sh` tests it against a local mock (the OpenBao secrets tests workflow).
- `reviewer/`: the estate reviewer, a nightly Claude Code agent that reviews one (repository, theme) cell at a time and
  files report issues. `config.yml` holds its settings (budget, models, schedule, scoring, enabled themes, where its
  state lives), `repos.yml` the repositories it covers, and `scripts/pick_target.py` picks the next cell from the state
  in `state.json` (`scripts/state.py`). `.github/workflows/review.yml` runs it nightly: it collects CI timings, then
  `review-cell.yml` reviews cells with the Claude Code Action while the budget lasts, filing one issue per cell on the
  target repository. Its state, notes and playbook live on the `reviewer-state` branch, started from `reviewer/seed/`.
  Needs a GitHub App installed on the reviewed repositories, with read access to code, Actions and pull requests and
  write access to issues: its Client ID in the variable `APP_CLIENT_ID` and its private key in the secret
  `PRIVATE_KEY`. An app token covers one owner, so both workflows mint one per owner in `repos.yml` (nvorkinn and
  nvor-labs) and the scripts use each repository's owner's token (`scripts/tokens.py`); a new owner needs its own
  token step in both. Also needs the secret `CLAUDE_CODE_OAUTH_TOKEN`.
- `default.json`: the shared Renovate preset. Each repository's Renovate config extends it, pinned to a release, with
  `"extends": ["github>nvorkinn/.github#vX.Y.Z"]`, and adds only what is its own (a different schedule, versions that
  move by hand). It sets one daily `chore(deps): update dependencies` PR per repository, plus a weekly `Lock file
  maintenance` PR (Monday before 4am) for Python projects (the `pep621` manager only), which runs `uv lock --upgrade`
  because their `pyproject.toml` lists dependencies without versions. Everything else is Renovate's default. Renovate
  bumps the `#vX.Y.Z` when a new release comes out (its `renovate-config-presets` manager, which handles `github>`
  presets but not `local>`).
- Using anything here from another repository: refer to a release, never `main`. Workflows and the action are pinned
  to the release's commit SHA with the tag as a comment (`@<sha> # vX.Y.Z`), the Renovate preset to the tag. Renovate
  proposes the next release in each repository.
- Linting: `.github/workflows/lint.yml` runs actionlint, zizmor (pedantic), shellcheck, shfmt, ruff and yamllint on
  every pull request, at versions pinned in `.github/lint-requirements.txt`; the workflow's header has the commands to
  run them locally. Actions are pinned to commit SHAs, and every workflow starts from `permissions: {}`.
- `.claude/CLAUDE.md`: the global Claude Code instructions, used across these repositories. `~/.claude/CLAUDE.md` is a
  symlink to this file, so edits here apply globally.
- `iterm2/`: iTerm2's settings. On a new Mac, turn on "Load settings from a custom folder or URL" (Settings, General,
  Settings) and choose this folder. The profile's font is `brew install --cask font-meslo-lg-nerd-font`. This repository
  is public, so check the file for secrets before committing a change.
