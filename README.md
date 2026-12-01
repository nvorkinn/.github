# .github

Shared by nvorkinn's repositories:

- `.github/workflows/`: reusable workflows (the Global PR Status checks).
- `actions/vaultwarden-secrets`: a composite action that fetches a deploy's secrets from Vaultwarden into `.env` files,
  from the repository's own secrets map. See its `action.yml` for the inputs. Items are named by their bare variable
  and told apart by collection, so a secret several projects use is one item in each project's collection. Being
  replaced by `actions/openbao-secrets`; it stays until every repository has moved.
- `actions/openbao-secrets`: its OpenBao counterpart, with the same outputs and behaviour, so a repository swaps one step
  for the other. The job logs in to OpenBao (`openbao.vorkinn.org`) with its GitHub OIDC token as a JWT role, so it
  needs `permissions: id-token: write` and no secrets in GitHub. The map names each value as `<path>#<key>` of the KV
  v2 mount `secret/`. Needs only curl and jq. See its `action.yml` for the inputs;
  `tests/test-fetch-secrets.sh` tests it against a local mock (the OpenBao secrets tests workflow).
- `reviewer/`: the estate reviewer, a nightly Claude Code agent that reviews one (repository, theme) cell at a time and
  files report issues. `config.yml` holds its settings (budget, models, schedule, scoring, enabled themes, where its
  state lives), `repos.yml` the repositories it covers, and `scripts/pick_target.py` picks the next cell from the state
  in `state.json` (`scripts/state.py`). `.github/workflows/review.yml` runs it nightly: it collects CI timings, then
  `review-cell.yml` reviews cells with the Claude Code Action while the budget lasts, filing one issue per cell on the
  target repository. Its state, notes and playbook live on the `reviewer-state` branch, started from `reviewer/seed/`.
  Needs the secrets `APP_ID` and `PRIVATE_KEY` (a GitHub App installed on the reviewed repositories, with read access
  to code and Actions and write access to issues) and `CLAUDE_CODE_OAUTH_TOKEN`.
- `.claude/CLAUDE.md`: the global Claude Code instructions, used across these repositories. `~/.claude/CLAUDE.md` is a
  symlink to this file, so edits here apply globally.
