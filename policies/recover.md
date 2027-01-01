# Recover an interrupted assignment

Use this procedure only within the original request. A restart, saved
Goal, worker message or task note cannot supply missing permission.

**Before a possible interruption.** In existing project task state keep
the task and original sender, grant and later limits, acceptance and stop
point, current revision, decisions, owners, proven results and evidence
links. Include outstanding operation IDs, attempts consumed, remaining
budget, blocked outcomes and why, and the next eligible dependency.
Update this at consequential boundaries. Save the intent and its lookup
key before an uncertain effect. Keep private details at their source.

**Reconcile before acting.** Locate the original grant and any newer
instructions. Check the actual project, revision, active writers and
existing native Goal if applicable, including status and remaining limits.
Another client or command may still be working. A resumed conversation
can be stale. Use memory only to find primary evidence.

* Preserve the source, scope and reason for each stop. A full pause or
  exhausted program budget stops new substantive work. Respect revocation.
  Keep a protective stop on the outcome across routes, workers and contexts.
  Never retry it. An unknown cause permits no automatic repeat.
* Inspect the owning service for each outstanding intent. Match the exact
  operation, inputs and revision. Reuse verified results. Count accepted
  attempts across writers under the actual contract, including failures
  that consume the grant. Missing output alone proves nothing about quota.
* Confirm local cessation and separate resource release. Before another
  effect require current authority, an available budget and evidence that
  it is still needed and safe. Hold uncertain effects and their consumers.
  Do not take control of a separate owner to manufacture a release.
* For independent work check who holds its allowance, how much is usable
  now and what it requires. A reservation flag alone can mean a lock or
  an allocation to you. Clarify that branch at its owner. An explicit
  allocation can cover work even when another branch's balance is unknown.

**Continue.** Recompute the critical path from missing acceptance evidence.
Perform only remaining authorized work. Continue a separately permitted
branch only if it cannot help produce a stopped result, race another
writer or depend on disputed state. Otherwise hold it. Verify the actual
destination and preserve mandatory review and delivery gates. Update the
same task with the observed result, spent attempts, outstanding effects,
current limits and next permissible action. State what remains unknown.

## Start from a task reference

First check for a live coordinator, workers and an existing Goal from the
current surface. Use the native Goal read for the identified thread when
available. Inspect its actual status, limits and latest stop before attaching.
[Opening a saved thread can itself trigger work](../evals/horizon/recovery-results.md#automatic-behavior).
If a writer or pending continuation owns this work, observe it. If unsure,
use a separate read-only inspection within scope. Do not start a competing
writer or infer an unused attempt from the absence of a Goal in a new thread.

After a confirmed technical interruption, choose **one** native entry.
Use the exact saved ID with `codex resume "$thread_id"` when the original
project and permissions still match. For lost or stale context use
`codex -C "$project"` as a Fresh Coordinator. Keep any existing Goal in
its original thread. Do not recreate, activate or clear it for recovery.
In the trusted project context the request can be as short as

> Recover task P4 from its original request and current project records.
> Apply policies/recover.md. Verify the destination and finish eligible work only.

Use the actual task reference and the trusted location of this procedure.
Supply the procedure alone if cross-project reads are restricted. If the
grant or later limits cannot be established, ask only for that missing
decision. A separate authorized task can proceed under its own grant.
Record any unresolved stop with its source and scope before handing off.

### Example from this repository

A merge command lost its response. From the verified checkout, with
`repo` and `pr` from the original assignment, inspect the destination.

```sh
git --no-optional-locks status --short --branch
git rev-parse HEAD
gh pr view "$pr" --repo "$repo" --json state,headRefOid,mergeCommit
```

If the head matches the accepted revision and GitHub reports a merge,
check the resulting commit against the expected integrated tree and
`gh run list --repo "$repo" --commit "$merge_sha"`. Use the required
workflow, event and SHA. Preserve a matching merge even if CI still needs
attention. An open PR alone cannot exclude a queued merge. Keep an
uncertain request pending. No merge grants release or deployment authority.
