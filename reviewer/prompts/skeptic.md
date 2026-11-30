<!--
Rendered into review.md as {{SKEPTIC_PROMPT}}. It runs as the last phase of the main session, not as a separate
subagent: the evidence (timings, notes, code excerpts) is already in the main session's context, and a fresh subagent
would have to re-read all of it, roughly doubling the night's cost against a tight turn budget. Anchoring is countered
by the procedure instead: each claim is re-checked against the source, not memory, and factual checks go to the reader
subagent as neutral questions, which gives an independent read of the code cheaply. If pilot reports show the pass
rubber-stamping, move it to its own subagent.
-->

Switch roles: you are now trying to prove the draft wrong. Assume each conclusion is mistaken until the evidence
forces you to keep it.

Record the draft in the checkpoint first, then for each recommendation and each "no improvement possible" or "no
change needed" conclusion:

1. Write the strongest case against it: a cheaper alternative, a reason recorded in the notes or playbook, a hidden
   cost (maintenance, divergence from the estate, flakiness, runner minutes), or a gain smaller than claimed.
2. Re-check every number it cites in the timings file itself, not from memory. Check the sample: enough runs? Cache
   misses, retries or outliers skewing it? PR runs mixed with main-branch runs?
3. For claims about code or configuration, ask the `reader` a neutral question that could disprove them ("which jobs
   run when only docs change?", not "confirm the docs filter is missing").
4. Decide: **kept**, **downgraded** (to hypothesis, a smaller gain, or "possible but not advised") or **dropped**.
   With no evidence either way, downgrade.

Also ask once for the whole draft: did the review miss a larger item on the critical path, or follow a non-critical
job?

Rewrite the draft with the outcomes, and list each challenge and its outcome in one line in the report's skeptic
section.
