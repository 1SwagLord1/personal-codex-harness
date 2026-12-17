# Capability map and gaps

[Named baseline](INVENTORY.md) · [Data](INVENTORY.json) · [Candidate evidence](evals/product-writing.md)

The reference is the accepted Harness v1.0 tree. The columns distinguish what is installed from proposals requiring review. The inventory covers user-level discovery in two local clients and the separate session surface. It cannot establish project overlays, access to accounts or successful use of every listed capability.

| Area | Baseline evidence | Gap and smallest useful action |
| --- | --- | --- |
| Execution and delegation | Sol, ultra, Standard, per-agent context, native Goals, compaction, six installed roles | No new role or runtime needed. A fresh worker can lack the parent's context. Pass bounded evidence and the actual source location. Treat a missing result as unresolved. |
| Engineering | Personal Engineering 0.6.0 with 13 methods and a version diagnostic, present in both client lists | The hosted session omits this plugin from its skill list. Check the target client before relying on implicit selection. Keep the existing methods. |
| Evidence and continuity | Native Memory V1, Claude-Mem hooks and project-scoped retrieval, Git, GitHub CLI, CodeGraph and OpenAI Docs | Verify historical claims against the source. Keep private examples out of published fixtures and external research. A catalog entry for another memory service does not establish its use. |
| Distribution | Twelve explicit enables, 25 enabled plugin entries in each local client. The single daily job has component-specific boundaries. | Client and hosted catalogs differ. Use marketplace plus plugin identity and distinguish user choices from platform defaults. Keep the public product pack out of the private plugin distribution. |
| Product Engineering | No active NMT in the baseline. Engineering investigation and requirements work do not decide what customers will switch for. | Prepare [seven original public skills](config/nmt.md) with selective reading, explicit invocation and reviewed revision changes. Restrict the adapted pack to authorized noncommercial use. No automatic global activation. |
| Writing & Documentation | Format and destination tools exist. Archived writing preferences do not supply a current authoring method. | Personal Engineering 0.7.0 adds three independent responsibilities. Draft for a reader with `write`, document an agreed technical contract with `technical-writing` or preserve a supplied author's meaning with `edit`. No routing layer or new communication permission. |
| Security Engineering | Existing policy, permission checks, provenance controls, review, verification and recovery exercises cover parts of the field. | Investigate the bounded candidates below against real gaps. No activation or broad audit in this change. |

## Choosing who owns the decision

- Use `nmt-diagnose` for an uncertain product outcome. A software failure belongs to `diagnose`. A measurement fault can invalidate a product inference.
- Use `nmt-product-requirements` to decide which customer problem and product behavior warrant investment. Use `specify` to clarify observable behavior and `architect` to decide contracts. Technical writing records their decisions and shows open issues.
- Separate a new claim from an edit. A request to polish a report does not authorize creating evidence, changing a decision or contacting someone.
- A simple correction can go directly to its check. No method is an obligatory prerequisite for another.

## Proposed global text for separate review

> For authorized noncommercial product decisions with unresolved customer, market or value questions, prefer the relevant public NMT skill when available. Start with the narrowest useful source. Skip NMT for implementation of agreed behavior. Keep claims tied to evidence and preserve the author's position and uncertainty when drafting or editing. Return human correspondence as a draft only.

This proposal has no effect on the installed policy. The candidate uses explicit invocation. A later policy change would still have to respect the license and client selection controls.

## Security Engineering candidates for the next review

1. **Trust boundaries and threat modeling** for assets, data flows, state ownership and recovery requirements at design time.
2. **Agent permissions and data handling** for delegation, untrusted tool output, allowed destinations and minimum disclosure.
3. **Secret hygiene and privacy** for redaction, logs, synthetic fixtures, memory boundaries and retention.
4. **Supply-chain assurance** for dependency provenance, lockfiles, component inventories, signed artifacts and reviewed updates.
5. **Secure configuration and drift** for expected access scopes and safe defaults across clients and environments.
6. **Security regression and recovery** for permission invariants, safe failure, backup consistency and restore drills.

Select a concrete recurring failure first. Prefer a local control and a regression check when they can enforce the invariant. Evaluate any remaining need for a method against the existing `review`, `verify` and `correct` skills.
