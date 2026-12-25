---
name: technical-writing
description: Create or materially revise technical documentation, PRDs, specifications, RFCs, ADRs, READMEs, instructions, engineering reports, issues or pull request descriptions. Skip product discovery and design selection.
---

# Document the engineering contract

Identify the reader, decision or task, document type, and authoritative inputs. Follow project conventions. Scale the document to its use. Do not impose one template on every artifact.

Separate observed current behavior from intended behavior. Distinguish binding requirements, preferences, assumptions, accepted decisions and open questions. Preserve scope, exclusions, dependencies, constraints and ownership. Do not turn a proposal into an approved decision through phrasing.

Keep the full force and scope of each rule when compressing it. Could the example pass while the requirement fails? State the broader invariant and mark what the example leaves untested. Do not assume a proposed right already exists.

Apply overlapping rules to the same concrete actor, action and state. If an accepted source settles precedence, cite it and apply the decision within its stated limits. Keep both rules in effect elsewhere. If the overlap remains unresolved, show the competing outcomes on that input and identify who must decide, if known. Label tests for those outcomes as conditional. Keep acceptance for settled cases separate so examples cannot grant or deny an unsettled right. If a proposed resolution would change a rule, name the affected clause and behavior and mark the change as pending approval.

Make requirements concrete enough to implement or verify. Include examples, failure behavior, compatibility and recovery when they affect the contract. Acceptance criteria should describe observable outcomes. Use normative terms such as MUST only when the document's convention defines them.

For reports, separate observation, inference and uncertainty. For issues and PR descriptions, state the affected behavior, change, verification and remaining limitations. Link claims to authoritative sources where they matter. Never invent results, measurements or citations. Keep technical terms exact and consistent.

In a PRD, connect the agreed user need to outcomes and non-goals. Keep product discovery with the product owner or applicable product method. Leave unresolved intent to `specify` and design selection to `architect`. If two readings conflict, show an example where they differ and mark the decision needed.

An RFC invites a decision through alternatives and tradeoffs. An ADR records status, rationale, consequences and any superseded decision. For architecture explain boundaries and state ownership. For a README or procedure check that a new reader can find prerequisites, follow the path, recognize success and recover from likely failure.

Write idiomatically in the reader’s language. Name the action behind an abstraction. Keep a causal explanation together and cut empty conclusions. Preserve the author’s stance. Drafting never permits sending.

For substantial work, open only the relevant guidance relative to this installed SKILL.md. Use [argument](../../editorial/argument.md) for complex reasoning, product or engineering documents, [research](../../editorial/research.md) for academic work and source synthesis, and [language](../../editorial/language.md) for difficult Russian or English phrasing. Skip extra reads for a straightforward message or correction.

Keep fact-finding with `investigate`, behavior with `specify`, design with `architect` and product methodology with NMT only in its authorized scope. Distinguish evidence, interpretation, hypothesis, plan and decision where the distinction affects meaning. Do not speak for the user or communicate with others.

Give each decision one home. Combine examples with their expected outcomes when separate summaries would repeat the contract. For a strict word limit, aim comfortably below it, include headings in the count and check the final length. Shorten framing before cutting conditions or evidence.

## Completion

A reader can identify what applies, what should happen, how to check it, what is excluded and what remains unresolved. The document's claims do not exceed the evidence.
