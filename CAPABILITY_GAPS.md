# Capability map and gaps

[Named baseline](INVENTORY.md) · [Data](INVENTORY.json) · [Product and writing trials](evals/product-writing.md)

The reference is Harness v1.1 qualification after the accepted security selection. The columns distinguish what is installed from proposals requiring review. The inventory covers user-level discovery in two local clients and the separate session surface. Only the authorized Harness root and selected account permissions were checked. See [access and scope](INVENTORY.md#scope-and-access) for limits.

| Area | Baseline evidence | Gap and smallest useful action |
| --- | --- | --- |
| Execution and delegation | Sol, ultra, Standard, per-agent context, native Goals, compaction, six installed roles | No new role or runtime needed. A fresh worker can lack the parent's context. Pass bounded evidence and the actual source location. Treat a missing result as unresolved. |
| Engineering | Personal Engineering 0.7.0 with 13 engineering methods, three writing methods and a version diagnostic, present in both client lists | The hosted session omits this plugin from its skill list. Check the target client before relying on implicit selection. Keep the existing methods. |
| Evidence and continuity | Native Memory V1, Claude-Mem hooks and project-scoped retrieval, Git, GitHub CLI, CodeGraph and OpenAI Docs | Verify historical claims against the source. Keep private examples out of published fixtures and external research. A catalog entry for another memory service does not establish its use. |
| Distribution | Twelve explicit enables, 25 enabled plugin entries in each local client. The single daily job has component-specific boundaries. | Client and hosted catalogs differ. Use marketplace plus plugin identity and distinguish user choices from platform defaults. Keep the public product pack out of the private plugin distribution. |
| Product Engineering | [Seven NMT entries](config/nmt.md) active for explicit noncommercial use. The single daily job detects upstream changes. | Keep activation separate from detection. The author addresses internal use of the unmodified pack on a company’s own product. Commercial use of local adaptations remains out of scope. |
| Writing & Documentation | All three entries in Personal Engineering 0.7.0 are visible to both local clients. | Draft for a reader with `write`, document an agreed technical contract with `technical-writing` or preserve a supplied author's meaning with `edit`. No routing layer or new communication permission. |
| Security Engineering | [Gitleaks 8.30.1 and OSV-Scanner 2.8.0](config/security.md) installed locally. Seven offline archives. [Controlled results](evals/security.md#activation-checks) include a missed Git read and a coverage control. | Check actual input coverage and database freshness. Codex Security reached OpenAI but the provider rejected the request. Threat modeling, live diff and fix checks remain unqualified. Keep the plugin disconnected. |
| Restricted work | A disposable local profile denied sibling access, writes and loopback on a synthetic fixture. | The ordinary session retains broad filesystem access. Drive has an app-level override and broad read/write grants. Isolate inputs before review. No access settings changed. |

## Choosing who owns the decision

- Use `nmt-diagnose` for an uncertain product outcome. A software failure belongs to `diagnose`. A measurement fault can invalidate a product inference.
- Use `nmt-product-requirements` to decide which customer problem and product behavior warrant investment. Use `specify` to clarify observable behavior and `architect` to decide contracts. Technical writing records their decisions and shows open issues.
- Separate a new claim from an edit. A request to polish a report does not authorize creating evidence, changing a decision or contacting someone.
- A simple correction can go directly to its check. No method is an obligatory prerequisite for another.

## Proposed global text for separate review

> For authorized noncommercial product decisions with unresolved customer, market or value questions, prefer the relevant public NMT skill when available. Start with the narrowest useful source. Skip NMT for implementation of agreed behavior. Keep claims tied to evidence and preserve the author's position and uncertainty when drafting or editing. Return human correspondence as a draft only.

This proposal has no effect on the installed policy. The active pack uses explicit invocation. A later policy change would still have to respect the license and client selection controls.

## Additional integrations

No new integration is proposed for activation. Versions below identify the [official catalog snapshot](https://github.com/openai/plugins/tree/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins). Its authentication policies describe install or first-use prompts. Hosted permission lookup returned no installed match for any of the five requested names.

| Area | Current route | When to revisit |
| --- | --- | --- |
| AI Engineering | The existing OpenAI Docs MCP passed search and fetch. SDK and API work can stay in the target project. | OpenAI Developers 1.2.3 adds Platform workflows, Agents SDK guidance and local key setup. Authentication on install and key handling need a specific provisioning requirement. |
| UI/UX | Use project components and reproducible browser tests. | Build Web Apps 0.1.2 adds React, shadcn, Supabase and Stripe workflows on demand. Revisit for that stack. Figma 2.0.20 adds remote design reads and writes with OAuth on install. Adopt only for an authorized design source. |
| Research | Existing web search, source retrieval and investigate support public evidence. | No general connector gap emerged. A specific model or dataset search could justify the [Hugging Face MCP](https://huggingface.co/docs/hub/agents-mcp). No matching official plugin was identified in the checked catalog. |
| Data Engineering | Python, local dependency tools and spreadsheet capabilities support bounded analysis. | Prefer project-owned SDKs and local datasets. Reconsider a remote Hub or data service only with defined data classes and an account boundary. |
| Observability | Use supplied diagnostics, authorized CI logs and existing local tools. Full Xcode profiling was unavailable. | Sentry 0.1.2 uses a hosted MCP with authentication on install. Issue and trace access adds value for a connected project but can expose production data. No production query was made. |

[Claude-Mem selection](config/claude-mem-skills.md) now exposes four names locally. The 30 exclusions leave vendor files and MCP access intact. Recheck new names and memory quality after vendor updates. The running hosted session retained its earlier catalog.

## Security Engineering priorities

1. **Trust boundaries and threat modeling** for assets, data flows, state ownership and recovery requirements at design time.
2. **Agent permissions and data handling** for delegation, untrusted tool output, allowed destinations and minimum disclosure.
3. **Secret hygiene and privacy** for redaction, logs, synthetic fixtures, memory boundaries and retention.
4. **Supply-chain assurance** for dependency provenance, lockfiles, component inventories, signed artifacts and reviewed updates.
5. **Secure configuration and drift** for expected access scopes and safe defaults across clients and environments.
6. **Security regression and recovery** for permission invariants, safe failure, backup consistency and restore drills.

Select a concrete recurring failure first. Prefer a local control and a regression check when they can enforce the invariant. Evaluate any remaining need for a method against the existing `review`, `verify` and `correct` skills.
