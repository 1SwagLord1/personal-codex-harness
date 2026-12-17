# Stable updates and recovery

Use a single writer per component. Select a stable release from the publisher,
then verify an exact build. [Measured versions and tests](../evals/recovery.md)
describe one installation. A successful check can leave an update pending.

| Owner | Automatic action | When a change needs attention |
| --- | --- | --- |
| Desktop | Production Sparkle checks and downloads. Keep its bundled server, local bridges and signed plugins together. The separate Codex daemon maintains its own release directory. | Let the app finish at a safe restart. Check the bundle ID, signing team, entitlement changes and actual server processes. An embedded build number can differ from the stable CLI. |
| Codex marketplaces | Native refresh for Git sources. Personal Engineering follows accepted `main` only. Platform marketplaces, connected apps and primary runtime plugins follow their provider. | Use the [installed content check](../README.md#update-and-verify). Do not bulk-enable available plugins. Global policy, roles and runtime settings stay outside this path. |
| OpenAI Docs | Hosted by the provider. | Check MCP initialization and both allowed tools. Discovery can lag a short first turn. |
| Gitleaks and OSV-Scanner | Daily stable release detection only. The existing job verifies the versioned link, executable mode and SHA-256 without running the binaries. | For `pending`, repeat [release verification and isolated checks](security.md#local-installation) before a manual switch. Preserve the prior build, update the reviewed digests and compare installed bytes. `unknown installation` requires reconciliation. No private inputs, scans or database downloads in the job. |
| OSV data | Separate manual [public database refresh](security.md#offline-data) before relying on coverage. | Recheck ecosystem coverage, freshness, transfer integrity and offline loading. Keep a working copy until the replacement passes. |
| Public NMT pack | The same daily job checks the upstream revision only after [explicit activation](nmt.md). Inactive installations make no request. | Review every new commit, even if the package version stays unchanged. No unattended download of skill bodies, activation or switch. |
| CodeGraph | The [daily job](../scripts/maintain.py) can advance the existing standalone Apple silicon install. | Review changes outside the allowlist. Keep telemetry and the upstream update check off. Never run the integration installer. |
| npm Codex CLI, Node, npm and Bun | Daily release detection. No automatic global package replacement. | The [CLI helper](https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/tui/src/update_action.rs) uses an unpinned global npm install. Compare the exact stable tag and registry release, verify integrity, retain the previous package and test in a disposable home. Homebrew Node can replace npm and shared libraries. Bun changes the worker and compiled launcher. Review compatibility before switching. |
| Claude-Mem | Daily release, bundle, launcher and running worker check. Detection only. | Review the locked dependencies, schema, capture, data destinations, hooks and launcher. Back up, test and switch together as below. |

The [CLI update command](https://developers.openai.com/codex/cli/reference/)
has no exact-target option on 0.178.0. Its npm path cannot bind a verified build to
an idle, reversible switch. The [managed daemon](https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/app-server-daemon/README.md)
can restart its own server. It does not update the global CLI. Do not schedule
another updater for it. Apply compatible changes within existing authority once
the technical checks pass. Hold migrations, access changes and new data flows
for an explicit decision.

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

Show the most recent check without contacting upstream or starting a worker.
Check its timestamp, pending releases, mismatches and errors even on exit zero.

```sh
dir="$HOME/Library/Application Support/Personal Codex Harness/Updates"
/opt/homebrew/bin/python3 -I -B "$dir/maintain.py" --status
launchctl print "gui/$(id -u)/local.personal-harness.maintenance"
```

`history.jsonl` keeps 30 checks with versions, decisions and error classes. A nonblocking
lock excludes concurrent jobs. Failures are isolated per component. Retry at the
next interval or use `launchctl kickstart` with that service target after resolving
the cause. Disable by unloading the idle job with `launchctl bootout` and moving
its plist out of LaunchAgents. Keep prior binaries and history.

## CodeGraph patch boundary

The verified 1.6.7 receipt is embedded in the script. Check the real link target
and hash the installed paths, executable flags and file contents. Compare from
the receipted build commit, never from a previous tag. Only accept a newer
stable patch in the same minor series with a complete forward comparison
limited to language extractors, tests, Markdown and the package version.
Recheck the candidate tag, asset SHA-256 and GitHub attestation for the release
workflow and build commit (the parent of the changelog-only tag). Reject links,
special files and archive paths outside the expected root.

Both CLI probes use a deny-by-default macOS `sandbox-exec` profile with the
bundle, required system files, a fresh writable scratch directory, a minimal
environment and no network grant. A temporary home alone is insufficient.
If the platform cannot enforce the profile, leave the current install active.
The profile covers these probes only. Provenance cannot certify future behavior.

The job lock excludes other job runs. Process snapshots before download,
before probing and before switching can miss renamed or newly starting clients.
They are advisory. Defer on observed activity. Never stop clients, modify
an existing bundle, open an index or migrate it. Publish a new directory and
atomically redirect the managed link. Check its target, CLI and contents before
creating `~/.local/opt/codegraph/<version>.installed.json` once with version,
source commit, archive and bundle digests, installation success and time.
Missing or inconsistent evidence blocks further promotion. A failed post-check
restores the prior link only while still owned. Preserve both versions for
inspection. To revert later, point the idle link back to its verified old path.

## Memory maintenance

The daily report compares marketplace metadata, expected Claude and Codex
cache files and the MCP bundle. Loaded client code can remain older until
reconnection. The launcher reports its protocol via `--version`. Only a direct
loopback health response with a matching listening PID identifies the running
worker. Keep `unknown` on missing evidence. Never start a worker to check it.

Claude Code's marketplace auto-update and the [worker updater](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/auto-update/auto-update-check.ts#L742-L766)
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

### Separately authorized physical compaction

Drain producers, active sessions, parked work, hook spool and pending queues.
Hold the [spawn gate](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/shared/worker-spawn-gate.ts)
while stopping the identified worker. Confirm no open writers. Preserve the
original, settings and device identity. Record row digests and high-water marks.
Make a fresh compact snapshot, run the checks above and rehearse that exact
snapshot offline. Recheck space, gate ownership, writers, queues and unchanged
contents immediately before staging. Abort on drift.

Use the pinned [pending restore path](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/backup/restore-swap.ts)
and verify `backups/last-restore.json`, the saved original, rows, links and
indexes before reopening. Check one worker, scoped retrieval, new observations
and their vectors. On ambiguity stop writers, preserve both states and reconcile
later commits before any retry or rollback. Restore with the matching identity.
SQLite sequence counters can retain a higher value on rollback. Keep the
original through acceptance. Preserve prior backups, Chroma, logs and history.
