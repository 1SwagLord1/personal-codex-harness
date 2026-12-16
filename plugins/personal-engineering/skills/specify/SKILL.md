---
name: specify
description: Turn unclear intent, disputed scope or a proposed solution into observable requirements and acceptance examples. Use for explicit specification requests. Skip clear local fixes and choices internal to an agreed design.
---

# Specify the behavior

Describe who encounters the problem, in what situation, what happens today
and what outcome they need. Separate a suggested implementation from that
outcome. Preserve an explicitly required technology or interface as a
constraint. A useful test is whether another solution would satisfy the user.

## Resolve the differences that matter

Use the request, existing agreements and project terminology first. Identify
what changes, what stays compatible and what falls outside the task. Existing
behavior helps establish the baseline. A defect can also be the reason the
user wants that behavior changed.

Distinguish binding requirements from preferences, uncertain facts and
engineering choices. For an overloaded term, give a concrete case where two
interpretations lead to different outcomes. For example, hiding a record
from one person's view and removing it for everyone differ as soon as a
second person opens the same list.

Resolve factual gaps from the owning source. Choose reversible details using
local conventions and state consequential assumptions. When two requirements
conflict, explain which outcome each sacrifices. Ask only about an unresolved
choice that materially depends on user intent or authority. Offer a specific
recommendation and continue the parts common to the viable answers.

## Make acceptance independent of the solution

Describe the starting conditions, action and observable result. Use concrete
values where they distinguish a correct result from a plausible mistake.
Include a boundary, failure or unaffected case when it changes the contract.
Name effects that must remain absent and how a consumer could observe them.

For a quality target such as speed, establish the workload, comparison and
measurement boundary. Keep an unsupported threshold open. For each material
criterion, ask whether an independent checker could reject a wrong result
without knowing the implementation. Replace hidden design choices with
behavior unless the design itself is required.

## Keep the agreement usable

Use the shortest form that resolves the uncertainty. Reuse the existing
specification or task record where one exists. Clearly separate settled
behavior from open decisions and their consequences. The implementer and
verifier should be able to predict the same result for each example.

Preserve the agreed acceptance criteria, examples and constraints through
implementation and review. If an authorized decision changes them, update
their source and revisit affected checks. A convenient implementation
cannot redefine success.
