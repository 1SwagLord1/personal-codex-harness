# Read-only memory baseline and maintenance proposal

Measurements are local and time-bound. The Claude-Mem census used one read transaction
starting 2026-12-16 20:57 UTC. Other databases and file sizes were sampled separately.
Background writers remained active. Do not equate independently sampled totals.

## Method

Use an authorized local SQLite client with URI `mode=ro`, `PRAGMA query_only=ON`,
temporary working space in memory and a short `BEGIN` per store. Do not use
`immutable=1` for a live WAL database. End the read transaction promptly.
Do not start a worker on a working database for inspection. Startup can run maintenance.

Count rows with `count(*)`, distinct non-null identities separately, never the last ID.
On a six-row sample per entity, six different observations could share one memory session.
Six summaries also referenced one memory session. The sampled SDK session identities and
tool event keys were distinct within each sample. Three known observations checked the
project and timestamp convention. Use UTC and milliseconds for Claude-Mem event times.
Keep identifiers, prompts, tool payloads and project labels outside the report.

```sql
SELECT count(*), count(DISTINCT project), count(DISTINCT memory_session_id)
FROM observations;
SELECT strftime('%Y-%m', created_at_epoch / 1000, 'unixepoch'), count(*)
FROM observations GROUP BY 1 ORDER BY 1;
SELECT page_count, page_size, freelist_count
FROM pragma_page_count, pragma_page_size, pragma_freelist_count;
SELECT name, pgsize FROM dbstat WHERE aggregate = TRUE ORDER BY pgsize DESC LIMIT 10;
```

## Codex

| Component | Observed state |
| --- | --- |
| Active V1 | `memories_1.sqlite` 753,664 bytes. 24 stage-one outputs, all selected, 3,386 aggregate usage increments. 156 completed extraction job rows. Latest retained input generated Dec 13, most recent consolidation job finished Dec 16. |
| Earlier V2 | `memories_v2_1.sqlite` 151,552 bytes. 23 outputs, all selected, last generated Oct 22. No active V2 directory. |
| V1 workspace | About 935 KB including 24 rollout summaries. Raw file 177,334 bytes, registry 136,985 and summary 11,479. Extension notes are separate from generated files. |
| Separate state | `state_5.sqlite` 23,060,480 bytes. 8,615 threads, 8,593 enabled for contribution and 22 disabled. Nine prior named harness worker threads were disabled. This flag cannot prove reads or extraction. |
| Separate history and logs | `thread_history_1.sqlite` about 14.24 GB and Codex log database about 71 MiB. Exclude both from reclaim estimates. |

All 24 retained V1 IDs matched a thread. Four working directories account for
10, 10, 2 and 2. Source labels were 20 VS Code and four CLI. Two outputs were
generated in October, 12 in November and 10 in December. Raw memories averaged
6,901 characters (maximum 13,566), rollout summaries 9,459 (maximum 18,331).
Seventeen outputs had a positive usage counter. One directory can cover many
projects. Jobs, retained outputs, citations and successful reuse are different quantities.
The native summary can be truncated and the usage count cannot measure decision quality.

## Claude-Mem

| Unit | Count or size |
| --- | --- |
| SDK session rows | 3,288 including 3,193 completed and 95 active. 94 active rows started over a day before the census. Age alone cannot establish abandonment. |
| Observations | 85,800 from 407 distinct memory session IDs. Occurrences also total 85,800. 64,801 discoveries, 4,108 bug fixes, 3,258 decisions. Only 2,265 have a commit value. |
| Other rows | 5,837 summaries across 207 memory session IDs, 13,723 prompts, 83,926 tool uses, 65,224 committed observation/tool receipts, 104,680 file associations and 1,251 work-state entries. |
| Coverage | 19 project labels. Largest six counts in descending order are 39,013 / 17,956 / 15,640 / 7,172 / 1,886 / 1,790. The other 13 account for 2,343. |
| Time | July 13 through Dec 16, 2026. Monthly observation counts in order are 10,370 / 13,958 / 9,013 / 13,428 / 12,766 / 26,265. Both end months are partial. |
| Size in characters | Mean 1,137.12, maximum 15,416, minimum 2. Sum SQLite `length` across title, subtitle, text, narrative and stored facts JSON, treating NULL as empty. Excludes tools and file metadata. |
| Main file | 23,571,783,680 bytes, plus a roughly 4 MiB WAL and 32 KiB SHM. 5,566,408 of 5,754,830 pages of 4,096 bytes are free (96.73%). Non-free pages occupy 771,776,512 bytes. |
| Schema objects | `dbstat` joined by schema name accounts for 638,914,560 table bytes including FTS shadows and 104,001,536 index bytes. This join excludes some internal pages. |
| Largest objects | Tool uses 279,998,464 bytes, observations 163,254,272, observation FTS data 53,633,024, substring FTS data 52,617,216, prompts 36,802,560, summaries 18,034,688. Largest measured ordinary index about 8.7 MB. |
| Auxiliary files | Backups about 23.58 GB, logs 602 MB, legacy Chroma directory 3.06 GB including a 2.00 GB database with 593,012 embeddings. Separate files, no proof of recoverability or active use. |

