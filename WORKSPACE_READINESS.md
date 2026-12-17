# Workspace readiness after ORDER-022

The accepted [inventory](WORKSPACE_INVENTORY.md), [plan](CLEANUP_PLAN.md) and [alignment proposals](PROJECT_ALIGNMENT.md) are the historical baseline. This report records the changes and remaining decision. Identifiers refer to that register. Paths, branch names, PR mappings for other projects, configuration, file-level evidence and patches stay with their owners.

PR #16 landed on `main` at `7fa33d6a9ad26aa4bfdf77af4e1c2c8b652a4d62`. Its Git tree `d765776c690aebc2001b545d2ef94a37a0717b2b` matched reviewed head `22872eee4398c950455b985188638e0eda73ea36`. [Main CI passed](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/50012219710).

## Completed within the accepted scope

| Batch | Actual operation | Evidence and limits |
|---|---|---|
| D · C001–C039 | Removed 271 bytecode files in 39 directories | Rechecked ownership, ignored status, corresponding sources, file identity, links and consumers. All 39 paths were absent afterwards. Both repositories retained their status before instruction edits. |
| A · X034–X038 | Moved five trial environments into private storage on the same volume | Rehearsed isolated copies and restores, then compared the moved trees and rechecked the final manifests. All 4,064 files were preserved. The old paths are absent. |

The archive check covered file hashes, names, modes, ownership, modification times and extended attributes. A strict comparison stopped the first attempt. The move was rolled back before retrying. macOS-generated provenance could change on copy or move, so only that attribute was exempted from cross-copy equality. The final archives have their own manifests. A restore must use a vacant, authorized destination.

D accounted for 5,402,624 allocated bytes. Volume free space rose 7,340,032 bytes during D. A retained 20,434,944 allocated bytes and receives no savings credit. A whole-pass sample went from 68,217,507,840 to 67,692,535,808 free bytes, a **net decrease of 524,972,032 bytes** after preserving recovery material and removing disposable trials. Concurrent writes and APFS sharing prevent attribution of the volume delta to any single operation. No Git registration, existing worktree, branch, dependency cache, old backup, memory record or history was retired.

## One decision requested

Approve G1, G2, U and M together, subject to the gates below. This is a fixed list. Skip any changed item, unknown owner, active consumer or failed recovery check. Recheck open handles, task ownership, mounts, Git state and fresh remote evidence immediately before execution. A quiet process sample cannot prove inactivity. Keep the saved states until independently accepted. No blanket cleanup or substitutes.

| Item | Exact scope | Evidence and potential effect |
|---|---|---|
| G1 | 64 absent G1143 records listed below | 37,953,536 bytes of administration. Copies are retained. Use one native worktree removal per confirmed absent path. Stop if Git refuses or a path reappears. |
| G2 | 30 completed G1143 checkouts listed below | 2,801,442,816 allocated checkout bytes, including 2,801,319,936 reported private file bytes. Another 17,940,480 administrative bytes may be shared. Remove only through Git without force. Preserve branches. |
| U | X004, ordinary offline uv cache prune only, bounded by the local candidate manifest | Rehearsal removed 16,053,948,416 allocated bytes. Original file private size was 615,297,024 bytes. Require unchanged scope, recoverable VCS inputs and no environment or tool consumers. If the manager would touch anything else, skip U. |
| M | Accepted M1 boundary and both M2 names only | Keep the verified accepted M3 replacement with settings, identity, sidecars and restore evidence. Require a verified independent recovery copy before retirement. Two distinct inodes report only 32,768 private bytes together. Do not count logical sizes as savings. |

G2 and U together account for about **3.42 GB** of reported private file blocks. Real recovery may differ as sharing changes. No snapshot was reported on the sampled data volume. No credit is assumed for deleting one of two hard links, APFS clone siblings, administrative copies or the held December archive.

**G1** · T1665, T1666, T1671–T1708, T1710–T1712, T1715, T1716, T1718, T1719, T1723, T1725–T1727, T1729, T1730, T1732, T1735–T1737, T1739, T1741–T1746.

**G2** · T1884, T1885, T1894, T1906, T1912–T1917, T1919, T1922–T1927, T1930, T1932, T1936, T1938, T1939, T1942–T1944, T1946, T1955, T1961, T1972, T1973.

### Git evidence

The follow-up covered the linked records of ten relevant stores. It excluded empty platform stores. The counts below are registration counts, so the 60 copied pointers must never be added to the checkout count.

- All 470 absent registrations had readable HEADs and Git's missing-path indication. Their nearest existing ancestors were on local data storage. Verify mount availability again at removal. None was locked. Thirteen had operation markers and two had unmerged stage entries.
- G1143 had 82 missing records. Thirteen failed local safeguards. Five more lacked confirmed reachability from the checked live branch tips. The remaining 64 had an equal index, retained HEAD and reflog history, no outstanding operation and no overlapping path. The 58 distinct tips were readable from the isolated object copy. A disposable missing-checkout test proved selective removal while the moved files remained intact.
- Hold all 375 missing G124 records and all 13 in G003, G073 and G074. Copy ownership and restricted scopes are separate constraints. All 60 existing paths claimed by G124 pointed back to G1143. Preserve both sides. Seven further paths remained outside the verified scope.
- Of 256 present records with matching ownership, two had open-work signals, 133 matched a merged tip reachable on a live branch and 121 lacked that completion proof. These are triage signals. The 203 with tracked, untracked or ignored content overlap those categories. Only 39 survived initial file, index, history, PR and activity checks. Nine platform or release trees were held back.
- G2 matched 131,900 tracked files against Git blobs and executable modes. Each tree had two empty uninitialized gitlink directories. Every selected HEAD checked out cleanly and the test tree could be removed without force in a disposable repository using preserved objects. No project code ran. Repeat ownership, ignored-file, submodule and release checks before removal.

