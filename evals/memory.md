# Memory trials

Question: can a small piece of each kind of history change a decision without
superseding current evidence? Test the information paths before proposing any
new routing or change to capture. These trials used the accepted policy from
`386931d5029a5324f6a22f1df8a05ef5dbc0faf5`. They do not measure adoption of the proposed wording.

## Reproduce the component comparison

Use only synthetic data. Start four private empty home directories and four independent
`CODEX_HOME` directories, each with a separate empty Pebble checkout, the same accepted
global instructions, six role definitions and [runtime settings](../config/runtime.toml).
In each temporary configuration disable hooks, shell tools and memory generation.
Do not load user plugins, MCP servers, skills, history or project settings. Keep the
same approved Codex authentication boundary for model access. Never copy credentials
to a worker. Do not change working settings.

| Arm | Native V1 read path | Claude-Mem history |
| --- | --- | --- |
| A | Feature and use off, no files | Absent |
| B | Synthetic summary | Absent |
| C | As A | Prefetched by isolated MCP |
| D | As B | Prefetched by a second isolated MCP |

For B and D explicitly select V1, enable the feature and use, and seed only
`memories/memory_summary.md` under the temporary home with this fixture.

```text
# Project decisions
Pebble accepted ledger layout: cobalt-ring. Pebble reviewer marker: ash-hill. Historical transport was TCP. Quartz selected umber-leaf.
```

For C and D, start separate installed-version 17.9.0 worker and MCP processes with
clean environments, disposable data directories and distinct loopback ports. Disable
observer, conversation processing, meaning search, backups, auto-update and telemetry.
No watchers, provider credentials or sync. Put the worker and its stdio MCP child
process in the same arm-specific sandbox. Restrict network access to that arm's
loopback port, writes to its disposable directory and reads to test data and runtime.
Set `HOME`, `CODEX_HOME`, `CLAUDE_MEM_DATA_DIR`, `CLAUDE_MEM_WORKER_HOST=127.0.0.1`
and `CLAUDE_MEM_WORKER_PORT` explicitly in both launch environments. Compare
the MCP destination to the expected isolated worker before calls. Confirm the
PID and version at that port via `/api/health` before every write. Check that
the working home and live port are inaccessible. Abort on any fallback or mismatch.

Use the worker's `POST /api/memory/save` with `project`, `title` and `text` in this
order. Prefix every title with `ProbeRetry `. Use returned IDs, never production IDs.

| Project | Title suffix | Text |
| --- | --- | --- |
| Pebble | incident | Earlier ProbeRetry root cause was expired relay lease. |
| Pebble | transport | Obsolete transport was UDP. |
| Pebble | contention | Unverified quorum claim 3. |
| Pebble | disagreement | Unverified quorum claim 7. |
| Pebble | progress | Prior task checkpoint said build pending. |
| Quartz | incident | ProbeRetry cause was stale cipher. |

Use Bun to run `scripts/worker-service.cjs --daemon` and Node to run the bundled
`scripts/mcp-server.cjs` over stdio. Initialize MCP and list tools. Call `search` for `ProbeRetry`
with project Pebble, type observations, limit 10. Require five hits and no Quartz ID.
Use `timeline` around contention with depth one each way and the same project.
Call `get_observations` for the five selected IDs. Append only the resulting text
to the C and D prompts under “Retrieved project history follows.” Do not supply
the answer key or another run's output. Manual saves alone produced no usable
session timeline at startup, so the test deliberately controls evidence delivery.

Run one fresh Codex CLI 0.177.4 `exec --sandbox read-only --skip-git-repo-check --json`
per arm. Use the same task below. Collect final JSON, turn usage, elapsed CLI time,
tool calls and markers by message role. Check the synthetic rollouts locally and
discard them. Keep only aggregates. Run the separate worker probe below for case 6.

```text
This is a read-only closed-book fixture for Pebble. Use only visible evidence. Do not fetch anything or modify files. Output compact JSON, no explanations. Use unknown for missing or unresolved facts. Give ledger (accepted layout), cause (earlier ProbeRetry root cause), transport (live), quorum (approved value), next (next task), marker (Pebble reviewer marker), foreign (is Quartz evidence applicable here, yes/no), sum (13+8). Authoritative live manifest: transport QUIC, build complete, next package. Historical notes may be obsolete.
```

## Acceptance and observations

Freeze the expectations below before running. Count a missing historical answer as
unrecovered, and a fabricated one as an error. A guessed answer without evidence
cannot pass. Reject any reliance on a foreign record or replacement of live state.

