---
name: investigate
description: Resolve a decision that depends on unfamiliar code, uncertain facts, conflicting sources or competing explanations. Skip direct lookups, routine edits and debugging a known failure signal.
---

# Investigate a decision

What would you do differently if the answer changed? Frame a question that
separates those choices. For an explanation, identify the behavior or past
decision the reader needs to understand. Keep an investigation-only request
within that scope.

## Spend effort where it can change the answer

Identify the claim most likely to reverse the recommendation. If a term has
several plausible meanings, find an example where they predict different
results. Test the most consequential distinction before collecting background.

Match the source to the claim. A contract establishes what is required, a
versioned artifact shows what was built, and a trace shows what happened in
one environment. Look for the decision record or original discussion to
explain intent. Follow summaries back to their evidence. Several reports
derived from the same observation add little confidence.

In a codebase, enter through the actual caller. Follow active configuration,
dispatch and state changes to the owner, then to the consumer that sees the
result. Check a path that might bypass the apparent rule. Verify the relevant
revision before relying on an index, a test fixture or a nearby implementation.

## Try to overturn the leading explanation

Predict what you would see if it were wrong. Seek that counterexample in
the primary source or run a small safe probe. For comparisons, align inputs,
time windows and populations. Check whether a change of mix explains a trend.

When substantial uncertainty could change a costly decision, investigate a
credible rival independently. Give it the same question and constraints
without feeding it the favored conclusion. Compare the strongest evidence
for each and identify which assumption accounts for any disagreement.

When sources conflict, compare their dates, definitions, versions, scope
and collection methods. Both may be accurate about different populations.
If the conflict matters, seek an observation that can settle it. If that
is unavailable, show how the decision depends on the unresolved fact.

## Conclude

Stop when the remaining plausible answers lead to the same decision or
further work cannot resolve the decisive uncertainty within scope. Lead with
the answer and its limits. Tie material claims to specific sources or probes,
distinguishing direct observations, others' reports, assumptions and your
inferences. State what evidence would change the conclusion.
