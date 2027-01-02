# Estate playbook

Patterns that worked in one repo and should spread, and ideas rejected estate-wide. Keep it short; replace stale
entries rather than adding.

## Patterns

- **One required check: Global PR Status.** Repos call the reusable `create-global-pr-status.yml` (opens the check
  on each PR) and `all-checks.yml` (completes it once every other workflow and check on the commit has passed) from
  nvorkinn/.github. Branch protection requires only that check, so path-filtered workflows can skip without blocking
  PRs. Corollaries: path filters and job skipping are safe in repos that use it; every workflow that runs on PRs must
  be listed in the caller's `workflow_run` trigger, or the check can settle before it finishes. Reference:
  nvor-labs/the-max-mix. In nvor-labs (GitHub Free) only public repos can require it: on a private repo
  `rules/branches/main` answers 403 "Upgrade to GitHub Pro" and the check is advisory (server-config #59 merged before
  it finished). Check that before relying on the corollaries.
- **Post-check work off the required path.** Reports and screenshot uploads run in a separate workflow triggered by
  `workflow_run` after the tests finish (the-max-mix `e2e-publish.yml`), so they never delay the required check.
- **Main writes caches, PRs only read them.** A PR's cache is restorable only by that PR, and most PRs run once
  (countdown: 52/76), so a save on a PR run costs time and is rarely read. Buildx `cache-to` on a PR cost 9-42 s
  on the critical path in countdown (now `cache-to: ${{ github.event_name == 'push' && '...' || '' }}`, 9ca5f50c),
  1-17 s in countdown-server; the-max-mix saves `.eslintcache` from main only. Gradle's configuration cache kept
  by `actions/cache` must follow this too: setup-gradle restores main's Gradle home, so a PR-saved configuration
  entry can point at JARs that home lacks (devi 52485103140: ClassNotFoundException dev.detekt.cli.Main, green on
  re-run). Use `actions/cache/restore` everywhere and `actions/cache/save` on push only.
- **One setup-uv saver per cache key.** setup-uv saves by default, and its key (lockfile hash + Python) is the same in
  every job, so the first job to finish wins; a job that never runs `uv sync` saves an empty entry, and an exact hit is
  never re-saved. Only the job that installs the project saves (`save-cache: false` elsewhere). Costly only when
  something builds from source (countdown on 3.15: lupa ~2.5 min every run, 0 MB entry). countdown's fix (#440) is the
  reference when it matters: `actions/cache` with a `restore-keys` fallback, saved by the test job only after
  `uv cache prune --ci` (9 MB entry, 2 s install on a hit, relocks hit the fallback); a uv bump in its key still
  starts cold, but the snapshot image rebuilds alongside, so that costs at most ~40 s;
  countdown-server's 0 MB main entry is harmless: bump-countdown-api.yml checks out without the submodule, so its key
  differs. Check `actions/caches?key=setup-uv` sizes and compare keys with the test jobs' logs. The key names the
  runner's Python, not the `--python` a matrix job passes to `uv sync`, so matrix jobs share one entry unless
  setup-uv gets `python-version` (openapi-codegen: 3.15 rebuilds PyYAML every run on a 40 KB hit).
- **Python 3.15 and lupa.** lupa 2.8 (from `fakeredis[lua]`) has no x86_64 manylinux wheel for 3.15 (2.9 is
  unreleased), so every setup-uv miss compiles it for ~2-2.5 min (countdown). countdown-server dropped the extra for a
  Python stand-in of its Lua script (6035764d): misses there now cost seconds. When lupa ships wheels, run
  `uv lock --upgrade-package lupa` by hand: Renovate won't propose it.
- **Scheduled checks stay out of all-checks.** Checks that can fail for reasons unrelated to the PR (dependency
  audits, stale spelling words) run on a schedule and notify the owner instead of blocking PRs.

- **Renovate: the shared preset and nothing else for grouping.** Repos extend `github>nvorkinn/.github#vX.Y.Z`, whose
  catch-all `dependencies` group makes one PR per run; a repo sets only its schedule and rules for versions that move
  by hand. A repo-level `groupName` rule splits that PR in two (the-max-mix, countdown-api, openapi-codegen have none).
