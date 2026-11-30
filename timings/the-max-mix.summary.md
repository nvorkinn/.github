# CI timings: nvorkinn/the-max-mix

Collected 2026-11-30T11:33:47Z from 15966 runs; default branch `main`. Durations in minutes, wall clock. "Latest" is the median of the last 3 successful runs against the median of the other successful runs in 14 days.

## Workflows

| Workflow | Path | Category | Event | Runs | Failed | Skipped/cancelled | Median | p90 | Latest |
|---|---|---|---|---|---|---|---|---|---|
| All checks | `.github/workflows/all-checks.yml` | ci | workflow_run | 6712 | 2 | 1618 | 0.1 | 0.2 | +12% |
| pages build and deployment | `dynamic/pages/pages-build-deployment` | other | dynamic | 1271 | 0 | 140 | 0.5 | 0.6 | +0% |
| Create Global PR Status | `.github/workflows/create-global-pr-status.yml` | ci | pull_request | 1153 | 0 | 2 | 0.1 | 0.2 | +14% |
| Lint | `.github/workflows/lint.yml` | ci | pull_request | 1138 | 284 | 2 | 1.4 | 1.8 | -52% |
| Tests | `.github/workflows/tests.yml` | ci | pull_request | 1138 | 371 | 2 | 1.4 | 1.9 | -23% |
| CodeQL | `.github/workflows/codeql.yml` | ci | pull_request | 1138 | 0 | 2 | 1.1 | 1.4 | +24% |
| E2E reports and screenshots | `.github/workflows/e2e-publish.yml` | ci | workflow_run | 501 | 2 | 5 | 0.5 | 0.7 | -6% |
| PR screenshots cleanup | `.github/workflows/pr-screenshots-cleanup.yml` | ci | pull_request | 456 | 0 | 2 | 0.1 | 0.2 | +22% |
| Tests | `.github/workflows/tests.yml` | ci | push | 433 | 27 | 0 | 1.2 | 1.5 | -8% |
| CodeQL | `.github/workflows/codeql.yml` | ci | push | 433 | 0 | 0 | 1.7 | 2.1 | -15% |
| Lint | `.github/workflows/lint.yml` | ci | push | 433 | 4 | 0 | 1.4 | 1.8 | -9% |
| Ansible | `.github/workflows/ansible.yml` | ci | pull_request | 270 | 10 | 2 | 2.3 | 3.0 | -35% |
| Image bundle | `.github/workflows/image.yml` | release | pull_request | 238 | 1 | 46 | 0.2 | 4.3 | -25% |
| Release | `.github/workflows/release.yml` | release | push | 155 | 2 | 0 | 1.3 | 3.8 | +588% (regression) |
| Image bundle | `.github/workflows/image.yml` | release | delete | 107 | 0 | 0 | 0.1 | 0.2 | +71% |
| Ansible | `.github/workflows/ansible.yml` | ci | push | 105 | 0 | 0 | 2.5 | 2.9 | -43% |
| Image bundle | `.github/workflows/image.yml` | release | push | 93 | 0 | 28 | 4.1 | 5.2 | -18% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | repository_dispatch | 30 | 0 | 0 | 0.2 | 0.3 | +14% |
| Bump countdown-api | `.github/workflows/bump-countdown-api.yml` | ci | push | 18 | 0 | 0 | 0.2 | 0.3 | +0% |
| Flash image | `.github/workflows/flash-image.yml` | release | workflow_dispatch | 9 | 1 | 0 | 3.5 | 4.7 | +71% (regression) |
| E2E | `.github/workflows/e2e.yml` | other | workflow_dispatch | 8 | 4 | 0 | 1.4 | 1.6 | too few runs |
| Image bundle | `.github/workflows/image.yml` | release | workflow_dispatch | 7 | 0 | 1 | 4.3 | 4.5 | too few runs |
| Flash image | `.github/workflows/flash-image.yml` | release | pull_request | 6 | 2 | 2 | 2.3 | 3.6 | too few runs |
| Audit | `.github/workflows/audit.yml` | other | schedule | 3 | 3 | 0 | - | - | - |
| CodeQL | `.github/workflows/codeql.yml` | ci | schedule | 3 | 0 | 0 | 1.7 | 1.8 | too few runs |
| Flash image | `.github/workflows/flash-image.yml` | release | push | 3 | 0 | 0 | 5.8 | 6.3 | too few runs |
| Flutter proof | `.github/workflows/flutter-proof.yml` | other | push | 3 | 0 | 0 | 1.5 | 1.6 | too few runs |
| github_actions in /. - Update #1691074964 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.1 | 1.1 | too few runs |
| npm_and_yarn in /. - Update #1691074945 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.7 | 2.7 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1691075677 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| uv in /ansible - Update #1691075891 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| npm_and_yarn in /. - Update #1693509926 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| github_actions in /. - Update #1693509945 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.1 | 1.1 | too few runs |
| npm_and_yarn in / for lucide-react, @playwright/test, @tailwindcss/postcss, cspell, tailwindcss, vite - Update #1693510040 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.2 | 2.2 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1693510403 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| uv in /ansible - Update #1693510476 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| npm_and_yarn in / for lucide-react, @playwright/test, @tailwindcss/postcss, cspell, eslint-plugin-import-x, knip, tailwindcss, vite - Update #1694696129 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.3 | 2.3 | too few runs |
| npm_and_yarn in /. - Update #1696528442 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| github_actions in /. - Update #1696528441 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.0 | 1.0 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1696528819 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| uv in /ansible - Update #1696528926 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| npm_and_yarn in /. - Update #1698952697 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.2 | 2.2 | too few runs |
| github_actions in /. - Update #1698952700 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.2 | 1.2 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1698953270 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| uv in /ansible - Update #1698953631 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.0 | 1.0 | too few runs |
| npm_and_yarn in /. - Update #1702568297 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.1 | 2.1 | too few runs |
| github_actions in /. - Update #1702568309 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.6 | 1.6 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1702568777 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| uv in /ansible - Update #1702569030 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| github_actions in /. - Update #1704949166 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.2 | 1.2 | too few runs |
| submodules in /. - Update #1704949170 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.5 | 0.5 | too few runs |
| npm_and_yarn in /. - Update #1704949157 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.3 | 2.3 | too few runs |
| uv in /ansible - Update #1704949165 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.1 | 1.1 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1704949161 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.0 | 1.0 | too few runs |
| github_actions in /. - Update #1709755000 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| npm_and_yarn in /. - Update #1709755027 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.3 | 2.3 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1709755952 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| uv in /ansible - Update #1709756184 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| submodules in /. - Update #1709757390 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| npm_and_yarn in /. - Update #1712607346 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.7 | 1.7 | too few runs |
| github_actions in /. - Update #1712607348 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.2 | 1.2 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1712607794 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| uv in /ansible - Update #1712607886 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| submodules in /. - Update #1712608348 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| github_actions in /. - Update #1714908895 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| npm_and_yarn in /. - Update #1714908890 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.9 | 1.9 | too few runs |
| uv in /ansible - Update #1714909394 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1714909278 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| submodules in /. - Update #1714909829 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| npm_and_yarn in /. - Update #1717028795 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.0 | 2.0 | too few runs |
| github_actions in /. - Update #1717028792 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.3 | 1.3 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1717029265 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| uv in /ansible - Update #1717029482 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| submodules in /. - Update #1717029997 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.5 | 0.5 | too few runs |
| github_actions in /. - Update #1719386428 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| npm_and_yarn in /. - Update #1719386508 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.2 | 2.2 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1719386724 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| uv in /ansible - Update #1719386924 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| submodules in /. - Update #1719387301 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.5 | 0.5 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1720656318 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| github_actions in /. - Update #1720656321 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| uv in /ansible - Update #1720656319 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| npm_and_yarn in /. - Update #1720656316 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.2 | 2.2 | too few runs |
| npm_and_yarn in /. - Update #1720662122 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.3 | 1.3 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1720662124 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| github_actions in /. - Update #1720662129 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.2 | 1.2 | too few runs |
| uv in /ansible - Update #1720662126 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| Flash image | `.github/workflows/flash-image.yml` | release | schedule | 1 | 0 | 0 | 0.2 | 0.2 | too few runs |
| github_actions in /. - Update #1725219513 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| uv in /ansible - Update #1725219503 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| npm_and_yarn in /ansible/roles/kiosk/files/kiosk-audio - Update #1725219504 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| npm_and_yarn in /. - Update #1725219500 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 2.5 | 2.5 | too few runs |
| Kiosk shell | `.github/workflows/kiosk-shell.yml` | other | push | 1 | 0 | 0 | 5.6 | 5.6 | too few runs |
| npm_and_yarn in /image/kiosk-audio - Update #1727952799 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| npm_and_yarn in /. - Update #1727952791 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.2 | 1.2 | too few runs |
| github_actions in /. - Update #1727952803 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.6 | 1.6 | too few runs |
| npm_and_yarn in /. - Update #1728455044 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.1 | 1.1 | too few runs |
| github_actions in /. - Update #1728455079 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.7 | 1.7 | too few runs |
| npm_and_yarn in /image/kiosk-audio - Update #1728455240 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| github_actions in /. - Update #1730897697 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.9 | 1.9 | too few runs |
| npm_and_yarn in /. - Update #1730897691 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.8 | 1.8 | too few runs |
| npm_and_yarn in /image/kiosk-audio - Update #1730897770 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| npm_and_yarn in /. - Update #1733180722 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.5 | 0.5 | too few runs |
| github_actions in /. - Update #1733180723 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.7 | 1.7 | too few runs |
| npm_and_yarn in /image/kiosk-audio - Update #1733180779 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| npm_and_yarn in / for @eslint-react/eslint-plugin, lint-staged - Update #1733180805 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| github_actions in / for nvorkinn/.github/.github/workflows/all-checks.yml, nvorkinn/.github/actions/vaultwarden-secrets, nvorkinn/.github/.github/workflows/create-global-pr-status.yml - Update #1733180810 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| npm_and_yarn in /image/kiosk-audio - Update #1733180812 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| npm_and_yarn in /image/kiosk-audio - Update #1733350192 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| npm_and_yarn in /. - Update #1733350188 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.9 | 1.9 | too few runs |
| github_actions in / for nvorkinn/.github/.github/workflows/all-checks.yml, nvorkinn/.github/actions/vaultwarden-secrets, nvorkinn/.github/.github/workflows/create-global-pr-status.yml - Update #1733350191 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| npm_and_yarn in /server - Update #1734816279 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.8 | 0.8 | too few runs |
| github_actions in /. - Update #1734816282 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| npm_and_yarn in /. - Update #1734816274 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| npm_and_yarn in /server - Update #1734817287 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| github_actions in /. - Update #1734817292 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| npm_and_yarn in /. - Update #1734817284 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| github_actions in /. - Update #1734836119 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.5 | 1.5 | too few runs |
| npm_and_yarn in / for lucide-react - Update #1734836116 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| npm_and_yarn in /server - Update #1734836122 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.9 | 0.9 | too few runs |
| npm_and_yarn in /. - Update #1735196621 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| github_actions in /. - Update #1735196616 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| github_actions in /. - Update #1735196714 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.7 | 1.7 | too few runs |
| npm_and_yarn in /server - Update #1735196717 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| npm_and_yarn in / for lucide-react - Update #1735196709 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| npm_and_yarn in /server - Update #1735196876 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.7 | 0.7 | too few runs |
| npm_and_yarn in / for lucide-react - Update #1735650501 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |
| github_actions in /. - Update #1735650504 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 1.4 | 1.4 | too few runs |
| npm_and_yarn in /server - Update #1735650506 | `dynamic/dependabot/dependabot-updates` | other | dynamic | 1 | 0 | 0 | 0.6 | 0.6 | too few runs |

