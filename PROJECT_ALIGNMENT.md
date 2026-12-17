# Project alignment for Harness v1.1

**Decision requested** — review the six proposed root files and one clarification below. They are scoped to their owners. No proposal has been applied. No project patch, private instruction or corporate procedure is part of this repository. A private crosswalk and separate per-owner drafts stay outside working trees. The [workspace register](WORKSPACE_INVENTORY.md) identifies locations and [cleanup plan](CLEANUP_PLAN.md) defines separate approvals.

## What was observed

Codex CLI 0.178.0 was exercised locally with `codex debug prompt-input` in fresh, network-disabled sandbox processes. The tests used the installed CLI binary, a disposable home, the accepted global text, the actual project paths read-only and scratch writes only. They matched the observed root trust entry where applicable without importing the live profile. No project code, hooks, remote model requests, memory queries on project data or builds were needed.

Of 97 final scope records, three were held before rendering because of local configuration or hooks (G050, G053 and G1147). The other 94 rendered the expected global and selected project text in order across 93 distinct working directories. P18 also served as a repeated worktree control. In 93 renders the text matched directly. In the remaining P14 docs render all 156 nonblank lines matched and the ordered comparison passed after whitespace normalization. A synthetic parent, child and override control included the intended text and excluded the shadowed file. At P07 the real guard beside the canonical policy was selected. At P37 all four local skill paths appeared both at root and below it.

These are fresh native startup-input checks. They do not prove a live model's compliance, tool authorization, worker health or the effective service environment of every session. Vendor trees and identical worktree variants were not each started. The map distinguishes structural evidence from launch observations. No project trust was granted or changed.

