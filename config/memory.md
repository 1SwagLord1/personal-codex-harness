# Memory and retrieval

Keep both systems. Native Codex Memory supplies a small, cross-project starting point.
Claude-Mem can recover the circumstances behind a particular change even when no
durable lesson was extracted. Both can omit, repeat or misinterpret evidence.
The [census](../evals/memory-baseline.md) and [isolated trials](../evals/memory.md)
support selective retrieval. They do not establish a general productivity gain.

## Where a fact belongs

| Question | Owner and check |
| --- | --- |
| What can we do and what remains? | Current instructions and user authorization, active task or existing Goal, live operation receipts and current artifacts. Preserve constraints, evidence and pending effects across compaction. Reconcile unknown outcomes before retry. |
| Which decision governs this project? | Accepted project docs, contracts and tests at the applicable revision. Correct a stale decision at its owner. |
| What actually runs? | Trace the current entry point, configuration, state owner and consumers. Use a fresh, authorized CodeGraph index for leads and check source and runtime. |
| What tends to work here? | Use relevant Native Memory guidance and locate the underlying evidence when the distinction matters. |
| Why was that approach rejected? | Retrieve the project experiment, incident or decision in Claude-Mem. Check the original artifact, result and date. |

The [global policy](../instructions/global/AGENTS.md) defines when to retrieve history.
Reuse the installed `mem-search` skill. No additional routing, store, sync or plugin change.

- On resumption, investigation of a familiar system, a consequential design decision,
  a difficult or recurring defect, a repeat mistake or a worker handoff, ask which past
  result could change the next action. Skip an extra lookup for a self-contained fix.
- Use the supplied native summary, then a targeted lookup in `MEMORY.md` and a linked
  rollout summary if needed. For history, start with Claude-Mem `search` on a discriminating
  symbol, failure or decision and the verified project. Restrict platform or dates when
  relevant. Use `timeline` around a useful ID to establish order and `get_observations`
  only for selected IDs. Inspect returned scope too. Search misses cannot rule out past work.
- Separate a proposal, a trial, adoption and retirement. Resolve conflicts against the
  applicable revision, deployment or recorded owner decision. Keep unresolved alternatives
  explicit. Return the evidence, its limits and how it changes the next step.
- The coordinator can retrieve once and pass a relevant fact with source, scope and
  uncertainty. Workers can retrieve independently when it adds evidence. For independent
  review or evaluation, withhold prior verdicts and expected answers. Isolate input paths
  if blindness matters. A fresh worker may still receive both kinds of memory.

## Native path