## Jobs (runs with job detail)

### All checks (workflow_run, 7 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| all-checks / all-checks | 7 | 0.1 | 0.1 | 2 |

### Ansible (pull_request, 16 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 4 | 1.6 | 1.9 | 0 |
| ansible-playbook | 16 | 1.5 | 1.6 | 2 |
| ansible-lint | 16 | 0.2 | 0.3 | 2 |

Slowest steps of ansible-playbook: Run docker run --rm --volume "$PWD:/repo:ro" debian:trixie bash /repo/ansible/tests/image-build.sh 1.4 (p90 1.6).

### Ansible (push, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| ansible-playbook | 4 | 1.3 | 1.5 | 2 |
| ansible-lint | 4 | 0.2 | 0.3 | 2 |

Slowest steps of ansible-playbook: Run docker run --rm --volume "$PWD:/repo:ro" debian:trixie bash /repo/ansible/tests/image-build.sh 1.2 (p90 1.4).

### Bump countdown-api (push, 9 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 9 | 0.2 | 0.2 | 2 |

### Bump countdown-api (repository_dispatch, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bump | 11 | 0.2 | 0.2 | 2 |

Slowest steps of bump: Move the submodule to countdown-api's main and open or update the PR 0.1 (p90 0.1).

### CodeQL (pull_request, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 5 | 1.5 | 2.4 | 0 |
| Analyze (javascript-typescript) | 11 | 1.3 | 1.5 | 2 |
| Analyze (actions) | 11 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.0 (p90 1.1); Initialize CodeQL 0.2 (p90 0.2).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.2 (p90 0.2).