[Native discovery](https://developers.openai.com/codex/guides/agents-md/) selects the global override before the regular global file. The global override was absent. From the Git root toward the current directory, each level contributes at most one nonempty instruction file. The override wins over the regular name and any configured fallback. Closer rules refine the applicable scope. The default project instruction budget is 32 KiB. No global custom fallback was needed. Outside a repository, check the working directory itself. A separate Git root starts its own chain. A parent document outside that chain cannot be relied on to carry restrictions. Other clients' files and historical references alone do not activate Codex policy.

## Capability and authority key

**H** means the [v1.1 inventory](INVENTORY.md) is the expected user baseline, subject to project scope, host and authorization. Its 41 active skills include 17 from Personal Engineering 0.7.0, seven explicit public NMT skills, four Claude-Mem skills and 13 platform skills. The six accepted roles remain explorer, architect, implementer, diagnostician, reviewer and verifier with the `pe-` prefix. The accepted [inventory data](INVENTORY.json) names the MCP surfaces and actions. OpenAI Docs is configured. CodeGraph, Gitleaks and OSV-Scanner resolve through X018. No service access was inferred from a registration.

The active global file, six role definitions and maintenance implementation matched accepted sources. The configuration and policy checksums remained unchanged across the marketplace refresh. Sol, ultra, 256,000 per agent, default Standard, unrestricted sandbox and never-ask policy remain as configured. Native memory is enabled. Claude-Mem stays on 17.12.0 with 30 qualified disabled skill selectors. The memory mechanism, history and v1.1 search evidence are carried forward. No fresh capture or ranking claim is made. Codex Security qualification remains deferred. No blocked operation was repeated.

* **H** includes Native Memory for durable experience and Claude-Mem for scoped recall. Neither grants authority. An isolated review must be kept free of prior conclusions.
* **R** means respect the project's existing access, data and provider boundary. Do not assume any H capability, external service, global memory route or model is approved for restricted material. Keep private decisions and local commands with their owner.
* **F** retains project-specific restrictions on funds, keys, operational state, worktrees, PRs, independent review and artifact admission. A technical change, green CI, review or skill invocation confers no operational authority.
* **I** denotes passive supporting materials, managed tools or embedded repositories. Read the local contract in the selected checkout before any use. Do not impose a parent policy, trust level, hooks or role set on them.

Use writing methods for a genuine drafting or editing need. NMT remains explicit, noncommercial and limited to product uncertainty. Gitleaks requires redacted outputs and controlled inputs. Keep private dependency checks offline. No check, product method or external service becomes a universal stage.

## Readiness map

READY means the observed entry point has sufficient project direction for scoped development. It does not certify a clean checkout, delivery or operational readiness. NEEDS_ALIGNMENT means a focused change is proposed. BLOCKED refers to a particular ownership, evidence or authority boundary. ARCHIVE_CANDIDATE does not authorize removal. Commands are candidate checks identified from existing manifests, documentation and test layout, not executed project tests. Use only a permitted fixture or offline environment.

| Location | Status | Baseline and actual entry points | Limits and next check |
|---|---|---|---|
| P02 | BLOCKED | I. Root and child rendered global only | Unversioned materials. Confirm the owner and canonical source before project rules or moves. |
| P03 / G001 | READY | H. Root policy also reached the source subtree. CLI examples and another client's skills are separate | Keep the local CLI name and compatibility. Check `npm test` on the owned revision. Preserve edits and both remotes. |
| P04 | BLOCKED | R. Parent text appeared at the parent, dropped in a non-Git child and did not flow into separate roots. G002 and G003 had their own text | Keep owner-specific checks local. Resolve missing entry gates before restricted execution. G050 and G053 were held. |
| P05 | BLOCKED | R. Container global only. G073, G074, G076 and G078 selected their own files. G077 had no project text. Nested rules observed | Reconcile the owning boundary for each root and the seven out-of-scope paths. Use owner-approved diagnostics only. |
| P06 / G079 | NEEDS_ALIGNMENT | H. Root and source global only. The docs subtree selected local instructions. Other client settings include two MCP descriptors and path references | I1. Confirm a local fixture and `python -m pytest tests/unit`. No live import. |
| P07 / G080 | READY | H. Repository root and child selected project rules. The policy-source subtree selected its override | Keep the current checkout and guard. Use `ruby scripts/validate.rb` and `bash scripts/verify-install.sh` for relevant changes. |
| P09 | NEEDS_ALIGNMENT | H with private data controls. Global only. Other client guidance exists | I2. Verify syntax and a synthetic report. No live database. |
| P10 / G081 | NEEDS_ALIGNMENT | H + F. Global only at root and child. Earlier guidance is client-specific | I3. Protect B0146 and submodules. Use `python -m pytest tests/unit` on fixtures. |
| P11–P13 / G087 | NEEDS_ALIGNMENT | H + F. All three roots and source children had global text only | I4 once in the canonical branch. Verify `npm run typecheck` and `npm run test:unit`. Keep P12's link to P11 intact. |
| P14 / G088 | NEEDS_ALIGNMENT | H. Global only at root and tests. Docs added a local file | I5. Verify the affected `python -m pytest tests` subset with temporary data. Resolve the remote delta independently. |
| P15 | BLOCKED | I. Container with residual data | Identify ownership before any disposition. No project instruction proposed. |
| P16 | BLOCKED | I + F. Container global only. Its linked checkout belongs to G1143 | Keep T1863 and resolve its operation reference with the owner. |
| P17 / G1143 | READY | H + F. Root, nested directory and representative linked scopes selected project rules. Eight distinct root text variants across 228 checked paths | Preserve the contract in each checkout. Use `bun run typecheck` and focused `bun test` on safe fixtures only. Ownership exceptions below remain blocked. |
| P17 / G124 | BLOCKED | I + F. The copied root rendered global text only | T0210 is a heavily changed copy with overlapping registrations. Preserve the whole store and reconcile ownership first. |
| P18–P36 | BLOCKED | H + F. All 19 roots selected their own instructions | Blocked for consolidation. 17 path collisions. P23 and P24 still need owner disposition. P30 has an operation marker. Use the P17 checks only on an owned checkout. |
| P37 / G125 | NEEDS_ALIGNMENT | H + F. Root and source selected the same policy plus four project skills | I6. Keep the approved path and one-package design. Check a targeted `cargo test --locked --offline` only when local inputs are ready. Active processes and two local tips preclude cleanup. |
| P38 / G126 | NEEDS_ALIGNMENT | I. Global only at the collection root. 40 nested repositories have separate owners | I7. Verify references, gitlinks and path resolution. No blanket build or checkout update. |
| X013 / X063 | BLOCKED | H + F for linked projects only. Representative linked policies and G1151/G1152 selected their own text | Resolve permissions and ownership through the existing owners. No release, live operation or reconfiguration. |
| X032 / X033 / X040 | BLOCKED | I. Earlier client and skill sources. G1147 held. G1148 and G1149 rendered global only | Preserve author changes and check actual client dependencies. Do not activate any source. |
| X034–X038 | ARCHIVE_CANDIDATE | I. Standalone trial data | Only batch A after acceptance and a verified recovery route. |

P01 and P08 are workspace support files. All other X entries are owner-managed resources in the [location register](WORKSPACE_INVENTORY.md#location-register). Embedded libraries, references and marketplace copies remain I with REVIEW for any proposed use as a primary checkout.

## Dependency and conflict decisions

* P03 names the CLI it develops. A removed global integration does not obsolete a source project. Keep its own guide. In P17, older methodology names point into existing design and handoff paths. Do not rewrite the paths, revive an old plugin or import a second orchestration policy.
* P37 refers to three short skill names also present in Personal Engineering. Their project definitions and a local release skill were visible. Preserve the local authorities and qualify the intended source. No evidence that an invocation selected the wrong skill.
* P06 and P14 have scope gaps. Do not promote an entire docs document to global scope. Keep the narrower text and add only root-specific entry guidance. Treat references to shared state or client tools as project evidence, never authority.
* P04 and P05 contain independent sources, examples and other-client material. Static hits for earlier tools, runtime or alternate workflow language require an owner decision at the actual entry point. Do not execute a discovered configuration to test its authority. Where an approved parent gate is missing from a child repository, the proposed local change is an owner-verified reference to the current governing document and the existing stop condition. Leave provider, review, Git and release requirements intact. No restricted text is included here.
* A focused check of 211 tracked manifest, workflow and entry-point files across ten personal checkouts found a retired method in a comment in P11–P13 and historical document references in P17. P17 also has an absolute reference to a configuration location. No verified executable dependency on the retired methods emerged in this sample. Dynamic, ignored and external references remain unproven.
* P12 depends on P11's installed modules. P06 client settings depend on P06's path. P37 deliberately names its checkout. P38 contains two references into P10. X014 refers to X001 and X013. X030 refers to X041. X031 refers to X003, X012 and X018 and still mentions previous client tools. Do not edit startup files, revoke settings or rename any of these locations as part of this review.
* X001 points into X018 for NMT. X018 also holds the current analysis and security CLI entry points. Preserve the targets, public canon and explicit selection. X008, X013, X043 and X057 cover the memory, plugin, policy, recovery and update paths. A marketplace copy or another client's configuration does not establish a loaded Codex plugin or MCP.
* No verified conflict requires switching models, changing authority, merging memories or overriding the accepted global policy. Preserve stricter rules. Avoid extending the Harness catalog into a repository merely because a tool exists.

## Proposed text for independent acceptance

Each item is a separate owner decision. The following English fragments are sanitized review text. Apply no changes from this report. Use the owning project and its normal review process after acceptance.

### I1 · P06 · Add a root file for ingestion and queries

```markdown
# Ingestion and queries

Start with the README and the command in `src` that owns the requested operation.
Trace ingestion through persistence to the query result. Keep database writes behind the existing storage interface.
Use synthetic records and an isolated database for integration checks. Keep live accounts, exports and credentials outside fixtures.
Run the relevant `python -m pytest tests/unit` cases in the locked environment.
For an ingestion change, demonstrate replay and failure handling before claiming a successful import.
Keep the instructions in `docs` scoped to that directory. Report the checked revision and distinguish local checks from a live import.
```

### I2 · P09 · Add a root file for the reporting utility

```markdown
# Local reporting

The Python entry point owns report generation. Treat the input SQLite database as read-only.
Check syntax with `python3 -I -B -m ast <script.py>` and discard the syntax tree output.
Compare a small synthetic report against known totals, including the empty case.
Keep source records and generated reports private. Preserve the original script before an authorized change because this directory has no Git history.
```

### I3 · P10 · Add a root file for the earlier service

```markdown
# Earlier service generation

Use this checkout's README, design records under `docs` and command entry points. Keep its storage format and contract assumptions separate from later generations.
Preserve existing capital, key custody, review, worktree and release controls. Do not sign, submit, fund or operate a live service under a development assignment.
Use disposable data and `python -m pytest tests/unit` for the affected behavior.
Check persistence across a restart when changing state. Keep local-only commits and nested repositories intact.
Tie review evidence to the exact branch and artifact. Operational admission remains a separate decision.
```

### I4 · P11 · Add once at the primary application root

```markdown
# Application and companion checkouts

Use the package manifest, lockfile, `src` entry points and tests at the assigned revision.
Trace input through the owning handler to its observable output. Preserve existing state ownership and retry behavior.
Check which checkout owns the dependency directory before installing dependencies. Never replace a companion's linked files.
Use `npm run typecheck` and the affected `npm run test:unit` cases with synthetic inputs.
Keep live endpoints, keys, signing and deployment outside local validation. Preserve the owner's branch, independent review and admission boundaries.
Report the changed checkout and revision. Integrate changes through the owning branch instead of copying them across worktrees.
```

### I5 · P14 · Add a root file for the HTTP service

```markdown
# HTTP service

Use the route contract, persistence layer, `pytest.ini` and the relevant tests as the starting points.
Keep status codes, response shape and stored state consistent across success and failure.
Point tests at a disposable SQLite database and run the relevant `python -m pytest tests` cases.
Check the returned response and the resulting state. Preserve the separate guidance under `docs`.
Do not start a live service, replace a working database or treat a local test as deployment evidence.
```

### I6 · P37 · Insert after the existing line that selects project skills

```markdown
Here, `investigate`, `verify`, `review` and `release` refer to the definitions in this checkout's `.agents/skills/` directory. For a general Personal Engineering method, name its plugin explicitly. The project still governs the assigned checkout, independent review, artifact admission and operational authority.
```

### I7 · P38 · Add a root file for the reference collection

```markdown
# Reference collection

Use the collection README as the index. Check each reference against the owning source and recorded revision.
The outer repository owns the index. Nested checkouts retain their own history, licenses and contribution rules.
Check `git status --short` and `git ls-files --stage` at the intended root before changing links or recorded revisions.
Validate changed references without running downloaded code. Report missing targets explicitly.
Do not update a nested checkout, copy private material into an example or publish a reference change without the corresponding assignment.
```

## Verification after any accepted project change

In a separate test, each of the seven draft fragments was rendered in a disposable Git fixture at its root, a child with a synthetic local instruction and a sibling without that instruction. All 21 input checks passed, including child exclusion from the sibling and parent ordering. These controls check placement. They do not execute a project or validate an owner decision.

Use the actual owner checkout. Compare the root, a relevant child and a sibling outside the changed scope in fresh restricted prompt renders. Confirm the global file, nearest precedence, instruction length, expected local skills and any exclusions. Check an existing restriction that must remain unchanged. Review the project diff for unintended changes and run only the relevant project test on approved data. Stop on any disagreement about the owner, provider, authority or live dependency. Keep the implementation and PR in the owning project.
