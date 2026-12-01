How fast and how reliably a pull request gets from push to a mergeable green check, and what it costs in runner
minutes. Releases and deploys belong to another theme; look at them only where they share jobs or caches with the
checks.

## Find the critical path

The timings file samples each workflow's recent runs, split by context (`pull_request`, `push` to the default branch,
`other`), with per-day counts and medians for the last weeks; the latest successful runs have jobs, each job has steps,
with `duration_s` (wall-clock) and `queue_s` (waiting for a runner). Each workflow has a `category` (`ci`, `release`
or `other`). Look at its actual keys first. Then:

1. Take the `ci` workflows. Compare the `pull_request` and `push` contexts; they often run different jobs.
2. Per workflow, take the median and spread of wall-clock time. Compare the latest runs against the repo's own
   baseline (the median over the window). A regression is a measured change from that baseline, not a feeling.
3. Find the critical path: the chain of jobs (follow `needs:` in the workflow files) that ends last, up to the
   required check. In repos using the Global PR Status pattern the PR waits for the slowest workflow it triggers.
4. Within the slowest job on that path, rank steps by duration. Setup (checkout, toolchain, dependency install,
   browser or image download) is often a large share; measure it. A bimodal step time usually means cache hits and
   misses.
5. High `queue_s` means runner availability (e.g. arm64 or larger runners), not slow work. Report it separately.

## What to check

Only where it bears on the critical path or on significant runner minutes:

- **Sharding**: are shards balanced (compare shard durations)? Does per-shard setup eat the gain? Would fewer or more
  shards shorten the path?
- **Caching**: what is cached, keyed on what, and how often it misses. Shared keys across workflows. Saves that never
  get restored.
- **Pre-built images**: tools or system packages installed on every run that could come from a cached layer or a
  pre-built image.
- **Path filters**: workflows or jobs that run on changes that can't affect them. Safe only with a single required
  check, so check that pattern is in place.
- **Content-hash skipping**: work whose inputs' hash already passed on an earlier commit (e.g. a rerun after only
  screenshot baselines changed).
- **Merge queue**: only worth it if PRs merge green and break the default branch together; check history for that.
- **Non-blocking post-check jobs**: reports, screenshot uploads, coverage publishing and similar should not sit on the
  required path. Check they run after, or beside, the required check.
- **Flaky or retried tests**, where the timings show retries or reruns lengthening the path.

For each, say what the data shows. If an item doesn't apply, skip it; don't list it.