### CodeQL (push, 9 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Analyze (javascript-typescript) | 9 | 1.5 | 1.6 | 2 |
| Analyze (actions) | 9 | 0.7 | 0.7 | 2 |

Slowest steps of Analyze (javascript-typescript): Perform CodeQL Analysis 1.1 (p90 1.3); Initialize CodeQL 0.2 (p90 0.3).

Slowest steps of Analyze (actions): Perform CodeQL Analysis 0.3 (p90 0.4); Initialize CodeQL 0.2 (p90 0.2).

### Create Global PR Status (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| create-global-pr-status / create-global-pr-status | 20 | 0.1 | 0.1 | 2 |

### E2E (workflow_dispatch, 4 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| test (2) | 4 | 1.1 | 1.1 | 2 |
| test (1) | 4 | 0.9 | 1.0 | 2 |
| test (3) | 3 | 0.8 | 1.0 | 2 |
| report / merge | 1 | 0.3 | 0.3 | 2 |
| report | 3 | 0.3 | 0.3 | 2 |

Slowest steps of test (2): Run npm run test:e2e -- --shard=2/2 0.9 (p90 0.9); Run npm run test:e2e -- --shard=2/3 0.7 (p90 0.8); Run Playwright shard 0.7 (p90 0.7).

Slowest steps of test (1): Run Playwright shard 0.7 (p90 0.7); Run npm run test:e2e -- --shard=1/3 0.7 (p90 0.7); Run npm run test:e2e -- --shard=1/2 0.6 (p90 0.6).

