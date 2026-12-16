---
name: verify
description: Assess whether tests or delivery evidence actually establish a disputed, risky or uncertain engineering outcome. Use for weak checks and completion claims. Skip routine checks with an obvious expected result.
---

# Verify an engineering claim

State the narrowest observable claim the evidence must support. For a small
change, one discriminating check at the affected boundary can suffice.

## Establish an independent expectation

Identify the consumer, conditions, required effect and any effect that must
remain absent. Get the expected result from a requirement, an agreed example,
an invariant or a trusted reference with different failure modes. If the
candidate and the test both use the same helper to compute the answer,
derive a small case by hand or observe the result from a consumer.

## Challenge the check

Choose a plausible wrong result the check must reject. Inspect what actually
ran, including selected cases, skipped paths, discarded inputs and assertions.
Follow an effect through mocks to the boundary the claim refers to.

- For a regression, replay the failing baseline when practical. Otherwise
  exercise a known-bad fixture or a small deliberate fault in isolation.
  Check that rejection comes from the intended assertion.
- Where a guard could reject everything or depend on an implementation detail,
  try a valid alternative too. For a duplicate-delivery check, require one
  visible effect after a retry and a new effect for a distinct request.
  An empty result can satisfy a check that only looks for duplicates.
- If an apparently broken case passes, check whether it actually violates
  the contract. If it does, locate the blind spot before relying on the test.
  Keep the acceptance criterion fixed while investigating.

## Qualify the evidence

Match each result to the revision or artifact that ran, the inputs and the
relevant environment. Follow the build or deployment record where source
and executable can differ. Recheck the affected claim when that link breaks.

Local checks establish behavior under local conditions. CI covers the jobs
that ran on its checkout. Integration needs evidence about the combined
change. An operational claim needs the deployed artifact and an observation
of its effect in the target environment. Only pursue the levels in scope.

Conclude which claims hold, which were contradicted and which remain open.
For an open claim, name the missing observation and the smallest check that
would resolve it. A missing result cannot establish either success or failure.