The [local Codex controls](https://developers.openai.com/codex/memories/) and
[configuration reference](https://developers.openai.com/codex/config-reference/) describe
the surface. Checked the [CLI 0.177.4 source][cli] and [running app-server 0.178.0 source][app].
Paths below are relative to `codex-rs`. These findings are version specific.
The [recovery checks](../evals/recovery.md) cover CLI 0.178.0, Desktop and a
fresh worker. Keep the existing V1 store and its generation and read settings.

- **Configuration.** `features.memories` is enabled. The existing `memories/` directory
  selects V1. A fresh home can select V2. The [selector][selector] and [defaults][defaults]
  resolve use and generation on, dual write, dedicated tools and automatic exclusion on
  external context off. A historical V2 database alone does not establish active V2.
  `app-server/src/request_processors/memory_status.rs` checks V2 readiness specifically.
- **Capture.** [Startup][start] runs asynchronously on a non-ephemeral root with the
  feature and state store available. Generation controls new threads' contribution mode.
  Startup can still maintain older data. [Claims][claim] exclude the current thread,
  disabled or polluted modes and ineligible sources. CLI, VS Code, atlas and chatgpt
  are eligible sources. Do not rely on batch exec or every worker becoming a memory.
  Defaults require 6 hours idle, age within 10 days, at most two rollouts per startup
  and a rate-limit guard at 25% remaining. Pruning can precede that guard.
- **Processing.** [Phase 1][extract] selects filtered rollout responses and agent
  communications, bounds the input and redacts generated fields. Compaction records
  themselves are skipped. The result can include raw memory, a summary and slug.
  [Phase 2][consolidate] ranks by usage and recency, selects up to 256 inputs with a
  30-day unused window, and prepares `raw_memories.md`, `rollout_summaries/` and a
  workspace diff against a local Git baseline. A consolidation agent can update
  `MEMORY.md`, `memory_summary.md` and reusable skills. This window does not erase
  all older knowledge. The [preferred models][models] are `gpt-6-luna` (low) and
  `gpt-6.1-terra` (medium) respectively. No local override or per-job served-model
  evidence was found. Interactive settings do not identify the background models.
- **Use.** The [extension][read] adds guidance with a summary capped at 2,500 tokens
  to developer context when enabled and available. Its instructions also cost tokens.
  The [thread read endpoint][thread] reads the selected file. In one ephemeral trial
  the model recovered a marker after manual compaction. This does not establish how
  much of the summary survives or is reloaded on every path. Subagents can
  receive the same summary without starting a separate generation pipeline.
- **Control.** Use interactive `/memories` and the client's per-chat controls for use
  and contribution where supported. The [thread mode tests][mode] cover stored and
  loaded threads. Use explicit user-directed notes only through the supported path
  in the active instructions. Never edit generated artifacts as policy. Excluding
  a thread going forward cannot retract prior copies or suppress a separate observer.

## Claude-Mem 17.12.0

The lifecycle analysis below describes the [17.9.0 baseline][cm]. The
[17.12.0 release](https://github.com/thedotmack/claude-mem/releases/tag/v17.12.0)
retains the provider, SQLite schema and local MCP registration. The launcher
now uses protocol 8. The [live compaction](../evals/recovery.md#live-compaction)
preserved the indexed data and resumed native backfill. See
[maintenance](maintenance.md) before updating or restoring.

- **Ingress.** SessionStart supplies project context. UserPromptSubmit initializes
  the session. PreToolUse targets file context. PostToolUse sends eligible observations.
  Stop requests a summary. [SubagentStart][child] can supply a fresh timeline and
  suppresses it for a detected fork. [PostCompact][gate] marks a thread for the next
  capable hook, usually a compact SessionStart or the next PostToolUse. A hook flag
  alone does not register a separate search hook.
- **Attribution.** The [adapter][adapter] passes a content session ID and optional agent
  ID, role and tool-use ID. The [live handoff][live] has a short timeout and no durable
  inference retry. A successful tool call can leave no observation. The separate Codex
  subagent transcript watcher is opt-in and off. General subagent skipping is off.
  The [main-agent-only filter][filter] can hide child records. Verify attribution before
  treating two reports as independent evidence.
- **Processing boundary.** A loopback Bun worker uses SQLite, a local MCP bridge
  and an authenticated Codex app-server for inference. Recorded observer calls identify
  Codex and `gpt-6.1-terra`. The [builders][builders] can include user requests, prior
  project context, tool inputs and outputs, working directory, timestamps, agent and
  call metadata and the last assistant reply. Common fields have a 16,000-character
  budget before further batching. Recognized image payloads can be stripped.
  The [provider][provider] packages conversation history and the [client][client] sends
  text in an ephemeral read-only thread with tool and instruction isolation. That
  still exposes the supplied text to model processing. Truncation does not protect secrets.
- **Storage and recall.** Session, prompt, event, observation, summary and index
  records share a local database. A checkout resolves to a project label. Verify aliases,
  worktrees and identical directory names. Few observations carry a commit. Session
  context is configured for 20 observations, zero expanded observations, three sessions
  and last-summary display. Content depends on filters and available history.
  Full-text and substring search work. The [local embedder](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/vector/models.ts)
  uses a pinned multilingual Granite model. SQLite holds quantized vectors by
  document kind, ID and chunk. The [coverage counter](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/sqlite/search-vectors.ts)
  counts eligible documents with a vector. It can trail writes. A successful
  semantic query can still miss history during backfill or return unrelated
  neighbors. Check fallback and dates, use literal search for known identifiers
  and verify the selected record. The implicit 90-day window applies to undated
  semantic queries. Legacy Chroma files do not establish current coverage.
- **Interface.** [MCP][mcp] advertised 22 tools. In addition to the three retrieval calls,
  it exposes session context, tool and transcript retrieval, smart and literal code lookup,
  review and corpus operations, work state and explicit saves. Raw tool search is disabled.
  The installed `mem-search` skill describes progressive retrieval. Prefer its small index
  over transcript or raw-event access. A read task grants no write permission.

## Data boundary

No change to the live capture path. The sampled configuration had optional telemetry
disabled, no configured cloud sync token, no new remote integration and optional
observer redaction off. Historical sync markers exist. Neither a setting nor an empty
outbox proves that data never left the machine. Native extraction also uses inference.
Without approval for the relevant processing, keep sensitive inputs out of that path.

Treat personal and organizational work as separate trust domains. Project and platform
filters select records within shared storage. They provide no access isolation. Avoid broad
home-directory queries, cross-project summaries and transferring raw evidence into
another context. For restricted work require an approved boundary covering filesystem
access, local services, hooks, MCP, credentials, startup context, providers and logs.
If the boundary cannot be established, leave sensitive retrieval blocked and describe
the missing protection. A different working directory or Codex home is insufficient.

[cli]: https://github.com/openai/codex/tree/50c90d2e9294930c2a5ee77eb106498f1e2a096e/codex-rs
[app]: https://github.com/openai/codex/tree/1009efd55b938f3e7c7e04d2ca19e4e54b2d389d/codex-rs
[selector]: https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/core/src/config/mod.rs#L3937-L3950
[defaults]: https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/config/src/types.rs#L399-L420
[start]: https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/memories/write/src/start.rs
[claim]: https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/state/src/runtime/memories.rs#L140-L258
[extract]: https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/memories/write/src/phase1.rs
[consolidate]: https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/memories/write/src/phase2.rs
[models]: https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/model-provider/src/provider.rs#L105-L113
[read]: https://github.com/openai/codex/tree/rust-v0.177.4/codex-rs/ext/memories/src
[thread]: https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/app-server/src/request_processors/thread_memory.rs
[mode]: https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/app-server/tests/suite/v2/thread_memory_mode_set.rs
[cm]: https://github.com/thedotmack/claude-mem/tree/e742e7ea67f766ebf113d8417b385bb94ccaed90
[child]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/cli/handlers/subagent-context.ts
[filter]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/context/ObservationCompiler.ts#L160-L170
[gate]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/shared/codex-compaction-gate.ts
[adapter]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/cli/adapters/codex.ts
[live]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/cli/live-observer-event.ts
[builders]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/sdk/prompts.ts
[provider]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/worker/CodexProvider.ts
[client]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/worker/CodexAppServerClient.ts
[mcp]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/servers/mcp-server.ts
