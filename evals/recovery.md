# Recovery observations, 2026-12-17

Apple silicon, local time UTC+3. This is a point-in-time acceptance record.
Use the [maintenance procedure](../config/maintenance.md) for a future change.
No private rows, session texts or credentials are required to repeat the checks.

## Installed state

| Component | First observed | Verified result |
| --- | --- | --- |
| Codex CLI / managed daemon | 0.178.0 / 0.178.0 | Same stable release. The previous census used CLI 0.177.4. |
| Desktop production | 26.1201.41126 | 26.1212.42035, build 42895. Verified the production [appcast](https://persistent.oaistatic.com/codex-app-prod/appcast.xml), Sparkle signature against the installed key, signing identity, entitlements and Gatekeeper. Swapped the closed bundle atomically and retained the previous one. Relaunch advanced Sparkle's check time. |
| Embedded server | 0.174.0-alpha.17 | 0.178.0-alpha.5 inside the stable app. The running desktop process uses that bundle. No standalone prerelease selection. |
| Bundled browser, app tools, unified computer use | 26.1201.41126 | 26.1212.42035 after native startup. Computer use 1.0.1002118 → 1.0.1002552 and visualize 1.0.130 → 1.0.132. |
| Primary runtime | 26.1205.12249 | Both app servers reported 26.1216.10124 for documents, PDF, spreadsheets, presentations and templates. |
| Remote curated plugins | Provider-managed | Both servers returned 13 enabled entries through `plugin/installed`. All 13 local versions matched the versions advertised in that response. Full catalog refresh timed out on both clients, so freshness beyond the installed inventory is unknown. |
| Personal Engineering | 0.6.0 | Same 14 skills, version skill hash matched the installed file. Accepted main verified with the repository script. Six user roles matched source. |
| Claude-Mem | 17.9.0 | 17.12.0, launcher protocol 7 → 8. Provider unchanged. |
| Dependencies | Bun 1.3.11, Node 26.7.0, npm 12.2.2 | Bun 1.4.5, Homebrew Node 26.15.0 and required libraries, npm 12.2.3. Node relinked npm to 11.21.3 before the verified npm upgrade. Retained previous packages. |
| CodeGraph | 1.6.7 | Same standalone CLI. Version and help passed in a temporary home. No new indexes, MCP or hook. |
| Local and hosted MCP | Node REPL, CUA bridge, memory search, OpenAI Docs | Both app-server inventories returned 4, 3, 22 and 2 tools respectively. Docs was still starting on short first turns. No server additions. |

Both `plugin/installed` inventories returned the same 25 enabled entries
with no load errors. The local curated marketplace had no installed entries.
The desktop refreshed its own Node REPL environment, including the versioned
trusted-service path and audio feature flags. Sol, `ultra`, Standard (unset tier),
256,000 per agent, the global instruction file and user hook registrations
remained intact. Native V1 generation and retrieval settings were retained.
A fresh ephemeral read-only session reported a populated summary and the scoped
retrieval rule. This checks injection, not a new successful consolidation.

For a separate native test use an ordinary disposable home with a V1 summary
beginning with `v1`, a synthetic `MEMORY.md`, the six role definitions and read-only
search tools against only the synthetic worker. Give the summary a unique marker,
the parent a different nonce and the worker only a project and lookup question.
The fresh explorer received the marker and recovered the vehicle fact below.
Child events included the scoped search, targeted fetch, retrieved fact and no
parent nonce. Parent and worker both recorded Sol, `ultra` and 243,200 effective
tokens. Earlier incomplete fixtures exposed a missing registry, then a missing
summary header. The corrected run had neither validation error. No live memory
migration, test saves to the working worker or change of observer provider.

## Search

- Replayed the [old installer](https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/vector/runtime.ts)
  in an empty directory on Bun 1.3.11. The frozen install rejected lockfile
  version 2 with `Unknown lockfile version`. The working worker had zero
  indexed documents. A separate model hang was **not** demonstrated here.
- Checked the [stable release](https://github.com/thedotmack/claude-mem/releases/tag/v17.12.0)
  at `dfb39192a394b49d49a95ce57de1728ae8c33b46` against the npm SHA-512
  package. Compared worker, launcher, MCP and manifest files. The SQLite
  service diff was confined to search queries. No backup or schema change.
  Reused frozen plugin dependencies. Tested the corrected runtime on the
  original Bun first. The new Bun binary matched the GitHub digest-checked
  distribution and npm integrity-checked binary byte for byte.
- Transformers 4.3.2 and ONNX Runtime 1.23.2 loaded local
  [Granite multilingual r2](https://huggingface.co/onnx-community/granite-embedding-97m-multilingual-r2-ONNX/tree/536a9f241cb3f02a9c5995a1e708c784bd274859).
  All four file hashes matched the [release pins](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/vector/models.ts).
  The quantized weights were 97,858,099 bytes. Only the synthetic profile
  needed public downloads. The runtime and model directories occupied
  291,248 and 120,300 KiB on disk.
- With a separate home and port, observation processing, hooks, telemetry,
  sync, backups and updates off, save the following cases via the local
  `/api/memory/save` endpoint. Use distinct titles that do not contain query
  words. Add a different project's exact car/fuel match. Trigger a project-scoped
  observation search, distinguish initial keyword fallback and wait for vectors.

| Synthetic text | Query | Observed |
| --- | --- | --- |
| An automobile needs gasoline before a long journey. | vehicle petrol | First |
| Plant tomato seeds in fertile soil during spring. | growing vegetables | First |
| Boil pasta in salted water before adding cheese. | cooking noodles | First |
| A plumber fixed the leaking kitchen faucet with a replacement gasket. | dripping tap | First after adding this record to a ready index |

All four queries returned zero exact FTS matches. The wrong project stayed
out. An unrelated satellite query still returned neighbors. Recheck evidence
before relying on a ranking. The index advanced 4 → 5 documents, then to 6
after an offline restart on Bun 1.4.5 and another new record. Local vectors
had 384 dimensions, positive scale and 384-byte payloads.

Stopped the old worker with the queue empty. Advanced the clean local
marketplace to the exact tag, staged its versioned Claude cache and matching
user registration, installed the compiled launcher and ran native Codex
`plugin add`. Both caches, marketplace, hook target, MCP and the new process
agreed. Worker health and observer success were checked independently.
A scoped historical paraphrase about reclaiming vacant pages returned the
same first three records on the working and isolated restored workers, with
vectors, no exact FTS match on those hits and no keyword fallback.

At 00:42:27 the live counter was **8,704 / 105,588** eligible documents
(8.24%, 96,884 remaining), zero quarantined failures. The index was growing.
55 new project observations already had vectors. The worker reported
`loading` during partial retrieval. See the [completed backfill](#completed-backfill)
for the subsequent `ready` state and retrieval limits.

A second read transaction at 00:49 counted 20,835 chunks for 14,912 distinct
documents. No failed, orphaned or malformed vectors were found. Both observation
FTS tables covered 86,054 records and both summary tables covered 5,838.
Live FTS and vector objects occupied 121,401,344 and 25,501,696 bytes respectively.
Counts grow during recovery. Use the same transaction when comparing SQL counts.

## Initial recovery rehearsal

Private storage had 75,432,652,800 bytes free before the first snapshot and
67,832,926,208 before the second. Both came from read-only connections using
`VACUUM INTO` to new files. Verified SHA-256, full integrity and foreign keys.
No copies entered Git. The rehearsal left the live database in place.

| At snapshot | Before switch | After switch, 00:37 |
| --- | ---: | ---: |
| Main file bytes | 23,571,783,680 | 23,571,783,680 |
| Live free pages of 5,754,830 | 5,566,110 | 5,563,606 |
| Compact bytes | 723,214,336 | 728,535,040 |
| Observations | 85,930 | 86,002 |
| Sessions / summaries / prompts | 3,288 / 5,838 / 13,724 | 3,288 / 5,838 / 13,724 |
| Vector rows / distinct documents | 0 / 0 | 7,842 / 5,600 |

The second live sample had 783,253,504 occupied bytes and 96.68% free pages.
The compact snapshot had zero free pages. Its FTS objects occupied 121,147,392
bytes and vector objects 4,603,904 bytes by SQLite `dbstat`. Legacy Chroma
remained separate at 2,987,824 KiB. See the [subsequent live cutover](#live-compaction).

Use a separate network-denied profile that allows only its own loopback port.
Stage a synthetic sentinel, stop the test worker and exercise the vendor
[pending restore path](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/backup/restore-swap.ts)
on restart. In the first drill the swap succeeded but initialization failed with
a different local device identity. Matching settings restored readiness.
Repeat with the post-update snapshot, populated offline model cache and the
correct identity. Validate the following before rolling back.

- Zero missing source keys across both snapshots and the restored copy for
  observations, sessions, summaries, prompts, tool uses, receipts and file links.
  The latter three held 84,227, 65,556 and 104,953 rows at the second snapshot.
- No missing or extra document IDs in the four FTS docsize tables. External
  content integrity checks passed on a disposable copy. Matched FTS counts
  before and after the restore for `Bun` (2,221 word and 3,665 substring hits)
  and summary probes `Codex` (228) and `Cod` (2,744).
- All saved vector rows survived the swap. No orphaned references or invalid
  dimensions, lengths or scales. Distinct documents covered 1,839 observations,
  1,999 summaries and 1,762 prompts. One observation lacked indexable text.
  The restored worker resumed indexing. Restoring each pre-swap snapshot
  with its matching identity recovered the sentinel and a ready worker.

## Automation evidence

The calendar event fired without a manual start at 00:38. The job identified
the pending Node release and exited zero. The operator applied the verified
change separately. A later manual kick of the same job reported all six
components current, including the added npm and bundle checks. The
[offline tests](../tests/test_maintain.py) simulate updates, current versions,
rejected releases, a moved tag, integrity and provenance failures, network failure,
contention, protected files, post-switch failure, an active process and
inconsistent caches. There was no newer CodeGraph release for a live promotion.

## Live compaction

Backfill advanced from 20,672 of 105,631 eligible documents at 00:56 to
48,576 of 105,683 at the write boundary. Pause indexing with the worker.
Check recent task activity, tool events, processing status, parked sessions,
spool, pending messages, sync state and the sole file holder. Hold the vendor
spawn gate, verify worker exit and no open database handles. Keep the matching
device settings, original files and a new SHA-256 checked `VACUUM INTO` snapshot.
The earlier rehearsal image was never used for the live switch.

The first preflight stopped before touching live data. The isolated rollback to
an older fixture retained two higher [SQLite sequence counters](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/backup/restore-swap.ts#L199-L224).
Check the higher counter on that rollback only. Resume production, drain again,
take a new snapshot and repeat the offline worker and rollback trial. Enforce
exact equality at the live boundary, including the counters.

At 01:08, after rechecking the boundary, the pinned 17.12.0
`stagePendingRestore` and `applyPendingRestore` functions returned a confirmed
restore and a pre-restore copy. Every ordered row digest across 57 non-FTS
tables agreed across source, snapshot, saved original and restored database.
Full integrity and foreign key checks passed. The retained inventory included
86,120 observations, 3,288 sessions, 5,839 summaries, 13,725 prompts,
84,399 tool events, 65,729 observation/tool links, 105,078 file links and
57,256 vector chunks. No semantic pruning or provider change.

| Bytes | Before | After | Change |
| --- | ---: | ---: | ---: |
| Working SQLite before resuming writes | 23,571,783,680 | 758,714,368 | −22,813,069,312 (96.78%) |
| Volume free at these boundaries | 66,570,076,160 | 65,785,323,520 | −784,752,640 |

The retained original and backups still occupy space. APFS clones can share
blocks and other disk activity affects the volume delta. Logical shrinkage
does not imply free space gained. Preserve the pre-restore copy, settings
and checksums privately. Reconcile all subsequent writes before any rollback.

After restart, an online SQLite backup at 01:12 passed integrity, foreign keys,
all four FTS external-content checks and bidirectional document ID comparisons.
The eight record groups above had zero changed or missing original rows.
On this offline copy, [native document rendering and counting](https://github.com/thedotmack/claude-mem/blob/v17.12.0/src/services/sqlite/search-vectors.ts)
matched the independent SQL census. All 52,736 indexed documents had current
text hashes and contiguous chunk numbers across 61,794 rows. At 01:14 all 19
post-cut observations had both FTS entries and vectors.

### Retrieval and continuity

Use the same project, platform, observation type, one-hour local time window
and top five on the original worker, isolated restore and restarted worker.
After model warmup, compare IDs in order, vector presence, fallback and FTS
matches. Only aggregate results are retained. The first topic marker is a
limited relevance check.

| Window | Paraphrase | Independent FTS term / count | First topic marker |
| --- | --- | --- | --- |
| Dec 16 20:00 | private extension distribution channel | marketplace / 51 | 1 |
| Dec 16 23:00 | program comprehension dependency map | CodeGraph / 56 | 2 |
| Dec 17 00:00 | reclaiming vacant pages | vacuum / 8 | 1 |
| Dec 16 23:00 | penguin habitat in Antarctica | penguin / 0 | absent |

Ranked IDs matched across the three runs. All 20 returned positions had
vectors, no full query FTS match and no keyword fallback. The unrelated query
still produced five neighbors. Coverage cannot establish retrieval precision.

A fresh read-only Codex session with capture hooks disabled for that probe
reported the V1 summary and project-scoped retrieval instruction. Its MCP events
confirmed search, timeline and selective fetch. The session recovered the
device identity requirement. Live observation processing continued separately.
Both CLI and embedded app-server inventories retained Sol, `ultra`, default
Standard, 256,000 per agent, memory enabled, 14 Personal Engineering skills,
Claude-Mem search and the two OpenAI Docs tools. This probe did not wait for
a new native consolidation.

### Completed backfill

The native indexer reached `ready`. At 01:45:35 the API and a read transaction
agreed on **105,718 / 105,718** eligible documents (86,153 observations,
5,839 summaries and 13,726 prompts), 118,480 chunks, zero remaining, failed,
orphaned or malformed entries. One empty observation was ineligible. No
pending messages, queued work, parked sessions, unprocessed spool files or
consecutive observer failures. The live main file was 843,407,360 bytes with
zero free pages. The logical database including WAL commits was 843,427,840
bytes. FTS and vector objects occupied 121,364,480 and 117,104,640 bytes.

The final online backup passed integrity, foreign keys, four FTS checks and
document ID parity. Re-rendering every indexed document with 17.12.0 found
zero stale hashes, zero chunk gaps and zero all-zero vectors. No original keys
were missing. Only the active session's two completion timestamp fields had
changed since the quiet boundary. All 34 new observations reached both FTS
indexes and vector search.

The four scoped probes above retained their ranking on the completed index.
Three further Dec 16 probes also returned five vector hits each without
keyword fallback or a full query FTS match.

- At 21:00, “how much text fits before summarization” missed all 28 records
  with context, compaction or window-size markers in title, subtitle or
  narrative. FTS for `context` returned 52 hits across all indexed fields.
- At 22:00, “divide responsibilities among specialized workers” had no role
  marker in the top five. None existed in those three fields in that window,
  despite one `roles` FTS hit. This case is inconclusive.
- At 20:00, “cultivating saffron crocuses” returned unrelated neighbors
  despite zero `saffron` FTS hits. Neither unrelated control abstained.

These are field-level probes within one authorized project. Confirm a result
against its source and try a precise term when the ranking misses a known fact.

## Maintenance review checks

Run `python3 -I -B tests/test_maintain.py -v`. On this Mac also set
`HARNESS_TEST_NODE="$HOME/.local/opt/codegraph/1.6.7/node"` for the verified
standalone Node sandbox test. Linux CI skips only that platform probe.

- **M-01.** Rechecked the 1.6.7 archive digest, GitHub workflow attestation,
  build commit and installed contents. A redirected old tag in the fixture
  hid a migration from tag comparison. Comparing the recorded source rejected
  it. A modified installed file also blocked promotion.
- **M-02.** The installed CLI passed version and help under the profile.
  The isolated probe wrote scratch data. Reads and writes to a sibling file
  and TCP to a listening loopback socket were denied. Missing sandbox support
  preserved the old link and produced no installation receipt.
- **M-03.** Direct and Node invocations, activity arriving during download
  or smoke, a subsequent idle retry, lock contention and failed post-switch
  checks used fixtures. No process snapshot can exclude a later start.
- **M-04.** Tested cache and MCP drift, launcher mismatch, an older worker,
  mismatched PID, redirect and refused connection. The last three returned
  `unknown`. After the live restore the passive probe found launcher protocol 8
  and worker 17.12.0, matching the marketplace, both caches and MCP files.
  Already loaded clients cannot be versioned by reading these files.
- **M-05.** The CLI updater lacks an exact target. The memory updater can
  proceed after a busy cycle and cannot coordinate this installation's caches,
  backup and data checks. Both remain detection-only. The revised job ran
  through the existing LaunchAgent by manual kick at 01:14, exited zero and
  reported all six releases current via `--status`. Only the earlier job was
  observed firing on the daily timer. No live release was promoted in this run.