Private preservation covers five object stores at their existing history depth and 133 administrative records, including all proposed records and the identified operation or conflict cases. B0146, B0627 and B0669 were present in the saved tips. Their earlier comparison found 98, 1 and 1 commits beyond the checked peers. Preserve these tips regardless of subsequent publication. T1668 and T1721 retained 6 and 18 stage entries respectively. T1951 retained all 54 stage entries and 18 unresolved working files. The in-progress rebase state remains untouched. A marker alone does not establish a running rebase. No pointer repair, rebase change, mass prune or reset was performed.

### Cache and client evidence

The original uv cache measured about 19.76 GB. The first sandbox clone retained absolute links to the inaccessible source, invalidating that estimate. The second clone redirected 562 internal links to corresponding copied entries. With network access disabled, uv 0.9.15 removed 52 of 567 archives, cached environments and one temporary directory. Of these archives, 47 were referenced only from cached environments and five had no observed reference. The other 515 were retained. All 126 model-format and 89 certificate-format files flagged by extension matched distribution RECORD hashes. Two VCS origins still need recoverability checks. No change was made to the original cache.

Eleven additional dependency trees accounted for 3,125,882,880 allocated bytes in the baseline but only 32,768 measured private bytes in sampled regular files excluding hard links. All eleven had other ignored content. Hold them. Retain the active P37 build directory, installed environments, owner-managed plugin caches, active browser and package caches, client databases and authored X032, X033 and X040 material. The package-manager dry run mixed cache and installed runtime entries. Its total is excluded. No entire project qualifies for deletion.

## Recovery boundaries

| Point | Result | Disposition |
|---|---|---|
| M1 preliminary | 86,117 observations and 56,224 vector chunks matched the 758,194,176-byte preliminary M3 file | Keep both until the preliminary configuration boundary is independently established. |
| M1 accepted and M2 | 86,120 observations and 57,256 chunks matched the 758,714,368-byte accepted M3 file. The two M2 names share an inode. | Only these source files are in M. Both M1 WALs were empty. No M2 WAL was present. |
| M3 | Earlier and accepted snapshots remain distinct. The staged clone matched the accepted SHA-256. | Keep all compact files and recovery metadata. |
| M4 | Cloned the 23,571,783,680-byte December 2 main file and its 4,194,304-byte WAL together. Compacted the disposable pair to 235,155,456 bytes. All 46 table digests matched, including 59,535 observations. Both FTS checks passed. | Keep the original pair and the separate compact file. No contemporaneous settings were established. Never replay the old WAL over the compact copy. |
| M5 | Both distinct snapshots passed recovery checks with 85,930 and 86,002 observations. | Keep both. |
| M6 | Legacy index retained. | No action. |

The M1/M2 comparisons covered schema, storage version and ordered typed digests for 73 tables including shadow tables. Each isolated compact restore from M3 and M5 passed integrity, foreign key and four FTS checks. The archived device identity matched across all six tested compact files and both available settings copies. The M4 comparison included the historical WAL on an isolated copy. The checks establish database-level recovery. They did not start a worker, change the live database, verify historic provider access or measure search relevance. Same-volume clones share a failure domain.

## Project readiness

| Proposal | Local outcome |
|---|---|
| I1 · P06 | Root guidance now links the client’s conventions, approval gates, temporal rules and production controls. The nested rules remain effective. |
| I2 · P09 | Added reporting and language rules, change backup and data-write boundaries. |
| I3 · P10 | Linked the binding invariants and canonical specification. Kept historical generation, capital, key and operational constraints separate. |
| I4 · P11 | Added primary guidance for provider contracts and companion ownership. No propagation to P12 or P13. |
| I5 · P14 | Linked service, component and delivery rules. Preserved the owner's edits and separated local checks from provider calls. |
| I6 · P37 | An active branch changed during the pass. Applied the local-skill clarification on one managed, isolated worktree based on verified main. The owner checkout was not switched. Publication and integration remain with the project. |
| I7 · P38 | Added guidance for the outer index only. Nested source ownership remains unchanged. |

All 14 before and 14 after startup-input checks passed in fresh isolated Codex CLI processes. They compared actual global, root and nested text in order and checked the four local skill paths at both P37 scopes. These checks cover instruction discovery only. No project builds, provider requests, financial actions or deployments were required. The six root additions and one amendment remain local and uncommitted. No corporate instructions or data were transferred.

Scoped work can start at P03, P06, P07, P09, P10, P11, P14, P17 through G1143, P37 under the existing owner rules, and P38 at its outer root. Confirm current ownership and branch before editing. P37's clarification applies only in its dedicated tree. Keep P02, P04, P05, P15, P16 and P18–P36 subject to their existing holds. The private project map records real entry points, changes and limits.

## Harness preservation

Nine baseline checksums matched. The v1.1 tag and accepted main differ only by the three ORDER-021 documents. The global policy, marketplace manifest, installed Personal Engineering 0.7.0 cache and plugin source matched the accepted content. Repository validation covered 17 plugin skills. The strict installation check exited 1 because the local marketplace revision is still v1.1 while main advanced to the documentation commit. No component was refreshed. This is a revision mismatch with equal plugin bytes. Runtime, models, memory architecture, access settings, custom agents and tools remain outside this change.