Slowest steps of test (3): Run Playwright shard 0.8 (p90 0.8); Run npm run test:e2e -- --shard=3/3 0.6 (p90 0.6).

### E2E reports and screenshots (workflow_run, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| report / merge | 20 | 0.3 | 0.4 | 2 |
| screenshots | 20 | 0.1 | 0.3 | 1 |

### Flash image (pull_request, 2 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 2 | 2.7 | 3.8 | 0 |
| build | 2 | 2.2 | 3.6 | 1 |
| publish | 2 | 0.0 | 0.0 | 0 |

Slowest steps of build: Build the image 2.1 (p90 3.5).

### Flash image (push, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 3 | 4.4 | 5.3 | 2 |
| publish | 3 | 0.7 | 0.7 | 2 |

Slowest steps of build: Build the image 4.2 (p90 5.1); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.1 (p90 0.1).

Slowest steps of publish: Publish the flash-image pre-release 0.5 (p90 0.5); Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 0.1 (p90 0.2).

### Flash image (schedule, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 1 | 0.1 | 0.1 | 2 |
| publish | 1 | 0.0 | 0.0 | 0 |

### Flash image (workflow_dispatch, 8 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 5.3 | 5.3 | 0 |
| build | 8 | 2.0 | 2.6 | 2 |
| publish | 8 | 1.1 | 2.6 | 2 |

