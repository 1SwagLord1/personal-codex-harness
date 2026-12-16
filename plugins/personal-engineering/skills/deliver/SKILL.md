---
name: deliver
description: Complete an authorized delivery through a PR, merge, build, release or deployment. Use to check review and CI before acting, verify a rollout at its target or resume an interrupted operation. Skip review-only requests and routine local edits with a direct check.
---

# Deliver to the agreed boundary

Name the last result the user needs and the observation that would prove
it at the intended destination. Work backward to the first unmet dependency.
Compare the request with current state. Reuse completed work that still
applies. A local artifact or an open pull request can be the whole result.

Use known read-only operations to discover state. Resolve ambiguous
commands from documentation or source before invoking them. Never
include a possible write in a batch of inspection commands.

Before a write, identify the exact missing effect and the grant covering
it for this actor and destination. Treat edit, commit, push, open a PR,
merge, build, release, deploy and operate as separate decisions. For
example, permission to merge does not authorize creating a PR to check
its status. Omit customary steps that the outcome and project rules do
not require. Leave human decisions, statuses and communications untouched.

## Advance the critical path

Check the live source and base, applicable review, required CI jobs and
other project conditions. Identify what each result covered, including
whether a job tested the head or a proposed merge. Pending, skipped and
failed checks cannot establish a required pass.

If the revision or base moved, compare the affected code, dependencies,
build inputs and tests. Identify which conclusions still hold. Renew
invalidated evidence and follow mandatory re-review and CI rules even
for apparently equivalent changes. Use an expected revision guard where
available. Confirm what actually landed before using it downstream.

Take the next required, authorized action through the existing workflow.
Follow pending checks to a result, resolve failures within scope and
continue once prerequisites hold. Stop at the agreed boundary even when
another action is available.

## Bind a release to its target

For an artifact, link the integrated source and build inputs to a trusted
build record and immutable artifact identity. Compare the digest or
equivalent identifier with what the destination actually serves. A tag
can move and a rebuild can produce different bytes.

Before a consequential rollout, establish the last known good state,
failure signals and a usable recovery path. Check whether stored data
will remain compatible. Pause expansion on a mismatch. Recover only
within authority and confirm the restored behavior.

After deployment, check the active version and configuration on the
intended target. Exercise the requested behavior through a representative
consumer. Distinguish a partial rollout from full coverage and a successful
control-plane operation from a working result.

## Resolve uncertain effects

If confirmation is lost, keep the operation ID, intended inputs and target.
Inspect the destination and operation history. Account for in-flight work,
partial effects and delayed visibility. Resume from the first missing
effect. A missing receipt alone cannot establish that nothing happened.

Repeat a consequential operation only when authorized and safe under the
destination's retry contract. Reuse the original idempotency key for the
same intent where supported. If duplication remains possible, leave the
operation pending and identify what would resolve it.

Report the furthest confirmed result with its revision, artifact or target
evidence as applicable. Disclose unexpected effects and any recovery.
Separate unmet conditions from unknown effects.
For a blocked delivery, state the dependency, its owner and the next
permitted step.
