---
name: correct
description: Prevent a recurring class of engineering mistakes or address a consequential near miss with a durable safeguard. Skip one-off fixes, wording corrections and failures whose mechanism is still unknown.
---

# Prevent a repeat

Use this when the task is to change what will happen on the next similar
attempt. Keep immediate repair separate from the decision to generalize.

## Identify the common mechanism

Compare the smallest useful set of incidents, rejected changes or corrections
with a nearby legitimate case. What condition allowed each mistake, which
invariant was lost and why did existing feedback miss it? Similar symptoms
can have different owners. Multiple reports of one event do not prove recurrence.

Trace the tempting wrong action through the interface, example or default
that made it easy. State a prediction about another instance the same change
would prevent. A serious near miss can justify a scoped safeguard on its
own. If the evidence only supports a local repair, keep it local.

## Choose the narrowest reliable intervention

Find the owner that can distinguish the bad case from a valid neighbor.
Prefer a change that covers all affected paths with little ongoing upkeep.

- Remove a competing source of truth, expose one safe operation or make the
  invalid transition unrepresentable in the interface or type.
- For a recognizable construction error, use a focused static check that
  points to the supported alternative. For a bad outcome, test the invariant
  where callers observe it. Surface a hidden failure where recovery is possible.
- If judgment is essential, improve the misleading example or decision aid
  at the point of use. Replace obsolete guidance instead of accumulating rules.

For example, when two workflows keep dropping new fields during export,
check who owns the field list. A shared exporter may remove the drift.
Keep intentional differences such as redaction explicit and test them.

## Prove prevention and preserve the lesson

In isolation, replay a real prior mistake or its minimal equivalent. Show
the old route allowed it and the proposed change rejects it for the intended
reason or makes it impossible. Try a different instance of the class and a
valid alternative likely to be caught by an overbroad rule. Check that the
ordinary workflow actually reaches the safeguard. Narrow it if it obstructs
legitimate work. Distinguish a proposal from an installed, exercised control.

Keep the verified invariant, scope and evidence with the owning project.
Use authorized memory only for a durable lesson that applies beyond it.
If storage or implementation is outside scope, return the proposed change
and its test to the owner. This skill grants no authority to alter global
instructions, evaluation criteria or security settings.
