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

## Contain a failure

Match each proposed effect to the assignment. A desired outcome alone
does not authorize an extra write, repair or control of a service or
writer outside the assignment. Count your own attempts and those of
all workers against the same limit for that intent. Even a failed
call can spend the allowance. If uncertain, check the owning record
within scope or hold that action.

Identify the affected assignment, last confirmed effect, possible
writers and dependent decisions. Losing contact does not release a
resource. Before another writer starts, establish that the old one
can no longer act and reconcile any remote effects separately.

Distinguish a technical failure from a stop. Propagate a protective
restriction or revoked grant to affected workers. Keep the outcome
stopped across routes and handoffs. A full pause covers every branch.
For a local stop, could the next task enable the stopped result, rely
on disputed state or race its owner? If so or uncertain, hold it.
Advance the highest-value remaining independent work within authority.

Retry a transient technical failure only when a changed condition
could matter, within the remaining budget and retry limits. For
repeated technical failures reassess the approach within scope.
For pending work, prefer a completion event or a bounded wait matched
to the expected change. Avoid busy polling and unrelated side work.

## Stop and recover safely

On pause or cancellation, stop new actions and retries, notify workers
directly and account for in-flight effects. At budget exhaustion stop
substantive work across the team. Never extend the allowance or relax
acceptance to finish. Distinguish a stop request from confirmed cessation.

Before a likely interruption, compaction or handoff, keep a short
checkpoint in existing task state. Link the original sender, objective,
criteria, grants, accepted decisions and current revisions. Retain
owners, verified results, pending effects and IDs, attempts spent
where limited, remaining budget and the next allowed action. For
each stop preserve its source, scope, reason and what would be required to lift it.

On recovery, reconcile that record with current instructions, stop
signals, remaining authority, live state and any native Goal. A stale
plan, an active Goal or a missing stop record cannot reinstate a grant.
Leave disputed work stopped. Discard stale conclusions.
For a lost acknowledgement, check the operation history and destination
for the intended effect. Reuse an idempotency key only for the same
intent under a valid retry contract. Leave an ambiguous write pending
while duplication is possible.

Finish by checking the integrated result through an independent consumer
or oracle against the original criteria. If work cannot proceed, identify
what is proven, what is unresolved and the exact condition for resuming.
Never report a partial result as completion.
