How the software behaves once it runs: whether it starts, stays up and recovers on its own, and whether a problem is
noticed and can be diagnosed without guessing. This covers health checks, restarts, logging, metrics, alerting,
timeouts and retries, and resource limits. A repository that is only a library or a static site has little here; say
so in a line and spend the turns on what does run (scheduled jobs, workers, devices).

## Find what runs

1. Ask the `reader` what the repository deploys and how it runs: services and their entry points, containers and
   their compose or orchestration config, scheduled jobs, background workers, firmware. The release workflows and
   the notes say where it runs.
2. For each long-running part, find its health check, restart policy, resource limits, and where its logs and
   errors go. Note what you can't see from the repository (host configuration, external monitoring) instead of
   assuming it.
3. Look for evidence of past incidents: fix PRs and commits that mention crashes, timeouts, restarts, outages or
   memory; issues with those words (`gh issue list --search`, `gh pr list --search`, read-only). They show which
   failures actually happen here.

## What to check

Only where it bears on a failure that happened or plausibly would, and on how fast it is noticed:

- **Health and restart**: a health check that tests the real dependency path (not just that the process is alive),
  restart policies, start-up ordering between services.
- **Silent failure**: errors caught and dropped, background tasks whose exceptions are never logged, scheduled jobs
  nobody hears about when they fail. Each one found in code is a measured finding; cite the lines.
- **Logging**: whether a failure leaves enough in the logs to diagnose it (context, request or job id, the error
  itself), and whether noise drowns it. Secrets or personal data in logs are always worth reporting.
- **Timeouts and retries**: outbound calls (HTTP, database, external APIs) without a timeout, retries without backoff
  or limit, retries of non-idempotent work.
- **Resources**: memory or disk growth without bounds (caches, queues, log files, temp files), missing limits on
  containers that share a host with others.
- **Alerting**: who learns that it is down or failing, and how. If nothing would tell the owner, that is the finding;
  match what the rest of the estate uses (see the playbook) rather than proposing a new tool.

For each, say what the evidence shows. If an item doesn't apply, skip it; don't list it.
