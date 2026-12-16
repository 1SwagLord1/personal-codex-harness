---
name: architect
description: Design or evaluate a shared interface, state owner, persistent format or consequential system boundary. Skip local changes that fit existing contracts. Keep unrelated redesign outside the task.
---

# Design from the caller

Start at a real use site. Sketch what a caller supplies, what it can rely on
and how it handles failure. Try the sketch with a consumer that has different
constraints. If both would need the same private knowledge, move that
decision behind the interface. Preserve genuine differences between callers.

## Place responsibility

Trace reads, writes and handoffs. Name the authority for each fact, who may
change it and the invariant each transition must preserve. Explain where
the invariant holds across partial failure, retries or concurrent actions
when those can occur. Distinguish derived views from authoritative state.

Hide decisions likely to change together. Count everything callers must
learn, including ordering, configuration and recovery. A short signature
that leaks a protocol still imposes a large burden. Keep meaningful failure
semantics visible.

Mentally delete a proposed layer. If the work vanishes, omit it. If policy,
coordination or consistency logic spreads across callers, keep that
responsibility together. Account for protection or compatibility a thin
boundary may provide even when it contains little code.

## Compare credible options

Start with the smallest extension of the current design that could work.
When the choice is consequential and uncertain, develop a materially
different alternative. Seek independent sketches if anchoring could lock
in an expensive mistake. Give each the same caller examples and constraints.
Compare failure behavior, ease of change, migration and operating cost.
Choose a coherent design and explain the tradeoff that decided it.

Look beyond direct references. Follow stored records, old readers, queued
work and external consumers where relevant. Identify what breaks during
mixed-version operation, who migrates first and whether rollback still works.
Keep the change within the requested boundary.

## Challenge the decision early

Which assumption, if false, makes this choice untenable? Name a result that
would rule it out. Use an existing consumer, representative old data or a
disposable prototype to test that assumption when permitted. A stand-in
cannot establish behavior it merely assumes.

For material contract decisions, get independent review of the proposed
revision before dependent implementation. Give the reviewer the invariant,
hardest caller and evidence to challenge. Respect any designated owner.
If the assumption or contract changes, reopen the affected decision.

When implementation is in scope, prove a thin path from the real entry
point through the state owner to an observable result before expanding
parallel work. Exercise the consequential failure path. For design-only
work, describe that check and identify what remains unproven.

Leave a decision a consumer can use, including the owner, contract,
compatibility consequences and evidence. Make open risks and review
status clear enough to distinguish a proposal from a validated design.
