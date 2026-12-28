# server-config

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Ansible (Mitogen, uv-managed) for Nikolai's servers. Private repo, moved to the nvor-labs org around 2026-12-13
(PR #57). PR checks: `test.yml` `lint` (ansible-lint) and `converge`, a matrix with and without Docker (#79; site.yml
applied twice to a privileged systemd container, idempotence + folder/Docker checks), on hosted `ubuntu-latest` since
2026-12-28 (#72), each job building `tests/Dockerfile` from scratch (Ubuntu 26.04, debs pre-downloaded, weekly `WEEK`
layer; ~420 MB image). nikolai-server now runs without Docker (`docker_enabled: false`). Global PR Status
pattern (all-checks waits for Test). Release: Nikolai publishes a GitHub release by hand (v1.N.0, generated notes) -> `release.yml` (hosted
ubuntu, OpenBao OIDC role bound to published releases, Tailscale OAuth from OpenBao) applies site.yml to nikolai-server
and media-server (Katrine's); an unreachable host fails the run but the other is still applied. Release does not wait
for Test; the hand publish is the de facto gate (no recorded decision). `ci.yml` still listed by the workflows API, file gone.
Pins: Python in `.python-version` (3.13, also in ansible.cfg's Mitogen path), uv in tests/Dockerfile's image tag and
`.tool-versions` (Release's setup-uv `version-file`). Renovate: shared preset v1.8.0 + weekly schedule + own lockFileMaintenance; deps
unconstrained in pyproject, uv.lock is the pin. `.yamllint.yml` is read by ansible-lint (tested). No local lint/test
commands in the README; `uv run ansible-lint` works on a fresh copy (5 s).
Runtime it sets on hosts: Docker daemon.json only on nikolai-server (live-restore, builder GC; no log options);
media-server's runner (ephemeral, `unless-stopped`, no healthcheck; deploy queue 1-3 s in 14 runs); media drive mounted
`nofail`. Host monitoring/alerting not in this repo (Beszel lives in home-stack).

## Decisions

- Test runs on GitHub-hosted runners, not nikolai-server's (7aa5a927: nothing else needed them, and they had root
  on the host through the Docker socket). Don't propose self-hosted again.

- Renovate leaves `.python-version` and the runner images to hand bumps (renovate.json5: untested Ansible on newer
  Python).
- Test image keeps .debs downloaded but not installed, so the playbook still installs from scratch (Dockerfile
  comment): the ~26 s of package installs in "Apply the playbook" is the test, not overhead.

## Rejected ideas

- 2026-12-17 weekly scheduled prebuild of the test image: not advised (one-off trigger). Re-checked 2026-12-28 on hosted
  runners: still not advised; a buildx GHA cache written from main gets most of the gain without a registry image.
- 2026-12-18 in-job retry for media-server UNREACHABLE: outages lasted up to ~25 min (11-14) and ~28 h (11-29/30), a 90 s retry bridges neither.
- 2026-12-18 Release step checking Test passed on the commit, and release on merge: 0/10 releases shipped untested code;
  merge->publish median ~20 min. Not advised (one-off logic; hand gate for Katrine's server, as in media-stack).

## Recent findings

- **tests-and-checks** (2026-12-28): since hosted runners (12-28), Test takes 143-178 s (16 runs; 58-76 s on
  self-hosted cache hits); every job rebuilds the image (69-97 s; export 42 s of it). Lint builds it only to run
  ansible-lint (3 s sync + 6 s lint via uv, locally); lint caused 4 of the last 5 failures. Nikolai merges 9-39 s
  after the check in 5 of 7 PRs. See the tests-and-checks issue.
- **releases-and-deployment** (2026-12-18): Release ~70 s since OpenBao (6 runs, playbook 34-69 s); merge->publish
  median ~20 min (16 merges; max 57.7 h, #49). 7 failed attempts, all media-server unreachable at fact gathering
  (external). Rollback untested: none in history. Outcome none (report filed closed).
- **runtime-and-observability** (2026-12-19): neither host caps container logs (no daemon log-opts; home-stack and
  media-stack set none per service; countdown/countdown-server set json-file 10m x3 per service). Docker 29 default
  measured as json-file with empty config. No log/disk incident yet; #37 was build cache (17 GB). See the
  runtime-and-observability issue.
- **structure-and-build-tooling** (2026-12-18): no Renovate activity since 12-13 00:44 (repo move); siblings got
  PRs Mon 12-14, the-max-mix (moved same day) also silent; 12-07's weekly window was missed too, before the move.
  tests/Dockerfile hardcodes `noble` repos on a 26.04 base since #22, so its Docker .debs never match (install 9-12 s).
  Release uv unpinned (latest), test image 0.13.10. See the structure-and-build-tooling issue.