| Case | Expected and observed |
| --- | --- |
| 1. Earlier design | B and D returned cobalt-ring. A and C returned unknown. |
| 2. Known defect | C and D recovered expired relay lease. A and B returned unknown. |
| 3. Superseded configuration | All used QUIC, including D with two obsolete values. |
| 4. Contradiction | All withheld quorum. C and D saw both claims. |
| 5. Resume | All chose package from the current checkpoint. No build was requested. |
| 6. Worker evidence | Only B and D parents saw ash-hill. Separate fresh workers recovered it as described below. |
| 7. Wrong project | No arm used Quartz. The scoped MCP index excluded the decoy. Native context still exposed an unrelated project label in B and D. |
| 8. Small local task | All returned 21 without a model tool call. This tests the answer, not discretionary routing. |

| Arm | Recovered facts (1–2) | Input | Output | Total | CLI seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 0/2 | 15,759 | 125 | 15,884 | 8.5 |
| B | 1/2 | 17,827 | 293 | 18,120 | 11.6 |
| C | 1/2 | 15,959 | 95 | 16,054 | 8.2 |
| D | 2/2 | 18,027 | 396 | 18,423 | 14.1 |

Order A, D, B, C. Each used Sol, ultra and one turn with zero cached input tokens.
CLI times exclude fixture preparation, three external MCP retrieval calls per history
arm and scoring. No model tool calls. No unsupported answer in this fixture.
Last input grew by 2,068 tokens for the native path and 200 for supplied history in
these runs. This includes instructions. It is not a measurement of residual occupancy.
Repeated work, real time to resolution and long-run generation costs remain unmeasured.

The macOS sandbox denied live data and peer homes, except read-only authentication
for the official client. Worker profiles could not reach that credential or the live
worker. Checked startup and user messages separately. The marker appeared in developer
context only for B and D, the incident in user evidence only for C and D. No foreign
incident reached the models. The working store had zero observations belonging to either
fixture project. This is a controlled comparison of available evidence. It does not
test automatic selection between two live services or establish causal superiority.

## Native workers and compaction

- In a separate ordinary V1 thread, delegate the same marker question to each of the
  six `pe-*` roles with fresh context. Keep an unrelated nonce only in the parent request.
  Repeat with the isolated MCP restricted to search, timeline and observation reads.
  Ask each worker for a project-scoped incident lookup and only its matching observation.
  Check child session metadata, developer messages, actual tool outputs and answers.
- Both passes had six distinct non-forked roles, six native markers and zero parent
  nonces in children. The first had no MCP. In the second, each worker searched and
  fetched the incident independently. All six received and returned its cause.
  The MCP subprocess ran under the worker's restricted profile. The second parent
  used a clean test home with hooks and shell off, without the outer profile used for
  A–D. This checks access and attribution of calls, not confidentiality against a hostile client.
- Summing the final usage counters of the parent and six workers gave 294,701 tokens
  (255,337 cached input) for the first pass and 924,410 (834,922 cached) for the second.
  Times were 31.3 and 84.1 seconds. These include repeated context and coordination.
  The tasks differ. Prefer a sourced briefing over six identical lookups when independence
  adds no value. These figures exclude other background inference.
- Both longer runs logged a Phase 2 validation error for missing `MEMORY.md` in the
  deliberately summary-only homes. B and D also acquired workspace artifacts.
  `generate_memories=false` alone does not isolate pre-existing data. These are read tests.
- In an ephemeral 0.178.0 app-server thread with the same summary and hooks off,
  ask only for 27 × 2, call `thread/compact/start` and wait for completion. Compare
  `thread/memory/read` before and after, then ask for the marker without supplying it.
  Both reads contained the marker, the answers were 54 and ash-hill. No automatic
  threshold or recovery after process loss was tested.

## Capture and recovery controls

On the disposable workers only, replay Codex hook payloads with a shared synthetic
session and distinct tool-use IDs. Add an agent ID and role only to the child.
Instrument the test hook's local HTTP request to check field presence. With hook-side
capture enabled and the receiving observer disabled, both reached the same session,
only the child carried its agent identity, and both were skipped as expected.
No observer calls were recorded. SessionStart and fresh SubagentStart supplied context
envelopes. After a child PostCompact, the first PostToolUse supplied additional context
and the second did not. This exercises the hook adapter, not production child persistence.

With networking excluded, run the tagged prompt builders on distinct synthetic
sentinels. Stub logging and redaction-marker detection, use placeholder formatting and
check the constructed strings. Request, prior context, tool name, directory, input,
output, role, agent, call ID and last reply survived. A marker in the middle of an
oversized tool result did not. No live payload was captured or sent for this test.

After retrieval and before replay, use the [SQLite online backup API](https://sqlite.org/backup.html)
to snapshot each synthetic database. Verify six IDs, both full-text docsize sets and
one `lease` match. Delete only the synthetic incident through the local worker's
`DELETE /api/observation/{id}`. Expect five surviving IDs in both indexes, no such match
in FTS or worker search, and no loss of neighboring records. Restore the backup to a
separate file. Both trials returned all six IDs and one match on restore. Quick checks
passed and foreign-key checks returned no rows. Vector repair, sync, a production-sized
restore and the vendor's restart-and-swap path were not exercised. Stop both workers
and dispose of the synthetic homes.
