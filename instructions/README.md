# Global engineering policy

[AGENTS.md](global/AGENTS.md) is the source for the user's Codex home. The
[repository rules](../AGENTS.md) govern work on the harness. Native
[instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
also reads files below the repository root when starting in a subdirectory.
The [local override](global/AGENTS.override.md) keeps the candidate out of
that chain while editing it, even before review. Never copy the override home.

## Install after review

Merging a PR does not change the live policy. After separate authorization,
use a clean checkout of the accepted GitHub `main` and an authenticated GitHub
CLI. Supply the full **main commit** you intend to install, including the
merge commit when applicable. Check the destination first.

```sh
printf '%s\n' "${CODEX_HOME:-$HOME/.codex}"
accepted_main='REPLACE_WITH_THE_ACCEPTED_MAIN_SHA'
bash scripts/install-global.sh "$accepted_main"
```

Replace the placeholder with the SHA. The script checks GitHub's main tip,
fetches only the policy at that immutable revision and refuses a global
override or symlinked target. It verifies a private backup before replacing
an existing file by rename. Identical content needs no new backup.
Run with no concurrent edits to the destination.

Start a fresh session outside a project to verify the global rules. With
Codex CLI 0.177.4, `codex debug prompt-input` shows the local instruction
chain. Keep its output private. To roll back, restore the printed backup to
the same home as `AGENTS.md` and start a fresh session. For a first install,
move the installed file aside. Plugin updates never run this procedure.

Run `python3 -I tests/test_install_global.py -v` to reproduce the CI checks.
They run the installer in temporary homes with a local substitute for
`gh`, a restricted command path and no inherited credentials.

## Design choices

- The user's acceptance boundary determines when to stop. A direct fix can
  finish with one focused check. A rollout needs evidence from its target.
- The policy asks for an independent expected result and a plausible failing
  case. This catches tests that repeat the implementation's assumptions.
- A checkpoint preserves decisions, authority sources and uncertain effects.
  Checking the destination on recovery avoids duplicating an external action.
- A worker can contribute evidence without inheriting every permission.
  The parent owns integration. The user retains human communication.
- Mechanically enforceable constraints belong near the fault. The global
  text carries judgment that applies across repositories.

The design draws on the lab constitution, execution and recovery policies,
playbooks, assurance, improvement and architecture review. It adopts
caller-focused design and public behavior checks from Matt Pocock Skills,
root-cause diagnosis from Superpowers, scope discipline from Ponytail,
evidence-based review from ECC and change impact analysis from Trail of Bits.
[pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)
informed the recurrence rule. None is a runtime dependency.

## Engineering principles

Each row identifies where the principle is applied. A named project, skill,
agent or mechanism owns the conditional detail. This map neither installs
those capabilities nor adds instructions to the global prompt.

| Principle | Global decision | Owner of conditional detail |
| --- | --- | --- |
| EP-01 Authority | Verify the actual sender and grant at the action | Runtime permissions and identity controls |
| EP-02 Communication | Create authorized technical artifacts without personal messages, support requests or mentions | User handles colleagues and support |
| EP-03 Write boundaries | Separate each consequential permission | Repository protections and deployment controls |
| EP-04 Outcome | Work through the agreed, observable result | Project defines the target |
| EP-05 Blockers | Verify the dependency and continue independent work | Task owner records the missing proof |
| EP-06 Proportion | Start simple, combine or compare methods when uncertainty warrants it, adapt to evidence | Skills supply applicable techniques |
| EP-07 Working path | Prove a safe route through a real entry point | Project integration tests |
| EP-08 Originals | Preserve local changes and inspect the diff | Version control, isolated workspaces and backups |
| EP-09 Shared decisions | Record consequential tradeoffs at the owning source | Project design record |
| EP-10 Review scope | Bind independent review to the revision and material contract | A qualified subagent can review unless the user or project names a required reviewer or owner |
| EP-11 Credentials | Check approved access for the role and destination before requesting more | Credential store and provisioning owner |
| EP-12 Acceptance | Derive the expected result independently | Contract owners and test fixtures |
| EP-13 Diagnosis | Reproduce and challenge the suspected cause | Debugging skill and regression suite |
| EP-14 Test first | Where practical, confirm the expected regression failure before fixing it and a pass afterward | Project mandates or a test-first skill |
| EP-15 Review | Check specification, applicable standards and material risks, prioritizing correctness, failures and consumers over style | Project standards and specialist review rubrics |
| EP-16 Consumers | Trace ownership, affected paths and compatibility | Project migration and consumer checks |
| EP-17 Experiments | Compare under stable conditions | Evaluation skill owns metrics, budgets and controls |
| EP-18 Durable facts | Keep decisions in the owning source | Project navigation and superseded records |
| EP-19 Recurrence | Repair the cause locally, propose testable environment improvements and retain only supported lessons | Local types, lint and tests enforce invariants. Global policy changes need separate authorization |
| EP-20 Delegation | Own the critical path and integrated result while delegating bounded work | Agent roles and resource isolation |
| EP-21 Handoffs | Coordinate directly, reconcile evidence and advance the next useful action | Native channels and task owners |
| EP-22 Continuity | Reconcile the checkpoint and pending effects | Task state and target system receipts |
| EP-23 Goals | Require explicit direction and respect lifecycle | Native goal controls |
| EP-24 Sources | Distinguish evidence, reports and hypotheses | Research skill owns source qualification |
| EP-25 Counting | Validate units and duplication on a sample | Analysis tooling owns counter semantics |
| EP-26 Diagnostics | Preserve signal, exit status and missing evidence | Tool output limits and artifact handling |
| EP-27 Retrieval | Retrieve decision-relevant context, preserve evidence and reuse established facts while current | Tool selection and skill triggers |
| EP-28 Memory | Verify historical facts and respect write scope | Native memory and approved provider controls |
| EP-29 Writing | Preserve meaning, attribution and certainty | Writing skill owns audience and register |
| EP-30 Product decisions | Tie the decision to user need and evidence | Project or product skill owns prioritization and demand tests |
| EP-31 Specialist checks | Require evidence from delegated work | Specialist agent owns domain criteria |
| EP-32 Local authority | Follow applicable project gates | Project owners define allowed actions and evidence |
| EP-33 Work state | Separate task progress, memory and delivery | Native task state or approved project tracker |
| EP-34 Graphs | Check index freshness and verify leads at source | Optional index adapter owns coverage and refresh |
| EP-35 Operational admission | Verify the artifact and separate operational authority | Project runbook, isolation and execution controls |
| EP-36 Human decisions | Preserve human-owned transitions | Project workflow and designated decision maker |
