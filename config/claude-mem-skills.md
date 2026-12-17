# Claude-Mem skill selection

**Proposal only.** Both local clients still list all 34 skills from Claude-Mem 17.12.0. The evidence is the installed skill text and native discovery. No operational workflow below was invoked to test removal. [Complete qualified names](../INVENTORY.md#local-skill-discovery) use the `claude-mem:` prefix.

## Keep four entries

| Skill | Value and limit |
| --- | --- |
| `mem-search` | Project-scoped historical lookup. Start with the index and fetch only material observations. |
| `how-it-works` | Explain capture, retrieval and storage. Confirm behavior against the running version. |
| `backup-setup` | Inspect snapshot status and support recovery. Creating schedules and restoring data require explicit operational scope. |
| `codex-setup` | Troubleshoot Codex integration when requested. Its capture test can create observations. Use isolated data for trials. |

Only `mem-search` is part of the ordinary retrieval path. The other three support maintenance. Capture, injection and indexing use the worker, hooks, MCP and underlying stores independently of the size of the skill menu.

## Propose hiding these 30 entries

| Skills | Reason |
| --- | --- |
| `2026`, `timeline-report`, `weekly-digests` | Optional retrospectives. Broad history reads, derived narratives or files. |
| `agent-cost-report`, `owner-goals`, `request-progress` | Transcript, prompt and conversation analysis. Broader private scope, pricing estimates or historical intent. |
| `knowledge-agent`, `handoff` | Useful on request. Derived corpora or handoff files create additional copies and freshness obligations. |
| `smart-explore`, `pathfinder`, `learn-codebase` | Structural navigation overlaps CodeGraph and investigate. Mapping and full-source reading can be expensive. |
| `standup`, `what-the`, `design-is` | Cross-worktree status, explanations and design checks overlap targeted investigation, writing or review. |
| `make-plan`, `do`, `build` | Alternate planning and execution chains overlap implement and autonomous-run. |
| `babysit`, `childhood` | Extends work into PR monitoring, follow-up changes and post-release verification. Prefer bounded deliver. |
| `build-and-release`, `release`, `version-bump` | Release and publication workflows, including a Claude-Mem maintainer-specific procedure. |
| `oh-my-issues`, `ccs-align` | Backlog mutation or seat-specific synchronization and writes outside the current task. |
| `mode-creator`, `set-mode` | Install or switch observation modes and write configuration. |
| `cloud-sync`, `gbrain`, `screenpipe`, `wowerpoint` | Remote sync, ingestion, expanded audiovisual history or document transfer to NotebookLM. Each changes the data boundary. |

## Supported selector and rollback

[Codex skill settings](https://developers.openai.com/codex/skills/#enable-or-disable-local-codex-skills) accept one `name` or absolute `path` per `[[skills.config]]` entry. The last matching entry wins. Prefer the qualified name after checking for collisions. A path inside a versioned cache can expire during an update. A selector controls availability in that client. It cannot revoke tool permissions, block direct file reads or guarantee behavior in a hosted session.

The selector test used a **synthetic plugin** in a disposable home. Create a local marketplace with plugin `fixture` and two ordinary skills `quiet` and `visible`. Confirm both enabled with `skills/list`. Add the following to the disposable config and start fresh clients.

```toml
[[skills.config]]
name = "fixture:quiet"
enabled = false
```

CLI 0.178.0 and bundled app-server 0.178.0-alpha.5 both reported `fixture:visible` enabled and `fixture:quiet` disabled. Refreshing the local plugin with `codex plugin add` from manifest 1.0.1 to 1.0.2 preserved that outcome. A local directory marketplace has no Git upgrade operation. This tests selector persistence across a cache refresh. The Claude-Mem updater itself was untouched.

If approved later, back up user configuration, inspect existing selectors, change only the reviewed names and restart. Compare enabled names after updates and check worker health, hook registration, MCP and one authorized retrieval. Revert only those entries if discovery or retrieval regresses. Keep vendor files and the normal update path intact.
