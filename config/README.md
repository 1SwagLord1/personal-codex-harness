# Native Codex runtime

[runtime.toml](runtime.toml) contains the settings this harness manages.
Tested with Codex CLI 0.177.4 on macOS. The bundled 0.174.0-alpha.17
app server also loaded the settings and selected the same model, effort and tier.
Check the [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
and the active account's model catalog when changing versions.

## Selection

| Setting | Observed default | Choice and rationale |
| --- | --- | --- |
| Model | `gpt-6.3-astra` | Pin it because the effort mapping and maximum window below depend on this model. |
| Reasoning | `medium` | `ultra` enables proactive delegation. The tested catalog maps it to `xhigh` for inference. |
| Service tier | No preference | `fast` requests `priority`. It can consume more quota. |
| Context | 272,000 | 872,000 is the catalog maximum. A short turn reported 828,400 usable tokens after the 5% reserve. |
| Native memory | Off in the CLI feature registry | Keep it enabled for continuity between sessions. |
| Idle sleep | Off | The experimental switch held a macOS idle-sleep assertion during an active terminal turn and released it afterward. |

Keep the model's automatic compaction and tool limits. The base compaction
threshold is 90% of the window (784,800 tokens, total scope). The catalog
allows 10,000 tokens per tool result in history. A larger window can delay
compaction. The smoke test did not measure long-context accuracy or latency.

The model selects native multi-agent V2 with four slots including the primary.
A worker inherited the same model at `xhigh`. Keep those defaults and native
Goals. Use a regular thread for Goals. Ephemeral threads lack persistent history
for goal storage and full-history forks. Idle-sleep prevention cannot recover
an interrupted process or a closed laptop.

## Apply

1. Check `codex --version` and `codex debug models`. Confirm the model, effort,
   tier and maximum window are available to the account.
2. Back up `$CODEX_HOME/config.toml` (normally `~/.codex/config.toml`).
   Merge the four top-level keys before the first table. Merge the two flags
   into the existing `[features]` table, creating it only if absent. Preserve
   all unrelated keys, especially permissions, project trust and hooks.
3. Check `codex features list` and open a fresh terminal session with
   `codex --strict-config`. The catalog can select V2 even when the explicit
   `multi_agent_v2` flag is off. Check `/status`, then delegate a small calculation
   and confirm the result. To roll back, restore the saved values and restart
   the session.

The plugin updater only manages the installed plugin. Runtime changes are manual.

Source for CLI 0.177.4 covers [effort resolution](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/protocol/src/openai_models/reasoning_effort.rs),
[context accounting](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/protocol/src/openai_models.rs#L577-L599)
and [multi-agent defaults](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/core/src/config/mod.rs#L2998-L3011).
