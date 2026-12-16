# Native Codex runtime

[runtime.toml](runtime.toml) contains the settings this harness manages.
Rechecked the effective settings on macOS with CLI and daemon 0.178.0 and
Desktop 26.1212.42035. Its vendor-bundled server identifies as 0.178.0-alpha.5.
Both client paths retained Sol and `ultra` without a service tier override.
The original model and context experiments below used CLI 0.177.4 and the
0.174.0-alpha.17 bundled server. See the [update checks](../evals/recovery.md).
Check the [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
and the active account's model catalog when changing versions.

## Selection

| Setting | Observed default | Choice and rationale |
| --- | --- | --- |
| Primary model | The catalog prefers `gpt-6.3-astra` | Use `gpt-6.2-sol` by default. Astra remains available for explicit selection. |
| Reasoning | `low` on Sol | Select `ultra` for proactive native delegation. Sol resolves it to `xhigh` for ordinary inference. |
| Subagents | Follow the parent on the tested path | Set Sol and `ultra` explicitly so choosing Astra for a thread still gives it Sol workers. |
| Service tier | No preference | Keep Standard by omitting `service_tier`. Both clients reported a null tier. |
| Context per agent | 500,000 on Sol | Set 256,000. Both clients reported 243,200 usable tokens for each parent and worker after the 5% reserve. |
| Native memory | Off in the CLI feature registry | Keep it enabled for continuity between sessions. |
| Idle sleep | Off | The experimental switch held a macOS idle-sleep assertion during an active terminal turn and released it afterward. |

Keep the native compaction threshold. With no numeric override, the calculated
trigger is 90% of the configured window (256,000 × 0.9 = 230,400 tokens).
The explicit `total` scope counts the entire active context of each agent
independently. The harness sets no shared token budget. Short tests verified
the usable window without triggering compaction. Sol retains its catalog
limit of 10,000 tokens per tool result in history.

Sol selects native multi-agent V2 without a feature override. In both clients
a new thread selected Sol and `ultra`, delegated a calculation and used the
result. The spawn event reported Sol and the resolved effort `xhigh`. A separate
CLI test with an Astra parent also produced a Sol worker. Leave concurrency,
depth and Goals at their native defaults. Use a regular thread for Goals.
Idle-sleep prevention cannot recover an interrupted process or a closed laptop.

## Apply

1. Check `codex --version` and `codex debug models`. Confirm that the account
   supports Sol, `ultra` and the requested window without a default priority tier.
2. Back up `$CODEX_HOME/config.toml` (normally `~/.codex/config.toml`).
   Merge the four top-level keys before the first table. Remove any previous
   top-level `service_tier` and `model_auto_compact_token_limit`. Merge the
   `[agents]` and `[features]` entries into their respective tables. Preserve
   all unrelated keys, especially permissions, project trust and hooks.
3. Open a fresh session with `codex --strict-config`. Check `/status`, delegate
   a small calculation and confirm the result. Check active profiles and client
   selections for overrides if the defaults differ. A resumed thread can retain
   its previous selection. To roll back, restore the saved values and start
   a new session.

The plugin updater only manages the installed plugin. Runtime changes are manual.

Source for CLI 0.177.4 covers [effort resolution](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/protocol/src/openai_models/reasoning_effort.rs),
[context accounting](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/protocol/src/openai_models.rs#L577-L599),
[worker settings](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/core/src/agent/child_config.rs#L137-L176)
and [delegation mode](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/core/src/session/multi_agents.rs#L101-L136).
