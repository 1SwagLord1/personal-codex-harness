# Stable updates and recovery

Use a single writer per component. Select a stable release from the publisher,
then verify an exact build. [Measured versions and tests](../evals/recovery.md)
describe one installation. A successful check can leave an update pending.

| Owner | Automatic action | When a change needs attention |
| --- | --- | --- |
| Desktop | Production Sparkle checks and downloads. Keep its bundled server, local bridges and signed plugins together. The separate Codex daemon maintains its own release directory. | Let the app finish at a safe restart. Check the bundle ID, signing team, entitlement changes and actual server processes. An embedded build number can differ from the stable CLI. |
| Codex marketplaces | Native refresh for Git sources. Personal Engineering follows accepted `main` only. Platform marketplaces, connected apps and primary runtime plugins follow their provider. | Use the [installed content check](../README.md#update-and-verify). Do not bulk-enable available plugins. Global policy, roles and runtime settings stay outside this path. |
| OpenAI Docs | Hosted by the provider. | Check MCP initialization and both allowed tools. Discovery can lag a short first turn. |
| CodeGraph | The [daily job](../scripts/maintain.py) can advance the existing standalone Apple silicon install. | Review changes outside the allowlist. Keep telemetry and the upstream update check off. Never run the integration installer. |
| npm Codex CLI, Node, npm and Bun | Daily release detection. No automatic global package replacement. | The [CLI helper](https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/tui/src/update_action.rs) uses an unpinned global npm install. Compare the exact stable tag and registry release, verify integrity, retain the previous package and test in a disposable home. Homebrew Node can replace npm and shared libraries. Bun changes the worker and compiled launcher. Review compatibility before switching. |
| Claude-Mem | Daily upstream and on-disk bundle check. Deployment is gated. | Review the locked dependencies, schema, capture, data destinations, hooks and launcher. Back up, test and switch together as below. |

## Daily job

The user LaunchAgent checks once at 00:38 local time while logged in. Use the
reviewed script from a trusted checkout. It runs from a private copy outside Git
and requires Homebrew Python 3.12+, `gh`, the catalog paths and existing access.
The job never pulls changes to itself. For first installation on this layout run

```sh
(
set -eu
umask 077
label=local.personal-harness.maintenance
job="$HOME/Library/LaunchAgents/$label.plist"
dir="$HOME/Library/Application Support/Personal Codex Harness/Updates"
mkdir -p "$dir" "$HOME/Library/LaunchAgents"
test ! -e "$job" && test ! -L "$job" || exit 1
test ! -e "$dir/maintain.py" && test ! -L "$dir/maintain.py" || exit 1
install -m 600 scripts/maintain.py "$dir/maintain.py"
/opt/homebrew/bin/python3 -I - "$job" "$label" "$dir/maintain.py" <<'PY'
import plistlib, sys
_, job, label, script = sys.argv
with open(job, "xb") as f:
    plistlib.dump(dict(Label=label, ProgramArguments=["/opt/homebrew/bin/python3", "-I", "-B", script],
                      ProcessType="Background", StartCalendarInterval=dict(Hour=0, Minute=38),
                      EnvironmentVariables=dict(PATH="/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin")), f)
PY
plutil -lint "$job"
launchctl bootstrap "gui/$(id -u)" "$job"
)
```

Check `launchctl print "gui/$(id -u)/local.personal-harness.maintenance"` and
the last line of `~/Library/Application Support/Personal Codex Harness/Updates/history.jsonl`.
The last 30 checks contain versions, decisions and error classes. A nonblocking
lock excludes concurrent jobs. Failures are isolated per component. Retry at the
next interval or use `launchctl kickstart` with that service target after resolving
the cause. Disable by unloading the idle job with `launchctl bootout` and moving
its plist out of LaunchAgents. Keep prior binaries and history.

CodeGraph requires a newer stable patch in the same minor series. Only language
extractors, tests, Markdown and the package version may change. Incomplete
comparisons, other files or a busy process defer the update. Reject a release
if its tag no longer points at the compared revision. Verify the archive
digest and GitHub build attestation against the release workflow and the parent
of the changelog-only tag. Only regular files and directories under the expected
root are allowed. Check version and help in a temporary home, then atomically
switch the managed symlink and check it again. A failed post-check restores
the old link if still owned. Keep both directories. Inspect a failed candidate
before retrying. To revert later, point the link back to the recorded old path
when idle. The process check is advisory. Existing processes retain their files.
Provenance and a path allowlist cannot certify arbitrary future behavior.

## Memory maintenance

Claude Code's marketplace auto-update and the [worker updater](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/auto-update/auto-update-check.ts)
compete. The worker follows a promoted release and can override a busy deferral.
Neither path guarantees this installation's preflight or a coordinated Codex
switch. Keep the two `thedotmack` marketplace auto-update flags off and
`CLAUDE_MEM_AUTO_UPDATE` set to `"false"` while this gate owns selection.
Leave provider, capture, access, cloud and telemetry settings alone.

1. Check release tag, registry integrity, storage changes, disk headroom and
   queue state. Retain the old marketplace, both caches, launcher, Bun,
   registrations, hooks and settings privately. Include the local device identity.
   Never log its value. Take a consistent snapshot with the supported
   [backup mechanism](https://github.com/thedotmack/claude-mem/tree/v17.12.0/src/services/backup)
   or SQLite [VACUUM INTO](https://sqlite.org/lang_vacuum.html#vacuuminto)
   to a new file from a read-only connection. A plain file copy can miss WAL
   commits. Check free space for staging, pre-restore copy, temporary files and
   WAL growth. Check integrity, foreign keys, content, indexes and a checksum.
2. Prove load, search, restore and rollback in an isolated profile with only
   its own loopback port, no external traffic, hooks, observer, sync or auto-update.
   Use the matching device identity. Compare data again after startup.
   Stop for migration, new access or a change in processing boundary.
3. At a quiet point stop the old worker and verify its exit. Use the exact
   verified tag in the local marketplace and matching versioned Claude cache
   with frozen dependencies. Keep the registered user path and launcher protocol
   consistent. Run `codex plugin add claude-mem@claude-mem-local` from outside
   the repository. Compare worker, MCP and hook bundles before starting one worker.
   Check its PID, path, provider, queue, model, vectors, retrieval and a fresh client.
   On failure stop the new writer, reconcile state and restore the old components
   only if data remains compatible. Never revert newer observations silently.
4. Database replacement is a separate operation requiring explicit acceptance.
   Take a **fresh** snapshot at the write boundary. Use the pinned vendor restore
   command with a snapshot name in its backup directory. Inspect
   `backups/last-restore.json`, the saved pre-restore copy, worker readiness and
   retrieval before admitting writes. Reconcile unknown results before retrying.
   To undo, restore the pre-restore snapshot with matching settings and recheck.
   Do not prune history, old backups, Chroma or logs as part of compaction.