**Integrity and coverage.** Six anti-joins found zero dangling non-null references
from observations and summaries to sessions, tools and prompts to SDK rows, or file
associations and tools to observations. Observation FTS docsize membership matched
in both directions. No pending messages, dedup candidates, vector rows or vector failures
at census time. Sampled sync outboxes, dead letters, quarantine and recovery queues
were empty. A live handoff can fail before any queue entry. Historical sync timestamps
on 9,172 observations and 650 summaries need provenance checks before any deletion.

**Attribution.** 13,145 observations carry 739 distinct agent IDs. 38,911 tool rows
carry 520. Four content sessions with multiple agent IDs account for 83,341 tool rows.
No `pe-*` type label was found in the two tables. No repeated non-null
`(platform_source, content_session_id, tool_use_id)` key was found. Grouping by content
hash within a content session instead produced 3,844 excess rows. Within projects,
76 hash groups span different agent IDs with 1,184 rows beyond the first. Repeated
payloads can represent valid retries or independent checks. These figures overlap.

**Retrieval.** A ready worker and successful observer calls coexisted with zero indexed
documents in local meaning search. The configured embedding runtime reported
`Bun could not install the search runtime (exit 1)`. The keyword fallback was explicit.
19,064 observer call records from Dec 9–16 identify the Codex provider. None flagged
reported usage, so treat token estimates as estimates. Older observations include
other model labels. A project context response occupied 4,200 bytes, about 987 tokens
with `o200k_base`. This is a sample, not the whole startup cost.

Four known targets in one authorized project were checked through `mem-search`
with an observation filter, Codex source, census cutoff and a five-result limit.
The adopted runtime, plugin integration and installed tool were present. An earlier
runtime was missing until the time range was narrowed around the change.
For the tool decision, a one-record window on each side and a single full observation
led back to the installed version and telemetry setting. The old and replacement
defaults would conflict without time and explicit-selection context. A historical
setting once described as unintended was subsequently adopted. Check live config and
the accepted decision. This convenience sample offers no population recall estimate.

## Maintenance proposal only

Distinguish semantic review from physical storage. Retain rare failures, decision
rationale, counterexamples and recovery evidence. Correct the canonical source first.
Keep a dated supersession when the old fact explains history. Promote a general lesson
only with evidence, scope and permission. Never bulk mirror the two stores.

| Candidate and selection rule | Expected benefit, risk and action |
| --- | --- |
| Within a project, identical title, subtitle, text, narrative and facts | Eight excess rows in eight groups. Adding session, prompt, agent, type, files and concepts leaves zero. Reject automatic deletion. Matching project and title alone overcounts by flagging 11,863 excess rows. |
| Repeated summaries with non-null notes and identical session, request, investigation, learning, completion, next steps and notes | 466 groups, 3,094 excess rows ignoring time and prompt. 22 groups span prompt numbers. Collapse repeats when reading. Keep separate checkpoints unless source, scope, references and recovery value also match. |
| Empty text and narrative with no facts, or fewer than 100 combined characters | 488 and 319 candidates respectively, potentially overlapping. The first up to four empty-body cases by ID per represented month all had titles (19/19) and 13 had subtitles. Review only. Exclude decisions, unique evidence, referenced items and incomplete work. |
| Superseded settings and apparently inactive sessions | Filter by project, revision and time. Preserve chronology. Verify actual owner, outstanding work and final result before considering archive. No age-only expiry. |

There is no established safe deletion count. Start with keyword controls and an isolated
repair of the semantic dependency. Verify exact and paraphrased queries, negative controls,
index coverage, resource use and project scope before proposing live changes.

For any later authorized operation, require a private, access-controlled archive,
recorded version and checksums, room for both copies and a successful isolated restore.
Keep native state, its memory workspace and needed history consistent. Leave native
retention to Codex. A Claude-Mem snapshot does not cover every setting or auxiliary file.

- The versioned [backup command][backup] offers status, list and run. Its [snapshot job][job]
  uses SQLite compact-copy semantics and validates the result. The [restore command][restore]
  stages a named local snapshot, restarts the worker and retains the prior database.
  Rehearse offline with no capture, sync, external access or live path references.
  Check integrity, foreign keys, counts, representative searches and rollback.
- The [dedup routes][dedup] record candidates and dispositions. Scanning writes data.
  For proven redundant local records only, use the worker's [item routes][delete] after
  checking ownership, sync heads and links. Respect refusals. Avoid session cascades.
  Check surviving neighbors and both FTS indexes. [Vector triggers][vectors] remove
  deleted document vectors and failures. Recheck semantic recall when available.
  Stop on mismatch and recover from the verified snapshot, accounting for later writes.
- The freelist represents 21.23 GiB of reusable pages, far more than the semantic
  candidates. Reuse in place costs no rewrite. Only under actual disk pressure, propose
  an offline, version-matched compact snapshot and verified restore during a write freeze.
  Trial the whole recovery path and retention cost first. A pre-restore archive can keep
  the old space occupied. No exact savings guaranteed. Keep backups and legacy indexes
  until their recovery value and consumers are established.

No live cleanup, snapshot job, migration, reindex or settings change was performed.

[backup]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/npx-cli/commands/backup.ts
[job]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/backup/sqlite-file-job.ts
[restore]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/npx-cli/commands/restore.ts
[dedup]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/worker/http/routes/DedupRoutes.ts
[delete]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/worker/http/routes/DataRoutes.ts
[vectors]: https://github.com/thedotmack/claude-mem/blob/v17.9.0/src/services/sqlite/search-vectors.ts