- **Renovate and uv.** The pep621 manager detected none of the dependencies without a version constraint (the
  Dependency Dashboards list only `python`), so with unconstrained `pyproject.toml` deps (countdown,
  countdown-server) uv.lock moved only for security fixes; preset v1.10.0 adds weekly pep621 `lockFileMaintenance`
  (Mon 0-3 London), it works where it runs (countdown-server: 4 uv.lock PRs merged 12-15..12-28); check it opened a PR.
  A uv source in a submodule needs `cloneSubmodules: true` or `uv lock` fails (countdown has it and got the filelock
  fix; countdown-server's failed). Check the Dashboard's detected pep621 entries and Repository Problems, not just PRs.
- **Tool versions Renovate can see.** A version no manager reads stays put silently: use a regex `customManagers`
  entry (countdown's REDIS_IMAGE, though an image the cluster runs is better read from a `nvor-labs/cluster` checkout,
  as countdown-server's tests read Mosquitto's: one pin, no manager; countdown-api's openapitools.json, cloud-stack's DNSCONTROL_VERSION had none). Linters on PyPI (zizmor, actionlint-py) go in a requirements
  file Renovate reads natively (nvorkinn/.github `.github/lint-requirements.txt`); curl'd binaries pinned with a SHA-256
  (the-max-mix, github-dashboard's hadolint) would get a bump PR with a stale checksum, so they move by hand. Biome config points `$schema` at
  `./node_modules/@biomejs/biome/configuration_schema.json` (countdown-server), not a versioned URL, which needs
  `biome migrate` after every bump. uv and Python come from `.tool-versions` (countdown, countdown-server, countdown-api);
setup-uv without `version-file` takes the latest uv. Renovate's pre-commit manager is off by default, so a remote
hook's `rev` never moves: the uv repos run ruff as a local `uv run --frozen` hook, so uv.lock is its one pin
(openapi-codegen's remote hook sat at 0.17.0 against 0.17.6). Versions copied into READMEs drift the same way
(countdown's providers README ran Redis 8.10 against CI's 8.12): leave them out of docs. Go: Renovate moved the
`golang:` image but not go.mod's `go` directive (countdown #453), so the two pins split until a hand fix.
- **Renovate rules waiting on another package.** A `enabled: false` rule whose reason is "until X allows it" goes
  permanent when X is deprecated: read the Dashboard's Deprecations section and `npm view <pkg> deprecated`
  (countdown-api's typescript-major rule, openapi-typescript frozen at peer ^5.x, 2026-12-30).
- **Unused dev dependencies.** deptry checks `[project]` deps only, not `[dependency-groups]`; grep for imports,
  fixtures (`mocker`) and CLI use (countdown: pytest-mock and pyinstrument, 12-30).
  `config:recommended` updates existing digests but never adds one: an image added tag-only (e.g. when the registry
  was unreachable) stays tag-only (home-stack: 4 images; media-stack busybox, added in #79). Grep `image:` lines without `@sha256`; estate-wide
  `docker:pinDigests` would also pin intentionally mutable tags (home-stack's dashboard `:main`).
- **Narrow schedules on quiet repos.** Renovate opens PRs only when a run falls inside the schedule window.
  nrk-fetcher's `schedule:weekly` (Mon 0-3) gave 0 PRs in 3 Mondays (12-07..12-21) with a grouped update "Awaiting
  Schedule" on the Dashboard throughout, while daily-schedule siblings got PRs at 00:01-03:41 (cause hypothesis: the
  hosted app runs quiet repos rarely). Keep the preset's daily schedule; check the Dashboard's Awaiting Schedule age, and that a repo's
  recorded reason for a narrower one still holds (devi's "limit macOS runs" lapsed when iOS went manual-only).
- **CLAUDE.md holds agent-only notes; commands live in the README.** the-max-mix and countdown-server open with
  "Notes for coding agents" and point at READMEs. devi's CLAUDE.md repeats the README's module and command lists:
  9 of the 10 PRs that touched it also edited the README (12-20..23). Check co-edits before keeping two copies.
- **After a repo transfer, check Renovate and cross-repo calls still run.** Hard-coded `owner/repo` targets 403 with a
  fine-grained PAT (countdown-api's dispatch to nvorkinn/the-max-mix failed 7 pushes, ~45 h without a bump, until
  822b19c0). server-config and the-max-mix (moved to nvor-labs 12-13) had
  no Renovate PR or Dashboard edit after 12-13 ~00:50, while the other nvor-labs repos got Monday's PRs (the-max-mix
  resumed 12-18, #1002). Compare the
  Dashboard's last edit (GraphQL `userContentEdits`) with siblings'; the Dashboard's Mend link names the old owner.
- **Grouped Renovate PRs don't move nested npm copies.** With npm lockFileMaintenance off (preset), a transitive
  advisory on a nested copy stays until someone runs `npm audit fix --package-lock-only` (the-max-mix: semver
  GHSA-rfgr-cjwv-66j6 through 5 grouped PRs, 12-15..26; the fix was 24 lockfile lines). A scheduled `npm audit` is
  the only detector; check its last runs.
- **Base-image bumps don't move hardcoded codenames.** A bot bump of `FROM ubuntu` left `noble` apt repos in
  server-config's 26.04 test image, so its pre-downloaded Docker .debs (`~ubuntu.24.04~noble`) never match.
  Read the codename from `/etc/os-release` (`VERSION_CODENAME`) in the same RUN.
- **`uv sync --no-dev` drops only `dev`.** With `default-groups` naming more groups (lint), an image install needs
  `--no-default-groups`; countdown-server's broker image carried the lint tools (+34 MB compressed per arch).

## Reviewer methods

- **Is anyone waiting on the check?** Before shortening a sub-minute check, compare Global PR Status time (it shows
  as a job in the timings) with PR open-to-merge times; CodeQL default setup (~50 s) often bounds it. CodeQL runs
  on push and weekly only in the-max-mix (#800) and countdown-server; on PRs in countdown and openapi-codegen.
- **Finding flakes.** The timings file keeps only a run's latest attempt: Tests successes with `run_attempt > 1`, and
  single default-branch failures between successes, are the flake signal. `gh run view <id> --log-failed` names the
  test; `gh api repos/<r>/commits?path=<test>` shows whether it was fixed since.
  A screenshot that fails again on main right after its diff was accepted, with the same pixel count, renders
  nondeterministically: fix the input (clock, random), don't accept again (the-max-mix GeneralSettings QR: accepted 3
  times, main red twice, fixed by freezing the clock, d31450c5).
- **Failures that aren't the code.** Grep failed logs (`gh run view --log-failed`) for `curl: (` before calling a red
  run a flake or a real failure. GitHub release downloads have failed with non-standard codes (618), which plain
  `curl --retry` doesn't retry; `--retry-all-errors` does. Better still, cache pinned binaries on a key naming their
  versions so most runs download nothing (the-max-mix `lint.yml`, 6a7f49d1: 0 downloads in 39 sampled runs).
- **Bimodal step with a restored tool cache.** Compare the runtime version in each job's log (`hostedtoolcache/node/<v>`)
  and the runner image (`Version:` in Set up job) with those of the run that saved the entry. A major-only version
  file (`.nvmrc` = 24) takes whatever patch the image carries, and runner images roll out over days, so jobs mix
  patches. ESLint's cache hashes `process.version` into every entry: a mismatch relints everything (the-max-mix,
  71 s vs 16.5 s). Name the setup action's `node-version` output in the key rather than pinning the patch (works:
  after #921 the-max-mix PRs missed only on real key changes, 2026-12-20).
- **Docker builds on hosted runners.** Runner images ship Docker 29 with the containerd image store, so `docker build`
  compresses every layer and then unpacks it again: 42 s of server-config's 96 s test-image build (420 MB). Moving
  from a self-hosted runner loses the host's layer cache (58-76 s runs became 143-178 s). A buildx cache hit still
  pays the load (~16 s, reproduced with a local cache), so measure that before quoting a gain. Look for jobs that
  build an image only to run one tool from it (server-config's lint: 9 s with uv).
- **Cache hit, slow install.** Check what the cached path holds: download archives still get unpacked every run.
  countdown-esp32 cached `~/.platformio/.cache` (1.1 GB) and spent 53-68 s per job unpacking 4.2 GB of toolchains;
  the unpacked tree compresses to the same 1.1 GB (zstd) and extracts in ~16 s. Grep the log for `Unpacking`.
- **Gate jobs.** A job others `needs:` only to decide whether to skip costs a second runner wait on every run
  (~10 s p50 on hosted runners, minutes in a burst at the Free plan's 20-job limit). Count how often it skips
  (`actions/runs/<id>/jobs` conclusions) since the last change to the workflow it serves: the-max-mix's baseline-only
  skipped 0 of 97 PR runs once screenshots were accepted by label (removed by 2027-01-01).
- **Regression flags.** The timings "Latest" column compares against a 14-day baseline, so a step deliberately added to a
  workflow shows as a regression for two weeks. Check `gh api repos/<r>/commits?path=<workflow>` before chasing it.
- **Bot pushes that never get checked.** A push made with `GITHUB_TOKEN` (actor `github-actions[bot]`) can leave
  runs with no jobs ("likely failed because of a workflow file issue") that fail only when the PR closes; they count
  as PR failures but aren't. `gh api 'repos/<r>/actions/runs?actor=github-actions%5Bbot%5D'` lists them. Pushing
  with a PAT fixes it (countdown-api 063e7ff). Where a workflow regenerates and pushes, the commit before its push
  fails the up-to-date check by design: split PR failures by commit author before calling the rate high (countdown-api:
  13 of 17 in 21 days).
- **When the test step dominates.** On a fresh copy, `pytest --durations=0` summed per test function (strip the
  `[param]`) finds parametrized tests whose per-case cost grows with the case count (countdown-api: 145 cases each
  re-checking all 145 schemas, 95% of pytest). Fix that before reaching for xdist. Also look for tests that aren't
  the repo's: without `testpaths`, pytest recurses into a submodule and reruns its suite (countdown-server ran
  countdown-api's, Go builds included, ~22 s per shard on a cold Go cache; countdown unverified, its log isn't `-v`). And for
  "dependency down" tests: redis-py 8's default retry makes each call to a closed port take 3.8 s (0 s with `retry=None`).
- **Generated code that fails its own lint.** A generator that wraps strings for an indent the formatter then changes
  overflows the line limit: openapi-codegen wraps a `Field(` description for its own nesting, and `ruff format` adds
  a level when the annotation line is too long (countdown-api E501, 121-122 cols, twice in 21 days). Grep failed lint
  on bot "Regenerate" commits.
- **Hidden first errors.** `cmd > /dev/null 2>&1 || fallback` logs only the fallback's error. Don't classify such a
  failure from that message; say the cause is unknown.
- **Judging a fix for a rare failure.** Runs since the fix times the old failure rate gives the failures you'd expect
  anyway; below about 2, a clean record proves nothing. Say "landed, unproven" and name what the next failure shows.
- **Repos with no CI.** Missing CI is not a finding by itself. List the follow-up fix PRs (merged soon after
  another and touching the same files) and ask which ones a static check would have failed; propose a check only if
  several would have. Compose stacks deployed to a test server usually fail at runtime, which a static check can't
  see (cloud-stack: its one Deploy failure in 38 was a bind mount over an SSH Docker context, which
  `compose config` passes); to test a lint check, run the estate's pinned linter on the pre-fix commit.
- **Checking local setup and scheduled checks.** Copy the checkout without `.git` into the work dir (no submodules,
  like a fresh clone without `--recurse-submodules`), `npm ci --ignore-scripts` there (~6 s), then run the README's
  commands and the scheduled checks (`npm audit --package-lock-only`, stale-word checks). This tests the docs and
  today's state without touching the checkout. For uv repos: `git archive HEAD | tar -x` gives the same fresh copy,
  and `pip install --target <work>/tools/uv uv` gives uv if the runner lacks it; a uv workspace whose member is a
  submodule fails `uv sync` at once without it (countdown).
- **Journal priority filters.** systemd logs a service's stdout and stderr both at priority info (measured with
  `systemd-run`), so `journalctl -p warning` shows none of a program's own errors unless its lines carry `<N>`
  prefixes. Check this before trusting a status script or alert that filters by priority.
- **Unused dependencies.** Grep imports including CSS and asset imports (`pkg/styles/x.css`, `?no-inline`), then
  prove it: remove it on a fresh copy, rebuild and compare `sha256sum` of the output (github-dashboard's highlight.js,
  left behind when its stylesheet import went: identical bundle, diff2html carries its own copy).
- **Library behaviour claims.** Reproduce them against the pinned version: `npm install pkg@version` in a scratch dir
  under the work dir, and a short script in a separate dir that loads it by path. It takes about a minute and is more
  reliable than the reader or memory.
- **Workflows the timings miss.** The timings file can leave out a release-path workflow (countdown-api's Dispatch
  submodule bumps); list `gh api repos/<r>/actions/workflows` and `gh run list -w` the rest.
- **Are release files used?** `gh api repos/<r>/releases --jq '.[].assets[]|[.name,.download_count]'`, and grep the
  consumers' lockfiles for the source: openapi-codegen's wheels fell from 1094 downloads to 1-3 once countdown-api took
  the git tag instead (Dependabot couldn't fetch release files).
- **Who really dispatched it?** A `workflow_dispatch` started by another repo's PAT shows the PAT owner as actor.
  Match dispatch `created_at` to upstream run ends before calling a dispatch manual (home-stack: 33/33 were
  github-dashboard's Release, 1-4 s before it ended).
- **Merge-to-release lag.** A GitHub release's `created_at` is its tagged commit's date and `published_at` is when it
  was made, so `gh api repos/<r>/releases` plus the main commit list gives the wait for hand-made tags without logs.
  The timings keep only a run's last attempt: `actions/runs/<id>/attempts/<n>` gives each re-run's time and result, so
  a hand-retried deploy shows how long the target was down (server-config: media-server unreachable ~28 h, 5 attempts).
  Before calling a hand-published release untested, check the PR's Test on its final head too, not just the push run.
- **Compose `--wait` and one-shot services.** `docker compose up --wait` fails (rc=1, "exited (0)") when any service
  exits, even with exit 0 and `restart: "no"`, and `docker compose wait <svc>` fails ("no containers") once the
  container has exited (both reproduced, compose 5.1.3). To check a one-shot service in a deploy, `docker logs --follow
  <c>` then `docker wait <c>` give its output and exit code whether it is still running or not.
  `up --wait --no-recreate --no-build <svc...>` after the normal `up -d`, naming only services with a healthcheck
  (`config --format json | jq '.services|to_entries[]|select(.value.healthcheck)|.key'`), sidesteps one-shots and
  ephemeral runners: a crash-looping service with a healthcheck fails it in ~4 s, one without returns rc=0 (it is
  sampled between restarts), a healthy one costs 0.6 s (reproduced, compose 5.1.3). home-stack's Pocket ID v3
  crash-loop (12-12) deployed green (up to three runs before the hand fix) without it.
  Don't rely on `--wait-timeout`: expiring while a container is still `starting` (inside `start_period`) exits 0 with
  no message (reproduced twice, compose 5.1.3); only `unhealthy` fails it, so keep `start_period` + `retries` x
  `interval` inside the job. OpenBao: `bao status` with `BAO_ADDR=http://127.0.0.1:8200` exits 2 sealed, 0 unsealed
  (2.7.3, reproduced), a ready healthcheck for any repo running it.
- **One-shot jobs that wait for one dependency.** A config job gated on one service's health also gets slack from that
  service's restart, so it passes when everything restarts and fails when only its other dependencies do (media-stack
  v2.16.0: Sonarr refused 1.6 s after start; 10.3 s of slack the deploy before). Check green runs by which containers
  were recreated, and have the job wait for every service it calls. A Kubernetes PostSync Job with `backoffLimit` retries it.
- **Rollback by older tag vs forward-only migrations.** "Promote an older tag" is a rollback only if the old code
  starts on the newer schema. Read what startup does with an unknown revision and reproduce it against the pinned
  migration library (Alembic 1.20.1 raises `CommandError: Can't locate revision`); check backup rotation that runs
  before it (countdown-server's deleted the only pre-migration copy).
  Also look for steps that "repair" GitHub's latest release by re-marking the newest stable one: they silently undo a
  rollback that marked an older release latest (the-max-mix `release.yml` did on every beta push until 1c9bbdbb).
- **What is waiting for a hand release?** In tag-only repos, `compare/<latest tag>...main` lists unreleased files;
  diff `package.json` `dependencies` (not dev) to see whether anything users run is waiting (github-dashboard 12-19:
  two runtime patch bumps, 3 d). A slow push step with every layer CACHED is the registry: grep `pushing layers <s>`.
- **Deploys that never started.** The timings file lists a run with no jobs and a long `duration_s` (media-stack
  v2.18.0: 9059 s, cancelled); `actions/runs/<id>/jobs` with `runner_name: ""` means no runner took it. GitHub drops a
  self-hosted job queued 24 h, and nothing re-runs it when the host returns: check the latest tag's run is green.
  A host-wide outage also shows as server-config Release failures at the same times.
- **Tags made with GITHUB_TOKEN on an older commit.** `POST git/refs` with GITHUB_TOKEN got `Resource not accessible
  by integration (HTTP 403)` in the-max-mix's Promote twice, both times when main's workflow files differed from the
  tagged commit's: a beta 11 commits behind (12-10), and a merge changing 4 workflows that landed mid-run (12-20, 112 s
  between a job-start check and the POST). A check at job start doesn't cover a merge during the run: create the ref
  right after the check. Matters wherever a release tags a soaked or older commit.
- **GitOps bumps record deployments early.** A job with `environment:` that only opens a PR in nvor-labs/cluster
  (`bump.yml`) records a successful deployment when the PR opens; Argo CD rolls out only after a hand merge. A promote
  gate reading `deployments` then proves nothing (countdown 5/6, countdown-server 5/10 promotes dispatched before the
  dev PR merged). cluster is public, so a gate can check the merged `Move <app> to <tag>` PR, but `gh pr list` stops
  at 30 by default and the bump branch is reused (countdown-server: 18 merged in 8 days): search by title instead.
- **Is the release build the tested one?** Download the push run's artifact for the tagged commit (`gh run download`)
  and the release assets, then `cmp -l`: countdown-esp32's differ only by the `__DATE__`/`__TIME__` string and the
  hashes over it (69 bytes), so the rebuild is equivalent and promoting the artifact buys only minutes.
- **Week-year date patterns.** `YYYY` in Java/logback (`%d{YYYY-...}`) is the week-based year: logback 1.6.10 prints
  2026-12-27..31 as 2027 (reproduced, locales unset/C/en_US). devi's came with its initial commit, beside a
  root `trace` and a Jetty logger it doesn't use (Ktor-template look; origin unverified). Grep log configs for `YYYY`; the fix is `yyyy`.
- **Container log caps live on the host.** Docker's default is json-file with no rotation (Docker 29.4.2: LogConfig
  `{}`). countdown and countdown-server cap per service (10m x3, 2 lines per service); home-stack and media-stack set
  nothing and server-config's daemon.json has no `log-opts`. Daemon `log-opts` values must be strings (`max-file: 3`
  as a number fails `dockerd --validate`) and reach only containers created after the change.
- **Same image, new tag: compose still recreates.** The service's config hash includes the `image:` string, so a
  per-commit tag restarts the container even when the digest is unchanged; the same `repo@sha256:` twice leaves it
  `Running` (reproduced, compose 5.1.3). devi: Jib is reproducible, 33/58 deploys restarted the server (~5 s) for an
  identical image. Compare `packages/container/<name>/versions` tags per digest with the deploy count; resolve the
  digest in the deploy step (`docker buildx imagetools inspect <img>:<sha> --format '{{.Manifest.Digest}}'`).
- **Pruning digest-pinned images.** Images pulled as `repo:tag@sha256:...` list with tag `<none>` but are not
  dangling (reproduced, Docker 29), so `docker image prune -f` frees nothing; it takes `-a` (countdown-server).
- **Deploy failures on a shared Docker host.** Image cleanup at the end of one deploy (countdown's `image rm` and
  `prune -f`, countdown-server's `prune -af`, both before their 12-28 move to k3s) can break another project's pull in flight on the same daemon, with
  containerd "lease does not exist" or "failed commit on ref ... ingest ... no such file". Before calling such a
  failure a flake, compare its time with other repos' deploy step ends on that host (countdown and countdown-server:
  3/3 failures in the same second the other deploy ended). A retry has to match both messages, by their own text:
  a bare `grep lease` also matches "release".
- **Build-cache cost per run.** `gh api repos/<r>/actions/jobs/<id>/logs --allow-escape-sequences` (without the flag
  gh writes nothing); buildx logs `exporting to GitHub Actions Cache` then `DONE <s>`. The runs API may leave
  `pull_requests` empty: map runs to PRs by `head_branch` and the PR's open window.
- **When was a setting ever on?** In a shallow checkout, `gh api repos/<r>/commits?path=<file>` then
  `contents/<file>?ref=<sha>` per commit gives a value's history (countdown-server's header tracer: on only 2026-10-13).
- **Is a bot PR's merge a review or a click?** `gh pr list --json createdAt,mergedAt,autoMergeRequest` (leave out
  `commits`: with `authors` the query exceeds GraphQL's node limit) gives `autoMergeRequest.enabledAt`; a median of
  seconds after opening means the owner's action gates nothing the checks don't (countdown's submodule bumps: 0.5 min).
- **Python app loggers under uvicorn.** `--log-level` configures only `uvicorn.*`; with no `basicConfig` the app's
  `log.info` is dropped and warnings print bare via the last-resort handler (reproduced, uvicorn 0.54.0). Grep src for
  `basicConfig|dictConfig|addHandler` before trusting info-level log lines (nrk-fetcher, 2026-12-26).
- **Where the estate's telemetry goes.** countdown-server runs Fluent Bit (tails every container's json-file log on its
  host, OTLP on 127.0.0.1:4318); on the k3s cluster a Fluent Bit DaemonSet tails every pod's log into the same
  VictoriaLogs (nvor-labs/cluster `logs/`), VictoriaLogs and VictoriaMetrics (vmui dashboards in `victoria-metrics/dashboards`);
  countdown's pool and countdown-esp32's boards (via the broker) export metrics there. No alert rules (vmalert or other)
  in any readable repo; the only push alerts are devi's (ContainerWatcher -> FCM, unhealthy workloads in Argo CD's k3s resource tree), and
  devi shows the-max-mix kiosks' MQTT status (pull). New alerting was rejected in media-stack, countdown,
  countdown-server and the-max-mix until a problem is found late; look for one (fix PRs, how it was noticed) first. Check that each emitted series is on a dashboard: list the
  dashboard `expr`s and grep the estate for the metric names (esp32's 7 fields appeared on none, 12-10). A retained MQTT status (countdown
  providers -> Devi) shows the last report until its expiry (7 d): check the reader compares the report's time with
  its interval, or a stalled sender looks healthy.
- **Buildx GHA cache: a stage that hit, then missed.** Each push export writes a numbered index entry
  (`actions/caches?key=index-image-<name>`, `#N`); match created/last-accessed times to runs to see which index a build
  read, and check the stage's blobs still exist before blaming eviction. countdown-server's pmtiles stage hit from an
  index written by a full build and missed from one written by an all-cached build (cause unknown, 2026-12-11).
- **Caches in low-cadence repos.** Entries idle 7 days are evicted, so a repo with weekly or rarer PRs starts cold
  whatever it caches (nrk-fetcher: `actions/caches` empty after 16 idle days). Check the gap between runs before
  proposing a cache.
- **Caches of files a build downloads lazily.** With a build cache, main often takes the tasks that would download
  them FROM-CACHE, so the path is never created and `actions/cache` saves nothing ("Path Validation Error"); only PRs
  that run them save, readable by that PR alone (devi's Robolectric JARs: 2 empty main runs, 223 MB per PR, first main
  save on the third). Check main's post-step log before calling such a cache working or broken.
- **accept-screenshots trusts the whole job.** The shared workflow forces the named job's copied check to success
  whatever step failed (nvorkinn/.github v1.14.0, `accept-screenshots.yml` ~l.204). Any check in that job that can
  fail, or is skipped once the tests fail, goes unchecked on the accepted commit (devi's Kover floors). Keep such
  steps out of the job, or gate the redraw on them.
- **Cache pressure.** `gh api repos/<r>/actions/cache/usage` plus the oldest `last_accessed_at` in
  `actions/caches`: an oldest access well under 7 days means size eviction. Before calling it harmful, look for misses
  in step times (bimodal build or install steps); countdown-server at 10.9 GB showed none.
- **What an image carries, over time.** `docker buildx imagetools inspect <img>:<tag> --raw` (index, then per-arch
  manifest) gives compressed layer sizes; `--format '{{json .Image}}'` gives history to find a step's layer. Comparing
  the releases either side of a commit dates a size change without builds.
- **Submodule bumps: does the consumer read the change?** `gh api repos/<upstream>/compare/<old>...<new>` per bump PR
  (ranges in the PR bodies), counting files under the path the consumer uses: countdown-esp32 reads only countdown-api's
  `cpp/`, and 8 of 9 bumps (12-08..10) touched nothing there. The bump workflow exists in 4 repos and esp32's is a
  rewrite, not a copy (countdown #420 proposes one shared workflow with auto-merge).
- **Files that change together.** For each data file, count merged PRs that also touch the README
  (`gh pr list --state merged --json number,files`): a README listing entries of a data file gets edited with it
  (cloud-stack: 6/8 roles.json PRs). State the rule in the README and leave the list to the file.
- **Liveness probes on k3s.** nvor-labs/cluster sets none (0 `livenessProbe`, 16 files with readiness, 2027-01-02):
  a failed readiness probe takes the pod out of its Service but never restarts it. Argue for one only where a wedge
  has a path: list the blocking waits (client timeouts, lock acquires, streams) first. Gunicorn's `timeout` doesn't
  cover it for gthread workers: it watches the worker's heartbeat, not a request thread (gunicorn docs).
- **Host cron jobs with expiring output.** A cron job that logs only to a host file is unobserved; if its target expires
  objects (cloud-stack's backup bucket: 30 d), a silent stop deletes the last good copy within that window. Ask what
  would fail if it stopped, and check from a scheduled workflow (GitHub emails the owner): the artifact's age, and for
  OpenBao the public `/v1/sys/health` (200 unsealed, no token).
- **Scripts copied to a host by hand.** List the script's change PRs after its install date; the repo can't show the
  host copy, so name the check (`ssh host diff`, the log tail) rather than assuming it is current.
- **Cross-repo "keep identical" pointers.** `gh api 'repos/<r>/git/trees/HEAD?recursive=1'` shows whether the named
  path still exists; esp32's README pointed at countdown-server's `authentik-assets/`, deleted a month earlier.
- **Manifests Argo CD pulls from another repo.** nvor-labs/cluster's CI checks only Applications whose `repoURL` is
  cluster.git, so a source repo (media-stack) needs its own `kubectl kustomize . | kubeconform` (cluster's pins,
  ~20 s). A hand render from a working tree sees files git ignores; only a clean checkout catches that (media-stack #78).
- **Copied workflows across repos.** `gh search code --owner nvorkinn "<unique string>"` finds copies; compare
  `commits?path=` per copy to see whether changes were ported by hand before calling the duplication costly.
