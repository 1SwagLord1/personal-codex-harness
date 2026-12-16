---
name: diagnose
description: Isolate the cause of an unexplained failure, intermittent defect or performance regression. Skip when the cause and remedy are already clear or only the strength of the evidence is in question.
---

# Diagnose a defect

Find the decision or state transition that explains the symptom. Stop at
diagnosis when that is the requested outcome.

## Get a signal that distinguishes the failure

Pin down the caller, expected result and observable difference. Keep the
trigger, starting state and affected build together. Drive the real entry
point when possible. Check that the failure has the reported signature.
A setup error or a different exception can make a reproducer look convincing.

Compare with a nearby working case. Shrink the input or path while the same
failure persists. Keep the original case for the final check. If a smaller
test bypasses the failing boundary, use it only to investigate that component.

- **Intermittent failure.** Pair failed and successful traces under matched
  conditions. Compare event order, shared state, timing and seeds. Force a
  suspected ordering with a controlled pause or replay when safe. Count
  failures over comparable attempts and check whether instrumentation changes
  the odds. A clean rerun alone says little.
- **No safe live reproduction.** Use a sanitized trace, a saved input or a
  known-good revision. Trace the required preconditions through the actual
  code. Separate what the code permits from what the incident evidence shows.
  Identify the observation that would distinguish the remaining explanations.

## Separate competing causes

For each plausible mechanism, predict an observation that would contradict
it. Choose a low-cost probe where the predictions differ. For a missing event,
for example, correlate the producer's handoff with the consumer's receipt
before changing either. Check that the probe itself can see a known event.

Trace back from the first observed divergence. Was the incoming state valid?
If so, find the handler that mishandled it. Otherwise locate the producer
that broke the invariant. Change one causal condition where practical and
check whether the failure follows it. Retire contradicted explanations and
their speculative changes. If probes stop separating causes, revisit the
assumed contract, the signal or an unobserved boundary.

## Close the investigation

Explain the trigger, mechanism and resulting symptom, including contrary
evidence. If authorized to fix it, repair the shared cause, check sibling
callers and retain a regression case at the boundary that exposed it. Replay
the original scenario and the nearby working case under comparable conditions.
Remove temporary probes. If confirmation remains unavailable, report the
strongest supported conclusion, residual uncertainty and next decisive check.
