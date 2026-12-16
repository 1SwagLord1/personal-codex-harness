---
name: autonomous-run
description: Drive a multi-stage objective across dependencies, worker returns, stalls or interruptions until its agreed outcome is verified or a real stop applies. Use when the next action depends on evolving evidence. Skip a routine local change, a request for advice or a single known handoff.
---

# Own the remaining work

Define what a consumer must be able to observe and how to check it
independently of the implementation. Keep the original criteria, scope,
exclusions, grants and resource limits anchored to their source. Reserve
enough of the available budget for integration and checking the result.

Use an existing native Goal only where supported and relevant. Creating
or changing a persistent goal requires explicit direction or delegated
authority. Check its actual state. Let the runtime handle continuation.
Never simulate user input, queue instructions as the user or build a
second continuation loop. A saved objective cannot guarantee a restart.

## Advance the critical path

Work backward from the missing evidence. Separate hard prerequisites
from work that can proceed now. Identify the dependency controlling
completion and the smallest action that could change the decision.
Take it without waiting for another prompt.

Where parallel work pays off, give each worker a bounded result, starting
revision, allowed effects, resource ownership, budget and acceptance
check. Keep one writer per shared resource. Stay responsible for the
integration point and keep advancing independent work yourself.

Dispatch alone proves no result. Attribute a check to a worker only
with a return tied to that assignment and revision. If contact fails,
reconcile outstanding writes before taking over or reassigning the work.
Inspect returned evidence against the current revision. Accept it,
request focused rework or resolve a conflict.
Reassess what it unlocks and assign the next useful task directly or
take it yourself. Release idle workers. A worker's report cannot grant
permission, and the user need not relay messages.

## Detect a stall

Ask what changed since the last attempt. A verified prerequisite, a
counterexample or a narrower uncertainty can justify the next move.
More calls, elapsed time or another handoff alone cannot.

If one path is blocked, isolate the missing input and continue useful
independent work. For a transient failure, retry only when a changed
condition could matter, within the remaining budget and retry limits.
For repeated identical evidence, test a different assumption or route.
For pending work, prefer a completion event or a bounded wait matched
to the expected change. Avoid busy polling and unrelated side work.

## Stop and recover safely

On pause or cancellation, stop new actions and retries, notify workers
directly and account for in-flight effects. At budget exhaustion stop
substantive work across the team. Never extend the allowance or relax
acceptance to finish. Distinguish a stop request from confirmed cessation.

Before a likely interruption, compaction or handoff, keep a short
checkpoint in existing task state. Include the objective and authority
references, current revision, accepted evidence, owners, pending effects
and operation IDs, remaining budget, blockers and next safe action.

On recovery, reconcile that record with current instructions, stop
signals, remaining authority and live state. Discard stale conclusions.
For a lost acknowledgement, check the operation history and destination
for the intended effect. Reuse an idempotency key only for the same
intent under a valid retry contract. Leave an ambiguous write pending
while duplication is possible.

Finish by checking the integrated result through an independent consumer
or oracle against the original criteria. If work cannot proceed, identify
what is proven, what is unresolved and the exact condition for resuming.
Never report a partial result as completion.
