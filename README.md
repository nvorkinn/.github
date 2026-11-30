# .github

Shared by nvorkinn's repositories:

- `.github/workflows/`: reusable workflows (the Global PR Status checks).
- `actions/vaultwarden-secrets`: a composite action that fetches a deploy's secrets from Vaultwarden into `.env` files,
  from the repository's own secrets map. See its `action.yml` for the inputs. Items are named by their bare variable
  and told apart by collection, so a secret several projects use is one item in each project's collection.
- `reviewer/`: the estate reviewer, a nightly Claude Code agent that reviews one (repository, theme) cell at a time and
  files report issues. `config.yml` holds its settings (budget, models, schedule, scoring, enabled themes, where its
  state lives), `repos.yml` the repositories it covers, and `scripts/pick_target.py` picks the next cell from the state
  in `state.json` (`scripts/state.py`).
- `.claude/CLAUDE.md`: the global Claude Code instructions, used across these repositories. `~/.claude/CLAUDE.md` is a
  symlink to this file, so edits here apply globally.
