How a merged change reaches its users: releases, tags, image builds, deploys and promotions between environments. How
long it takes, how often it fails or needs a manual step, and how safely it can be undone. PR checks belong to
tests-and-checks; look at them only where they share jobs, caches or artifacts with the release path.

## Map the path

1. Take the `release` workflows in the timings file, and any `other` workflow that deploys or promotes (check the
   names and triggers). List what triggers each (push to the default branch, tag, `release` event, `workflow_run`,
   dispatch, schedule) and how they chain: which one builds, which one deploys, which one promotes.
2. Write the path from merge to running in production as a chain of workflows and jobs, with the median wall-clock
   time of each link from the timings. Note every manual step (a dispatch, an approval, a hand-made tag) and how long
   it waited, from run timestamps.
3. Where the deploy target is outside GitHub (a server pulling images, a Compose stack, a CDN), find how it learns
   about a new version and how long that takes. Say what you could not measure.

## What to check

Only where it bears on time to production, failure rate or recovery:

- **Failures**: failed or re-run release runs in the window. For each, read the failed log (`gh run view
  --log-failed`) and classify: the change, the pipeline, or something external (registry, network, host). A
  pipeline that fails for external reasons more than once wants a retry or a fix, not a code change.
- **Rebuilds**: an artifact or image built twice (once for checks, again for release), or rebuilt on promotion
  instead of promoting the same digest. Promoting the tested artifact is both faster and safer.
- **Caching**: image layer and dependency caches on the release path, and whether they hit (bimodal step times).
- **Rollback**: how a bad release is undone (re-deploy an older tag, revert and wait for the pipeline, manual). Find
  out from the workflows and any recorded rollback in the run history; a rollback that needs a full rebuild is worth
  noting.
- **Version and tag handling**: tags made by hand that a workflow could make, version bumps that need a separate PR,
  release notes written twice.
- **Secrets and permissions on the release path**: long-lived credentials where the estate uses OIDC or OpenBao,
  `permissions:` broader than the job needs. Report the pattern, never a secret's value.
- **Self-hosted runners**: queue time (`queue_s`) and whether the host is a single point of failure for deploys.

For each, say what the data shows. If an item doesn't apply, skip it; don't list it.
