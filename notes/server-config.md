# server-config

Memory for the estate reviewer, not documentation. Keep it short; replace stale lines rather than adding.

## What's here and why

Ansible (Mitogen, uv-managed) for Nikolai's servers. Private repo, moved to the nvor-labs org around 2026-12-13
(PR #57). PR checks: `test.yml` `lint` (ansible-lint) and `converge` (site.yml applied twice to a privileged systemd
container, idempotence + folder/Docker checks), both on the self-hosted `nikolai-server` runners (2, from home-stack),
inside `tests/Dockerfile` built on the host's Docker (debs pre-downloaded, weekly `WEEK` layer). Global PR Status
pattern (all-checks waits for Test). Release: hand-published GitHub release -> `release.yml` applies site.yml over
Tailscale with OpenBao secrets.

## Decisions

- Test image keeps .debs downloaded but not installed, so the playbook still installs from scratch (Dockerfile
  comment): the ~26 s of package installs in "Apply the playbook" is the test, not overhead.

## Rejected ideas

- 2026-12-17 weekly scheduled prebuild of the test image: saves ~40 s on one PR a week (WEEK layer), adds a one-off
  trigger. Not advised.

## Recent findings

- **tests-and-checks** (2026-12-17): PR check median 1.4 min, converge is the path (playbook ~42 s, image build
  0-2 s or 13-70 s; 12/20 PR runs rebuilt or re-unpacked the image). Rulesets are unavailable (private repo, free
  org), so Global PR Status no longer gates merges: #59 merged 2 min before its check finished. See the
  tests-and-checks issue.