Slowest steps of build: Build the card 1.3 (p90 1.6); Download the bundle 0.4 (p90 0.5); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.2 (p90 0.3); Install the tools 0.1 (p90 0.1).

Slowest steps of publish: Publish the flash-image pre-release 0.7 (p90 1.3); Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 0.3 (p90 1.1).

### Flutter proof (push, 3 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle | 3 | 1.4 | 1.6 | 2 |
| Global PR Status | 2 | 0.8 | 0.9 | 0 |

Slowest steps of bundle: Install Flutter and flutterpi_tool 0.9 (p90 0.9); Run flutterpi_tool build --arch=arm64 --cpu=pi5 --release 0.3 (p90 0.4); Run flutter analyze 0.1 (p90 0.1).

### Image bundle (delete, 6 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| forget | 6 | 0.1 | 0.1 | 2 |
| build | 6 | 0.0 | 0.0 | 0 |
| plan | 6 | 0.0 | 0.0 | 0 |
| publish | 6 | 0.0 | 0.0 | 0 |

### Image bundle (pull_request, 9 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 2 | 1.5 | 1.7 | 0 |
| plan | 9 | 0.1 | 0.2 | 2 |
| forget | 9 | 0.0 | 0.0 | 0 |
| build | 9 | 0.0 | 0.0 | 0 |
| publish | 9 | 0.0 | 0.0 | 0 |

### Image bundle (push, 5 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build / bundle | 5 | 1.8 | 3.2 | 4 |
| publish | 5 | 1.1 | 1.2 | 2 |
| build / artefacts | 5 | 0.3 | 0.4 | 2 |
| plan | 5 | 0.1 | 0.2 | 2 |
| forget | 5 | 0.0 | 0.0 | 0 |

Slowest steps of build / bundle: Build the bundle 0.9 (p90 0.9); Fetch the signing key from Vaultwarden 0.3 (p90 0.4); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.1 (p90 0.2); Install the build tools 0.1 (p90 0.2); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1).

Slowest steps of publish: Publish to the channel 0.7 (p90 0.8); Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 0.3 (p90 0.4).

### Kiosk shell (push, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| build | 1 | 5.3 | 5.3 | 4 |
| publish | 1 | 0.1 | 0.1 | 1 |

Slowest steps of build: Run cargo build --release 1.9 (p90 1.9); Post Run actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 1.4 (p90 1.4); Run cargo test 1.1 (p90 1.1); Install the build tools and WebKitGTK 0.6 (p90 0.6); Initialize containers 0.1 (p90 0.1).

