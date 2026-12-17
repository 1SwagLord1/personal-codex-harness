# Tool catalog

Use the narrowest interface that answers the question. The [local comparison](../evals/tooling.md)
explains the choices and what the tests missed. [Maintenance](maintenance.md)
records each update owner and the [tested versions](../evals/recovery.md).

| Task | Default and setup | Limits |
| --- | --- | --- |
| Source and history | Git 2.54.0 and ripgrep 16.0.0 from the existing developer tools and Codex path. Use `git grep` if `rg` is absent. | Check untracked files separately with Git. Include config, registration and generated entry points where relevant. |
| GitHub | [GitHub CLI](https://cli.github.com/) 2.96.0 with existing account access, plus Git for transport. | Check identity, destination and revision before writing. No additional GitHub MCP registration. |
| Symbols and cross-module impact | [CodeGraph](https://github.com/colbymchenry/codegraph/releases/tag/v1.6.7) 1.6.7 CLI, installed below. | Local, opt-in per worktree. Confirm consequential edges and missing consumers in source. |
| Secret hygiene | [Gitleaks 8.30.1](security.md#local-installation) standalone, trusted built-in rules and full redaction. | Separate file and Git history coverage. Withhold raw output, including metadata. |
| Dependency inventory | [OSV-Scanner 2.8.0](security.md#local-installation) standalone, seven public ecosystem archives. | Private work uses `--offline`. Refresh archives separately. A version match leaves reachability open. |
| OpenAI product and API references | [OpenAI Docs MCP](https://developers.openai.com/learn/docs-mcp/) via the native fragment below. Hosted service reported 1.0.0 and can change. | Public queries only. Use anchors to limit output. Check applicability to the installed version. Fall back to official pages if startup or search misses. |

## Install the verified CLI on Apple silicon

Check the destination, link and parent directories for conflicts or redirects.
Privately back up any existing `~/.codegraph/telemetry.json` and
`~/.codegraph/telemetry-queue.jsonl`. Opting out clears unsent data.
The release workflow built the commit immediately before the changelog-only tag commit.
Stop on any verification failure.

```sh
(
  set -eu
  umask 077
  repo=colbymchenry/codegraph
  file=codegraph-darwin-arm64.tar.gz
  dest="$HOME/.local/opt/codegraph/1.6.7"
  link="$HOME/.local/bin/codegraph"
  test ! -e "$dest" && test ! -L "$dest" || exit 1
  test ! -e "$link" && test ! -L "$link" || exit 1
  stage=$(mktemp -d)
  cd "$stage"
  gh release download v1.6.7 -R "$repo" -p "$file"
  echo "76ed0835ec605ee7c3542325c33af358e53f75db9280eae1eea6636f62f7542e  $file" | shasum -a 256 -c -
  gh attestation verify "$file" -R "$repo" --signer-workflow "$repo/.github/workflows/release.yml" \
    --source-digest a9ca3998927a91e840c63cc3defa9f83b091032b
  tar -xzf "$file"
  mkdir -p "$HOME/.local/bin" "$HOME/.local/opt/codegraph"
  DO_NOT_TRACK=1 codegraph-darwin-arm64/bin/codegraph telemetry off
  CODEGRAPH_NO_UPDATE_CHECK=1 codegraph-darwin-arm64/bin/codegraph telemetry status
  mv codegraph-darwin-arm64 "$dest"
  ln -s "$dest/bin/codegraph" "$link"
  rm "$file"
  cd "$HOME"
  rmdir "$stage"
)
```

Check `command -v codegraph` and `codegraph --version` in a new session.
If linking failed, verify the installed bundle and resume at the link step.
Use the pinned path if another package shadows it. Verify a separate release
asset before using another platform. Skip the integration installer, MCP and prompt hook.

## Apply and use

Back up `$CODEX_HOME/config.toml` (default `~/.codex/config.toml`). Copy the two
tables from [tooling.toml](tooling.toml) into that file. Merge keys into any
existing tables without duplicating headers. The MCP table registers the server.
The two variables apply to Codex shell commands. The saved
[telemetry opt-out](https://github.com/colbymchenry/codegraph/blob/v1.6.7/TELEMETRY.md)
also applies outside Codex. Set `CODEGRAPH_NO_UPDATE_CHECK=1` separately in other shells.
Verify `codex mcp get openaiDeveloperDocs` and fetch a public section in a fresh thread.
To roll back, remove only those entries and the matching CLI link, then restore
previous settings as needed. Keep user data and unrelated tools intact.

In an authorized checkout, run `codegraph init --local-only -y` once at the intended
worktree root. Keep the index private. Assign one owner for index changes.
After edits or branch switches run `codegraph sync` before relying on the graph.
Readers can share a settled index. Use `codegraph callers NAME -f FILE` for direct
callers or `codegraph impact NAME -f FILE -d 2` for a bounded dependency trace.
Check the returned definition. A file filter with no match can fall back to all definitions.

## Outside the global baseline

- GitNexus overlaps with the selected graph. Context7 resolved a public Playwright
  question but provided no unique coverage here. Keep both out of user MCP settings.
- Prefer the project's [Playwright tests and traces](https://playwright.dev/docs/trace-viewer-intro)
  or CDP with an isolated test profile. The [Chrome DevTools CLI and MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/chrome-devtools-mcp-v1.16.0/README.md)
  add browser control and profiling. No current gap justifies global access,
  usage statistics or trace URL lookups. Never attach a personal browser profile.
- Preserve native memory and Claude-Mem. The local 17.12.0 worker exposes health at
  `/api/health`. The plugin's `mcp-search` offers `search`, `timeline` and
  `get_observations` for selective recall, plus separate work-state and write tools.
  Existing session and tool hooks manage lifecycle events. Tool discovery and worker
  readiness alone cannot establish capture or retrieval quality. Inspect
  `/api/search/status`, fallback metadata, coverage and a known relevant hit.
