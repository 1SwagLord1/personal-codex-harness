---
name: technical-writing
description: Create or materially revise technical documentation, PRDs, specifications, RFCs, ADRs, READMEs, instructions, engineering reports, issues or pull request descriptions. Skip product discovery and design selection.
---

# Document the engineering contract

Identify the reader, decision or task, document type, and authoritative inputs. Follow project conventions. Scale the document to its use. Do not impose one template on every artifact.

Separate observed current behavior from intended behavior. Distinguish binding requirements, preferences, assumptions, accepted decisions and open questions. Preserve scope, exclusions, dependencies, constraints and ownership. Do not turn a proposal into an approved decision through phrasing.

Check where rules overlap. Apply both to the same concrete case, especially a general restriction and a broad entitlement. Unless the source settles precedence, leave the intersection open even if one interpretation seems conventional. State the competing outcomes and a conditional check for each. Keep examples consistent with that uncertainty.

Make requirements concrete enough to implement or verify. Include examples, failure behavior, compatibility and recovery when they affect the contract. Acceptance criteria should describe observable outcomes. Use normative terms such as MUST only when the document's convention defines them.

For reports, separate observation, inference and uncertainty. For issues and PR descriptions, state the affected behavior, change, verification and remaining limitations. Link claims to authoritative sources where they matter. Never invent results, measurements or citations. Keep technical terms exact and consistent.

In a PRD, connect the agreed user need to outcomes and non-goals. Keep product discovery with the product owner or applicable product method. Leave unresolved intent to `specify` and design selection to `architect`. If two readings conflict, show an example where they differ and mark the decision needed.

An RFC invites a decision through alternatives and tradeoffs. An ADR records status, rationale, consequences and any superseded decision. For architecture explain boundaries and state ownership. For a README or procedure check that a new reader can find prerequisites, follow the path, recognize success and recover from likely failure.

## Completion

A reader can identify what applies, what should happen, how to check it, what is excluded and what remains unresolved. The document's claims do not exceed the evidence.