### Lint (pull_request, 10 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 3 | 1.6 | 2.4 | 0 |
| npm run lint | 9 | 0.5 | 1.4 | 2 |
| npm run typecheck | 9 | 0.3 | 0.4 | 2 |
| npm run format:check | 9 | 0.3 | 0.4 | 1 |
| npm run lint:spelling | 10 | 0.3 | 0.3 | 2 |
| npm run lint:md | 1 | 0.2 | 0.2 | 26 |
| npm run knip | 8 | 0.2 | 0.3 | 2 |
| npm run lint:css | 5 | 0.2 | 0.3 | 2 |
| npm run lint:lockfiles | 1 | 0.2 | 0.2 | 31 |
| npm run lint:unused-css | 9 | 0.2 | 0.2 | 1 |
| npm run lint:image | 1 | 0.1 | 0.1 | 29 |
| npm run lint:package-json | 1 | 0.1 | 0.1 | 32 |
| plan | 10 | 0.1 | 0.1 | 2 |
| editorconfig | 10 | 0.1 | 0.1 | 2 |
| baseline-only / check | 10 | 0.1 | 0.1 | 2 |
| shellcheck | 10 | 0.0 | 0.0 | 0 |
| actionlint | 10 | 0.0 | 0.0 | 0 |

Slowest steps of npm run lint: Run npm run lint 0.3 (p90 1.2).

Slowest steps of npm run typecheck: Run npm run typecheck 0.1 (p90 0.2).

### Lint (push, 9 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| npm run lint | 9 | 1.2 | 1.4 | 2 |
| npm run typecheck | 9 | 0.4 | 0.4 | 2 |
| npm run format:check | 9 | 0.3 | 0.4 | 2 |
| npm run lint:spelling | 9 | 0.3 | 0.3 | 2 |
| npm run lint:package-json | 9 | 0.2 | 0.3 | 2 |
| npm run lint:css | 9 | 0.2 | 0.4 | 2 |
| npm run lint:image | 9 | 0.2 | 0.3 | 2 |
| npm run lint:lockfiles | 9 | 0.2 | 0.3 | 2 |
| npm run lint:unused-css | 9 | 0.2 | 0.2 | 2 |
| npm run knip | 9 | 0.2 | 0.2 | 2 |
| npm run lint:md | 9 | 0.1 | 0.4 | 2 |
| plan | 9 | 0.1 | 0.1 | 1 |
| actionlint | 9 | 0.1 | 0.2 | 2 |
| editorconfig | 9 | 0.1 | 0.2 | 2 |
| shellcheck | 9 | 0.1 | 0.1 | 2 |
| baseline-only / check | 9 | 0.1 | 0.1 | 2 |

Slowest steps of npm run lint: Run npm run lint 1.0 (p90 1.2).

Slowest steps of npm run typecheck: Run npm run typecheck 0.2 (p90 0.2).

Slowest steps of npm run format:check: Run npm run format:check 0.1 (p90 0.1).

### PR screenshots cleanup (pull_request, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| cleanup | 20 | 0.1 | 0.2 | 2 |

### Release (push, 20 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| bundle / bundle | 20 | 2.2 | 3.2 | 4 |
| publish | 20 | 1.1 | 1.4 | 2 |
| release | 20 | 0.4 | 0.5 | 2 |
| bundle / artefacts | 20 | 0.2 | 0.3 | 2 |
| check | 20 | 0.1 | 0.1 | 2 |

Slowest steps of bundle / bundle: Build the bundle 1.0 (p90 1.5); Fetch the signing key from Vaultwarden 0.3 (p90 0.4); Install the build tools 0.2 (p90 0.3); Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 0.2 (p90 0.5); Run actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 0.1 (p90 0.1).

Slowest steps of publish: Publish the GitHub release 0.6 (p90 0.8); Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 0.3 (p90 0.7).

Slowest steps of release: Deploy 0.1 (p90 0.1); Tailscale 0.1 (p90 0.1).

### Tests (pull_request, 11 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Global PR Status | 1 | 1.4 | 1.4 | 0 |
| e2e / test (1) | 11 | 1.0 | 1.0 | 2 |
| tests | 11 | 0.9 | 1.0 | 2 |
| e2e / test (4) | 11 | 0.9 | 0.9 | 2 |
| e2e / test (3) | 11 | 0.8 | 1.0 | 2 |
| e2e / test (2) | 11 | 0.8 | 0.8 | 2 |
| baseline-only / check | 11 | 0.1 | 0.1 | 2 |
| e2e / report | 11 | 0.0 | 0.0 | 0 |

Slowest steps of e2e / test (1): Run Playwright shard 0.7 (p90 0.8).

Slowest steps of tests: Run npm run test:coverage 0.7 (p90 0.8).

### Tests (push, 9 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| e2e / test (1) | 9 | 1.0 | 1.0 | 2 |
| e2e / test (3) | 9 | 0.9 | 1.1 | 2 |
| tests | 9 | 0.9 | 1.0 | 2 |
| e2e / test (4) | 9 | 0.8 | 0.9 | 2 |
| e2e / test (2) | 9 | 0.8 | 0.9 | 2 |
| baseline-only / check | 9 | 0.1 | 0.1 | 2 |
| e2e / report | 9 | 0.0 | 0.0 | 0 |

Slowest steps of e2e / test (1): Run Playwright shard 0.8 (p90 0.8).

Slowest steps of e2e / test (3): Run Playwright shard 0.6 (p90 0.8).

Slowest steps of tests: Run npm run test:coverage 0.6 (p90 0.8).

### github_actions in / for nvorkinn/.github/.github/workflows/all-checks.yml, nvorkinn/.github/actions/vaultwarden-secrets, nvorkinn/.github/.github/workflows/create-global-pr-status.yml - Update #1733350191 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.6 | 0.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### github_actions in /. - Update #1734816282 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.4 | 1.4 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.3 (p90 1.3).

### github_actions in /. - Update #1734817292 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.4 | 1.4 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.3 (p90 1.3).

### github_actions in /. - Update #1734836119 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.5 | 1.5 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.4 (p90 1.4).

### github_actions in /. - Update #1735196616 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.3 | 1.3 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.3 (p90 1.3).

### github_actions in /. - Update #1735196714 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.6 | 1.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.6 (p90 1.6).

### github_actions in /. - Update #1735650504 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.3 | 1.3 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.3 (p90 1.3).

### npm_and_yarn in / for lucide-react - Update #1734836116 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.5 | 0.5 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### npm_and_yarn in / for lucide-react - Update #1735196709 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.6 | 0.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.6 (p90 0.6).

### npm_and_yarn in / for lucide-react - Update #1735650501 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.6 | 0.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### npm_and_yarn in /. - Update #1733350188 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.9 | 1.9 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.8 (p90 1.8).

### npm_and_yarn in /. - Update #1734816274 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.4 | 1.4 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.4 (p90 1.4).

### npm_and_yarn in /. - Update #1734817284 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 1.4 | 1.4 | 2 |

Slowest steps of Dependabot: Run Dependabot 1.4 (p90 1.4).

### npm_and_yarn in /. - Update #1735196621 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.6 | 0.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.6 (p90 0.6).

### npm_and_yarn in /server - Update #1734816279 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.7 | 0.7 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.6 (p90 0.6).

### npm_and_yarn in /server - Update #1734817287 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.5 | 0.5 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### npm_and_yarn in /server - Update #1734836122 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.8 | 0.8 | 3 |

Slowest steps of Dependabot: Run Dependabot 0.7 (p90 0.7).

### npm_and_yarn in /server - Update #1735196717 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.6 | 0.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### npm_and_yarn in /server - Update #1735196876 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.6 | 0.6 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### npm_and_yarn in /server - Update #1735650506 (dynamic, 1 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| Dependabot | 1 | 0.5 | 0.5 | 2 |

Slowest steps of Dependabot: Run Dependabot 0.5 (p90 0.5).

### pages build and deployment (dynamic, 17 successful runs)

| Job | Runs | Median | p90 | Median queue (s) |
|---|---|---|---|---|
| deploy | 17 | 0.2 | 0.2 | 4 |
| build | 17 | 0.1 | 0.1 | 2 |
| report-build-status | 17 | 0.1 | 0.1 | 2 |

Slowest steps of deploy: Deploy to GitHub Pages 0.1 (p90 0.1).
