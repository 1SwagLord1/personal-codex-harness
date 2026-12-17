# Workspace inventory for Harness v1.1

17 December 2026 · Read-only workspace census, followed by a refresh of the accepted personal marketplace only. No project cleanup or instruction changes. See [cleanup decisions](CLEANUP_PLAN.md) and [project alignment](PROJECT_ALIGNMENT.md).

PR #15 passed its source checks at `04fed748b65801ce5133b2f45f5ac0d5f7ff1cf0`. The squash on `main` at `a72c3a73f368afd2e0bbfa40d343b3b8e1c96a0f` and the reviewed head have tree `1fdbbfae947e9af8bfe9373096d8116cc3176e4d`. [Main CI](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/50006949055) passed. The remote annotated tag `v1.1` peels to that main commit. This census precedes its own review branch.

Use the [accepted capability inventory](INVENTORY.md) and [machine-readable baseline](INVENTORY.json) for the installed names. The configured marketplace still pointed to the preceding main. After checking that the catalog and plugin were unchanged, only `personal-harness` was refreshed. `scripts/verify-install.sh` then matched the enabled 0.7.0 cache and marketplace to accepted main. No third-party update, policy activation or new plugin release.

## Findings that change a cleanup decision

* **Protect T1951.** Its Git index reports 18 unmerged paths. Seven other trees have a rebase reference. No filesystem age, merged PR or clean status resolves ownership.
* **Protect the actual 60 checkouts.** G124 claims paths owned by G1143. All 60 were independently mapped to the latter. The registrations describe 17 project-root paths and 43 release-area paths. Never count them twice.
* **Protect unpublished work.** B0146 has 98 commits beyond its peer. B0627 and B0669 have one each outside all compared live branch tips, with distinct heads. These three branches have complete comparison objects and non-shallow stores. Their exact tips did not match returned PR heads. Other remotes, tags or private backups could still contain them.
* **Keep the largest live build output.** P37 has 23,599,538,176 allocated bytes in its target directory and 699 matching open-file observations. The package cache under X004 and the alternate client store under X018 also need separate consumer decisions.
* **Keep recovery history.** X008 and X043 share physical data. The duplicated 23.57 GB rollback name points at the same inode. See the [APFS analysis](CLEANUP_PLAN.md#memory-recovery-sets).

## Scope and evidence

The inventory combines measurements taken at different times. Branch, checkout and allocation samples can drift. The 38 immediate workspace entries and 73 development surfaces below include selected home directories, configuration, client data, caches, toolchains, maintenance, recovery locations and additional registered worktrees. Traversal used file metadata without following symlinks. Personal media, unrelated documents, key material, credentials, private environment content and general system directories were out of scope. No historical transcripts or database rows were extracted. The census recorded six access errors under X063. A missing measurement is never a clean result.

Names are stable within this snapshot. P denotes a workspace entry, X a support location, G a common Git store, T a registration or associated path, B a local branch, A an observed commit identity and L a dangling link. Equal A codes denote equal object IDs. The private, owner-only crosswalk holds locations, normalized remote identities, branch names, full revisions, PR numbers, worktree paths, selected link targets and scoped evidence. It stays outside every repository. Restricted locations appear only as opaque identifiers and structural counts. No private project text is required to review the decisions.

Size is allocated MB (decimal, rounded, values under 0.005 can display as zero). Nested objects, shared Git stores, hard links and cloned storage overlap. Do not add rows to estimate savings. Use is the observed count of working directories / open-file records / absolute command references from a user-process sample. No process arguments were retained. Zero does not exclude consumers, inactive owners, relative paths, jobs or future use. The owner column identifies a dependency class, not an identity or authorization.

## Location register

Git counts physical markers. Config counts recognized project, agent, build, setup and documentation candidates. These include vendored examples. Their presence does not establish activation. Broken links are indexed below. KEEP protects a container even when a named child has a separate proposal.

| ID | Purpose | MB | Git | Config | Broken | Use | Owner class | Class | Reason |
|---|---|---:|---:|---:|---:|---|---|---|---|
| P01 | Workspace metadata | 0.03 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | User layout state |
| P02 | Unversioned working materials | 1.83 | 0 | 0 | 0 | 0/0/0 | project owner | REVIEW | No repository boundary. Owner and provenance unresolved. |
| P03 | CLI project | 2.13 | 1 | 5 | 0 | 0/0/0 | project owner | KEEP | Current modifications and untracked inputs. Product name is intentional. |
| P04 | Restricted collection A | 10488.02 | 72 | 3900 | 1 | 0/0/0 | restricted owner | KEEP | Independent roots. Keep provider and data restrictions in their own scopes. |
| P05 | Restricted collection B | 2436.26 | 29 | 163 | 10 | 0/1/0 | restricted owner | KEEP | Worktrees, unknown registrations and consumer evidence. |
| P06 | Ingestion and query service | 498.84 | 1 | 10 | 0 | 0/0/0 | project owner | KEEP | Untracked inputs. Client settings depend on local paths. |
| P07 | Personal Codex Harness | 2.13 | 1 | 23 | 0 | 19/20/0 | project owner | KEEP | Release baseline, marketplace and maintenance source. |
| P08 | Workspace index | 0.00 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Human navigation. Does not confer policy. |
| P09 | Local reporting utility | 0.06 | 0 | 1 | 0 | 0/0/0 | project owner | KEEP | No remote safety net. Preserve report inputs. |
| P10 | Earlier service generation | 302.28 | 6 | 10 | 0 | 0/0/0 | project owner | KEEP | 98 commits outside primary remote branch tips. |
| P11 | Application primary checkout | 154.08 | 1 | 3 | 0 | 0/0/0 | project owner | KEEP | Shared store, local changes and ignored state. |
| P12 | Application companion A | 2.31 | 1 | 3 | 0 | 0/0/0 | project owner | KEEP | Shared store and untracked input. |
| P13 | Application companion B | 141.48 | 1 | 3 | 0 | 0/0/0 | project owner | KEEP | Shared store, local changes and untracked inputs. |
| P14 | HTTP service | 210.84 | 1 | 4 | 0 | 0/0/0 | project owner | KEEP | Remote tip unavailable locally. Dirty tree. |
| P15 | Unassigned container | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Contains a file. No owner decision. |
| P16 | Managed tree container | 376.19 | 1 | 8 | 0 | 0/0/0 | P17 custodian | KEEP | Operation marker and adjacent material. |
| P17 | Stateful system and nested checkouts | 22909.95 | 128 | 210 | 0 | 0/0/0 | P17 custodian | KEEP | Separate store copy, unresolved index and checkout ownership. |
| P18 | Linked checkout of P17 | 55.71 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P19 | Linked checkout of P17 | 61.55 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P20 | Linked checkout of P17 | 56.33 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P21 | Linked checkout of P17 | 56.31 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P22 | Linked checkout of P17 | 55.76 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P23 | Linked checkout of P17 | 373.22 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep linked state and build dependencies. |
| P24 | Linked checkout of P17 | 373.25 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep linked state and build dependencies. |
| P25 | Linked checkout of P17 | 55.70 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P26 | Linked checkout of P17 | 55.71 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P27 | Linked checkout of P17 | 56.41 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P28 | Linked checkout of P17 | 60.97 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P29 | Linked checkout of P17 | 55.77 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P30 | Linked checkout of P17 | 56.33 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Retain. Operation marker. |
| P31 | Linked checkout of P17 | 57.27 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P32 | Linked checkout of P17 | 55.71 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P33 | Linked checkout of P17 | 61.55 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P34 | Linked checkout of P17 | 55.71 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P35 | Linked checkout of P17 | 55.71 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P36 | Linked checkout of P17 | 56.40 | 1 | 13 | 0 | 0/0/0 | P17 custodian | KEEP | Keep the actual owner and inspect both registrations. |
| P37 | Current systems project | 23661.04 | 1 | 8 | 0 | 46/897/0 | project owner | KEEP | Live consumers, untracked data, two branch tips at risk. |
| P38 | Reference collection and nested sources | 646.98 | 41 | 6 | 0 | 0/0/0 | project owner | KEEP | Outer root has no remote. Nested sources have their own owners. |
| X001 | User discovery links | 0.00 | 0 | 0 | 0 | 0/0/0 | Harness or platform | KEEP | Seven discovery links. Retain their targets. |
| X002 | Login shell profile | 0.00 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X003 | JS runtime and packages | 919.67 | 0 | 0 | 0 | 0/2/2 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X004 | Tool caches and model data | 22264.49 | 3 | 0 | 4 | 0/0/0 | tool cache | KEEP | Shared cache contains independent Git stores. |
| X005 | Agent client state | 0.05 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X006 | Rust registry and CLI | 983.70 | 1 | 8 | 0 | 0/6522/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X007 | Other agent client, plugins and history | 3926.02 | 6 | 7095 | 0 | 0/0/2 | local owner | KEEP | Separate client and plugin sources. Do not equate copies with registrations. |
| X008 | Memory data, worker state and recovery | 53388.11 | 0 | 2 | 0 | 4/32/2 | Harness or platform | KEEP | Live and recovery data. See M1–M6. |
| X009 | Other client preferences | 0.24 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X010 | Earlier settings copy | 0.06 | 0 | 1 | 0 | 0/0/0 | local owner | REVIEW | Check configuration provenance. |
| X011 | CodeGraph state | 0.00 | 0 | 0 | 0 | 0/0/0 | Harness or platform | KEEP | Managed by its consumer. Preserve state. |
| X012 | IDE tools and extensions | 1125.83 | 0 | 0 | 2 | 0/1/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X013 | Codex runtime, sessions, skill caches and worktrees | 54590.01 | 1036 | 12235 | 24 | 0/103/3 | Harness or platform | KEEP | Includes history, backups, native stores and managed trees. |
| X014 | Scoped CLI configuration | 149.42 | 1 | 19 | 0 | 0/6/0 | local owner | KEEP | Per-client and provider settings. |
| X015 | Editor agent state | 7.77 | 0 | 10 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X016 | Provider CLI state | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X017 | Earlier graph state | 1.37 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | No global reactivation. Check legacy consumers. |
| X018 | Local binaries, package data and other client state | 10597.14 | 2 | 36 | 0 | 0/0/0 | local owner | KEEP | Executable paths and a large alternative client data area. |
| X019 | JVM artifact cache | 44.00 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X020 | Type checker cache | 9.49 | 0 | 0 | 0 | 0/0/0 | tool cache | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X021 | JS package cache | 3772.88 | 0 | 0 | 0 | 0/13/13 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X022 | Alternative coding client | 66.94 | 0 | 87 | 0 | 0/0/0 | local owner | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X023 | Shell profile | 0.00 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X024 | Python lint cache | 0.01 | 0 | 0 | 0 | 0/0/0 | tool cache | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X025 | Rust toolchains | 2341.74 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X026 | SDK manager | 859.69 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X027 | Project operational data | 337.42 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Preserve outside consolidation. |
| X028 | Editor extensions | 931.22 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X029 | Editor shared state | 0.02 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X030 | Shell startup | 0.00 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X031 | Interactive shell configuration | 0.00 | 0 | 1 | 0 | 0/0/0 | local owner | KEEP | Older tool references remain. Preserve startup behavior. |
| X032 | Earlier methodology checkout | 728.39 | 1 | 1107 | 0 | 0/0/0 | local owner | REVIEW | 21 changed paths and 11 untracked. |
| X033 | Standalone marketplace checkout | 10.05 | 1 | 95 | 0 | 0/0/0 | local owner | REVIEW | Separate marketplace and ignored data. |
| X034 | Client import diagnostic | 4.73 | 0 | 0 | 0 | 0/0/0 | import owner | ARCHIVE | Possible unique test state. No observed handle. |
| X035 | Client import rehearsal | 3.60 | 0 | 0 | 0 | 0/0/0 | import owner | ARCHIVE | Possible unique test state. No observed handle. |
| X036 | Client import test | 4.73 | 0 | 0 | 0 | 0/0/0 | import owner | ARCHIVE | Possible unique test state. No observed handle. |
| X037 | Client import staging | 3.54 | 0 | 0 | 0 | 0/0/0 | import owner | ARCHIVE | Possible unique test state. No observed handle. |
| X038 | Client smoke sandbox | 3.83 | 0 | 0 | 0 | 0/0/0 | import owner | ARCHIVE | Possible unique test state. No observed handle. |
| X039 | Standalone plugin folder | 0.01 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X040 | Custom skill checkout | 12.95 | 1 | 88 | 0 | 0/0/0 | local owner | REVIEW | Three changed paths. Preserve local authorship. |
| X041 | Project toolchain binaries | 152.80 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X042 | Project toolchain cache | 260.15 | 0 | 0 | 0 | 0/0/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X043 | Harness updater, recovery and archived sources | 76228.62 | 1 | 227 | 2 | 0/2/0 | Harness or platform | KEEP | Retain maintenance and recovery sets. |
| X044 | Desktop application support | 0.00 | 0 | 0 | 0 | 0/0/0 | Harness or platform | KEEP | Managed by its consumer. Preserve state. |
| X045 | Package manager state | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X046 | IDE derived builds | 0.00 | 0 | 0 | 0 | 0/0/0 | tool cache | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X047 | Package manager cache | 577.92 | 0 | 0 | 2 | 0/0/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X048 | Desktop cache | 129.18 | 0 | 0 | 0 | 0/0/0 | Harness or platform | KEEP | Managed by its consumer. Preserve state. |
| X049 | Python installer cache | 0.04 | 0 | 0 | 0 | 0/0/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X050 | Browser test runtimes | 581.30 | 0 | 0 | 0 | 0/1/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X051 | Native build cache | 199.92 | 0 | 0 | 0 | 0/0/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X052 | Other agent client cache | 1.89 | 0 | 0 | 0 | 0/0/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X053 | Offline advisory databases | 276.07 | 0 | 0 | 0 | 0/0/0 | Harness or platform | KEEP | Keep offline availability. |
| X054 | Desktop system cache | 0.96 | 0 | 0 | 0 | 0/0/0 | Harness or platform | KEEP | Managed by its consumer. Preserve state. |
| X055 | Python tool cache | 140.75 | 0 | 0 | 0 | 0/0/0 | tool cache | KEEP | Managed by its consumer. Preserve state. |
| X056 | Editor settings | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X057 | Harness maintenance registration | 0.00 | 0 | 1 | 0 | 0/0/0 | Harness or platform | KEEP | Only the accepted maintenance registration. |
| X058 | Protected configuration metadata | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Contents excluded. Do not source or relocate. |
| X059 | Release staging | 0.00 | 0 | 0 | 0 | 0/0/0 | P17 custodian | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X060 | Skill authoring directory | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X061 | Local graph metadata | 0.48 | 0 | 1 | 0 | 0/0/0 | local owner | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X062 | Branch recovery record | 0.01 | 0 | 0 | 0 | 0/0/0 | P17 custodian | KEEP | Protect branch recovery evidence. |
| X063 | Release worktrees and supporting files | 6099.10 | 62 | 127 | 0 | 0/0/0 | P17 custodian | KEEP | Six access gaps, collision paths and separate stores. |
| X064 | Quarantined release material | 0.02 | 0 | 0 | 0 | 0/0/0 | P17 custodian | KEEP | Keep quarantine boundary. |
| X065 | Earlier methodology state | 271.84 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Potential author material. |
| X066 | CLI routing data | 0.43 | 0 | 1 | 0 | 0/0/0 | local owner | REVIEW | Check CLI consumer first. |
| X067 | Terminal library state | 2.32 | 0 | 0 | 0 | 0/0/0 | local owner | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X068 | Restricted tool state | 7.27 | 0 | 0 | 0 | 0/0/0 | restricted owner | KEEP | Managed by its consumer. Preserve state. |
| X069 | Project data | 11.26 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X070 | Other agent support | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X071 | Release scratch | 0.00 | 0 | 0 | 0 | 0/0/0 | P17 custodian | REVIEW | Owner, uniqueness or reproducibility unconfirmed. |
| X072 | Container CLI links | 0.00 | 0 | 0 | 0 | 0/2/0 | local owner | KEEP | Managed by its consumer. Preserve state. |
| X073 | Editor snippets | 0.00 | 0 | 0 | 0 | 0/0/0 | local owner | KEEP | Managed by its consumer. Preserve state. |

## Support resources

The owner-only ledger covers 11,305 measured subtrees or files and 25,752 configuration, instruction or manifest candidates. It records file sizes and parent IDs. Selected directories with application markers are indexed separately. Nested packages are not independent projects by default.

| Parent | Scope | Current treatment |
|---|---|---|
| X001 / X013 | Seven explicit NMT links, Codex plugin cache, marketplace sources, agent files and native memory stores | Keep links and targets together. The working marketplace is G1115. Retain the older G1127 copy under platform management. |
| X007 / X032 / X033 / X040 | Other client, seven marketplace directories, three cache groups and independent checkouts | Client state can outlive a Codex registration. Preserve edits and identify consumers before archiving. |
| X013 | 46 backup entries, 69 checkout paths, temporary stores, history, packages and sessions | History, private settings and native stores are protected. Never sweep the parent. |
| X004 | Package cache, about 19.7 GB for one Python tool, plus runtimes, browser diagnostics, models and other client caches | Treat each manager as the owner. Establish reproducibility and offline needs before eviction. |
| X018 | Local CLI targets and application data, including an alternate client tree of about 8.76 GB | Treat databases and client work as unique. No cache inference. |
| X043 / X057 | Accepted maintenance implementation, recovery sources and the existing job | Keep executable paths and its single registration stable. |
| X063 | Release staging and separate clones | Six access gaps remain. No cleanup or permission changes. |

The following measured build/cache classes cover all recognized cache roots. Largest means one allocation under that location. The class can include nested cache directories and project-specific artifacts. No general cache purge is proposed.

| Parent | Cache roots | Largest MB |
|---|---:|---:|
| P03 | 1 | 0.24 |
| P04 | 65 | 510.46 |
| P05 | 184 | 335.73 |
| P06 | 4 | 475.23 |
| P09 | 1 | 0.01 |
| P10 | 42 | 123.24 |
| P11 | 3 | 143.24 |
| P12 | 1 | 0.70 |
| P13 | 3 | 136.97 |
| P14 | 5 | 101.95 |
| P16 | 1 | 284.17 |
| P17 | 71 | 692.47 |
| P23 | 1 | 284.17 |
| P24 | 1 | 284.17 |
| P28 | 1 | 3.69 |
| P37 | 14 | 23599.54 |
| P38 | 15 | 4.88 |
| X003 | 44 | 7.48 |
| X004 | 2 | 22264.49 |
| X006 | 16 | 55.57 |
| X007 | 21 | 855.92 |
| X008 | 1 | 298.22 |
| X011 | 1 | 0.00 |
| X013 | 127 | 551.84 |
| X014 | 1 | 111.86 |
| X015 | 1 | 6.93 |
| X017 | 1 | 1.37 |
| X018 | 13 | 90.73 |
| X020 | 1 | 9.49 |
| X021 | 26 | 1173.16 |
| X022 | 1 | 64.12 |
| X024 | 1 | 0.01 |
| X025 | 1 | 0.01 |
| X026 | 1 | 0.00 |
| X028 | 2 | 10.09 |
| X032 | 6 | 399.99 |
| X043 | 13 | 577.99 |
| X046 | 1 | 0.00 |
| X055 | 2 | 58.73 |
| X063 | 88 | 284.17 |
| X066 | 1 | 0.24 |
| X068 | 1 | 0.01 |

### Link exceptions

All 45 checks still resolved to missing targets. Preserve the link until the owner can distinguish a stale target, generated dependency or missing installation. Link size does not measure target data.

| Parent | Links | Action |
|---|---|---|
| P04 | L001 | REVIEW |
| P05 | L002–L011 | REVIEW |
| X004 | L012–L015 | REVIEW |
| X012 | L016–L017 | REVIEW |
| X013 | L018–L041 | REVIEW |
| X043 | L042–L043 | REVIEW |
| X047 | L044–L045 | REVIEW |

## Git evidence

1,419 physical markers mapped to 1,161 stores and one empty cache sentinel (G169). The 937 bare temporary stores G177–G1113 have no detected packs, loose object directories, references, alternates or logs. Their corresponding T rows are compacted below. They occupy about 3.84 MB together. Leave them to the platform. The other 224 stores include regular repositories, copies, submodules, client-owned and internal stores.

Git emitted 1,954 rows. A further 51 physical checkout paths were associated by common directory. Among the resulting 2,005 rows, 479 were status-checked, 470 were absent on disk, seven had unverified locations outside the inspected roots, 60 belonged to a different store, 52 were administrative records and 937 were bare. Git flagged 477 prunable, including those seven uncertain paths. No worktree lock or stash entry was observed. Preserve three unborn HEADs. Status used all untracked files and separate submodule checks. Ignored entries may be whole directories. An ignored-file count cannot establish recoverability.

Of 479 checked checkouts, 155 had tracked or untracked changes, 58 had tracked changes and 129 had untracked files. There were 4,217 changed paths, 394 staged and 2,416 untracked, with ignored entries in 209 trees. These are path observations across checkouts, not distinct content. Operation references were present at T1762, T1805, T1863, T1876, T1887, T1890 and T1969. A leftover reference alone does not establish a running rebase.

For eight authorized remote identities across 13 stores, read current branch heads and paginated PR metadata without writing remote refs. The other stores used locally cached tracking refs (198), lacked confirmed remote refs (4) or had no remote (9). The primary remote is origin when available. One store also has a secondary remote. No corporate remote was queried. PR matches refer to exact source heads returned for that identity. Same-name associations remain separate. Forks, rewritten heads and missing PR data limit inference.

Across 1,438 local branch names, 1,013 matched their compared tip, 31 had a measured ahead/behind delta, 110 differed without a local comparison object, 269 had no corresponding branch in the evidence and 15 had unknown peer state. Exact PR heads matched 873 branch rows, including 42 with no matching peer name. Remote reachability counts were positive on 69 rows and unavailable on 16. A positive count is provisional in a shallow store or with missing remote objects. Do not sum overlapping histories.

### Repeated remote identities

Matching identity is a lead. Different checkout purpose, local history, configuration and working data survive a common remote.

| Remote | Common stores |
|---|---|
| D01 | G001, G051 |
| R010 | G004, G075 |
| R024 | G018, G1129, G1132 |
| R056 | G050, G1117, G1121–G1123, G1141–G1142, G1147 |
| R059 | G054, G175–G176, G1114, G1150 |
| R060 | G055, G1126, G1148 |
| R065 | G060, G1118, G1124 |
| R071 | G066, G173, G1119, G1125, G1137–G1138, G1140 |
| R072 | G067, G1130, G1133, G1149 |
| R073 | G068, G1120, G1139 |
| R074 | G069, G1144 |
| R075 | G070, G1131, G1134 |
| D05 | G080, G1115, G1127 |
| R082 | G082, G085, G089, G092, G094, G097, G099, G102, G104, G107, G109, G112, G114, G117, G119, G122, G1153, G1156, G1158, G1161 |
| R083 | G083, G090, G095, G100, G105, G110, G115, G120, G1154, G1159 |
| R084 | G084, G091, G096, G101, G106, G111, G116, G121, G1155, G1160 |
| R085 | G086, G093, G098, G103, G108, G113, G118, G123, G1157, G1162 |
| D07 | G124, G1143, G1151–G1152 |
| R128 | G171–G172 |

### Store index

Location is the observed parent set, including linked paths. Evidence shows the usable count of distinct peer tips over those compared. S marks shallow history. Preserve all stores. REVIEW applies to missing, ambiguous or managed temporary objects. Every non-bare branch and checkout row follows in the compact ledger.

| Store | Locations | Remote | Evidence | Objects | Local branches | Paths |
|---|---|---|---|---|---|---|
| G001 | P03 | D01 | live | 15/15 | B0001 | T0001 |
| G002 | P04 | R009 | cached | 176/176 | B0002–B0003 | T0002–T0003 |
| G003 | P04 | - | none | 0/0 | B0004–B0008 | T0004–T0008 |
| G004 | P04 | R010 | cached | 1/1 S | B0009 | T0009 |
| G005 | P04 | R011 | cached | 1/1 S | B0010 | T0010 |
| G006 | P04 | R012 | cached | 1/1 S | B0011 | T0011 |
| G007 | P04 | R013 | cached | 1/1 S | B0012 | T0012 |
| G008 | P04 | R014 | cached | 1/1 S | B0013 | T0013 |
| G009 | P04 | R015 | cached | 1/1 S | B0014 | T0014 |
| G010 | P04 | R016 | cached | 1/1 S | B0015 | T0015 |
| G011 | P04 | R017 | cached | 1/1 S | B0016 | T0016 |
| G012 | P04 | R018 | cached | 1/1 S | B0017 | T0017 |
| G013 | P04 | R019 | cached | 1/1 S | B0018 | T0018 |
| G014 | P04 | R020 | cached | 1/1 S | B0019 | T0019 |
| G015 | P04 | R021 | cached | 1/1 S | B0020 | T0020 |
| G016 | P04 | R022 | cached | 1/1 S | B0021 | T0021 |
| G017 | P04 | R023 | cached | 1/1 S | B0022 | T0022 |
| G018 | P04 | R024 | cached | 1/1 S | B0023 | T0023 |
| G019 | P04 | R025 | cached | 1/1 S | B0024 | T0024 |
| G020 | P04 | R026 | cached | 1/1 S | B0025 | T0025 |
| G021 | P04 | R027 | cached | 1/1 S | B0026 | T0026 |
| G022 | P04 | R028 | cached | 1/1 S | B0027 | T0027 |
| G023 | P04 | R029 | cached | 1/1 S | B0028 | T0028 |
| G024 | P04 | R030 | cached | 1/1 S | B0029 | T0029 |
| G025 | P04 | R031 | cached | 1/1 S | B0030 | T0030 |
| G026 | P04 | R032 | cached | 1/1 S | B0031 | T0031 |
| G027 | P04 | R033 | cached | 1/1 S | B0032 | T0032 |
| G028 | P04 | R034 | cached | 1/1 S | B0033 | T0033 |
| G029 | P04 | R035 | cached | 1/1 S | B0034 | T0034 |
| G030 | P04 | R036 | cached | 1/1 S | B0035 | T0035 |
| G031 | P04 | R037 | cached | 1/1 S | B0036 | T0036 |
| G032 | P04 | R038 | cached | 1/1 S | B0037 | T0037 |
| G033 | P04 | R039 | cached | 1/1 S | B0038 | T0038 |
| G034 | P04 | R040 | cached | 1/1 S | B0039 | T0039 |
| G035 | P04 | R041 | cached | 1/1 S | B0040 | T0040 |
| G036 | P04 | R042 | cached | 1/1 S | B0041 | T0041 |
| G037 | P04 | R043 | cached | 1/1 S | B0042 | T0042 |
| G038 | P04 | R044 | cached | 1/1 S | B0043 | T0043 |
| G039 | P04 | R045 | cached | 1/1 S | B0044 | T0044 |
| G040 | P04 | R046 | cached | 1/1 | B0045 | T0045 |
| G041 | P04 | R047 | cached | 1/1 S | B0046 | T0046 |
| G042 | P04 | R048 | cached | 1/1 S | B0047 | T0047 |
| G043 | P04 | R049 | cached | 1/1 S | B0048 | T0048 |
| G044 | P04 | R050 | cached | 1/1 S | B0049 | T0049 |
| G045 | P04 | R051 | cached | 1/1 S | B0050 | T0050 |
| G046 | P04 | R052 | cached | 1/1 S | B0051 | T0051 |
| G047 | P04 | R053 | cached | 1/1 S | B0052 | T0052 |
| G048 | P04 | R054 | cached | 1/1 S | B0053 | T0053 |
| G049 | P04 | R055 | cached | 1/1 S | B0054 | T0054 |
| G050 | P04 | R056 | cached | 1/1 S | B0055 | T0055 |
| G051 | P04 | D01 | cached | 1/1 S | B0056 | T0056 |
| G052 | P04 | R057 | cached | 1/1 S | B0057 | T0057 |
| G053 | P04 | R058 | cached | 1/1 S | B0058 | T0058 |
| G054 | P04 | R059 | cached | 1/1 S | B0059 | T0059 |
| G055 | P04 | R060 | cached | 1/1 S | B0060 | T0060 |
| G056 | P04 | R061 | cached | 1/1 S | B0061 | T0061 |
| G057 | P04 | R062 | cached | 1/1 S | B0062 | T0062 |
| G058 | P04 | R063 | cached | 1/1 S | B0063 | T0063 |
| G059 | P04 | R064 | cached | 1/1 S | B0064 | T0064 |
| G060 | P04 | R065 | cached | 1/1 S | B0065 | T0065 |
| G061 | P04 | R066 | cached | 1/1 S | B0066 | T0066 |
| G062 | P04 | R067 | cached | 1/1 S | B0067 | T0067 |
| G063 | P04 | R068 | cached | 1/1 S | B0068 | T0068 |
| G064 | P04 | R069 | cached | 1/1 S | B0069 | T0069 |
| G065 | P04 | R070 | cached | 1/1 S | B0070 | T0070 |
| G066 | P04 | R071 | cached | 1/1 S | B0071 | T0071 |
| G067 | P04 | R072 | cached | 1/1 S | B0072 | T0072 |
| G068 | P04 | R073 | cached | 1/1 S | B0073 | T0073 |
| G069 | P04 | R074 | cached | 1/1 S | B0074 | T0074 |
| G070 | P04 | R075 | cached | 1/1 S | B0075 | T0075 |
| G071 | P04 | R076 | cached | 1/1 S | B0076 | T0076 |
| G072 | P04 | R077 | cached | 1/1 S | B0077 | T0077 |
| G073 | P05 | R078 | cached | 11/11 | B0078–B0089 | T0078–T0088 |
| G074 | P05 | - | none | 0/0 | B0090–B0094 | T0089–T0093 |
| G075 | P05 | R010 | cached | 1/1 S | B0095 | T0094 |
| G076 | P05 | R079 | cached | 1/1 | B0096–B0121 | T0095–T0120 |
| G077 | P05 | R080 | cached | 6/6 | B0122 | T0121 |
| G078 | P05 | R081 | cached | 3/3 | B0123 | T0122 |
| G079 | P06 | D03 | live | 9/9 | B0124–B0129 | T0123 |
| G080 | P07 | D05 | live | 17/17 | B0130–B0145 | T0124 |
| G081 | P10 | D06 | live | 2/2 | B0146–B0147 | T0125 |
| G082 | P10 | R082 | cached | 15/15 | B0148 | T0126–T0127 |
| G083 | P10 | R083 | cached | 68/68 | B0149 | T0128–T0129 |
| G084 | P10 | R084 | cached | 1/1 | B0150 | T0130–T0131 |
| G085 | P10 | R082 | cached | 15/15 | B0151 | T0132–T0133 |
| G086 | P10 | R085 | cached | 4/4 | B0152 | T0134–T0135 |
| G087 | P11–P13 | D02 | live | 1/1 | B0153–B0155 | T0136–T0138 |
| G088 | P14 | D04 | live | 0/1 | B0156 | T0139 |
| G089 | P17 | R082 | cached | 17/17 | B0157 | T0140–T0141 |
| G090 | P17 | R083 | cached | 67/67 | B0158 | T0142–T0143 |
| G091 | P17 | R084 | cached | 1/1 | B0159 | T0144–T0145 |
| G092 | P17 | R082 | cached | 15/15 | B0160 | T0146–T0147 |
| G093 | P17 | R085 | cached | 4/4 | B0161 | T0148–T0149 |
| G094 | P17 | R082 | cached | 16/16 | B0162 | T0150–T0151 |
| G095 | P17 | R083 | cached | 79/79 | B0163 | T0152–T0153 |
| G096 | P17 | R084 | cached | 1/1 | B0164 | T0154–T0155 |
| G097 | P17 | R082 | cached | 16/16 | B0165 | T0156–T0157 |
| G098 | P17 | R085 | cached | 4/4 | B0166 | T0158–T0159 |
| G099 | P17 | R082 | cached | 16/16 | B0167 | T0160–T0161 |
| G100 | P17 | R083 | cached | 79/79 | B0168 | T0162–T0163 |
| G101 | P17 | R084 | cached | 1/1 | B0169 | T0164–T0165 |
| G102 | P17 | R082 | cached | 16/16 | B0170 | T0166–T0167 |
| G103 | P17 | R085 | cached | 4/4 | B0171 | T0168–T0169 |
| G104 | P17 | R082 | cached | 16/16 | B0172 | T0170–T0171 |
| G105 | P17 | R083 | cached | 80/80 | B0173 | T0172–T0173 |
| G106 | P17 | R084 | cached | 1/1 | B0174 | T0174–T0175 |
| G107 | P17 | R082 | cached | 16/16 | B0175 | T0176–T0177 |
| G108 | P17 | R085 | cached | 4/4 | B0176 | T0178–T0179 |
| G109 | P17 | R082 | cached | 16/16 | B0177 | T0180–T0181 |
| G110 | P17 | R083 | cached | 79/79 | B0178 | T0182–T0183 |
| G111 | P17 | R084 | cached | 1/1 | B0179 | T0184–T0185 |
| G112 | P17 | R082 | cached | 16/16 | B0180 | T0186–T0187 |
| G113 | P17 | R085 | cached | 4/4 | B0181 | T0188–T0189 |
| G114 | P17 | R082 | cached | 16/16 | B0182 | T0190–T0191 |
| G115 | P17 | R083 | cached | 79/79 | B0183 | T0192–T0193 |
| G116 | P17 | R084 | cached | 1/1 | B0184 | T0194–T0195 |
| G117 | P17 | R082 | cached | 16/16 | B0185 | T0196–T0197 |
| G118 | P17 | R085 | cached | 4/4 | B0186 | T0198–T0199 |
| G119 | P17 | R082 | cached | 16/16 | B0187 | T0200–T0201 |
| G120 | P17 | R083 | cached | 82/82 | B0188 | T0202–T0203 |
| G121 | P17 | R084 | cached | 1/1 | B0189 | T0204–T0205 |
| G122 | P17 | R082 | cached | 16/16 | B0190 | T0206–T0207 |
| G123 | P17 | R085 | cached | 4/4 | B0191 | T0208–T0209 |
| G124 | P17 | D07 | live | 356/525 S | B0192–B0598 | T0210–T0645 |
| G125 | P37 | D08 | live | 81/81 | B0599–B0683 | T0646 |
| G126 | P38 | - | none | 0/0 | B0684 | T0647 |
| G127 | P38 | R086 | cached | 1/1 | B0685 | T0648 |
| G128 | P38 | R087 | cached | 1/1 | B0686 | T0649 |
| G129 | P38 | R088 | cached | 1/1 | B0687 | T0650 |
| G130 | P38 | R089 | cached | 1/1 | B0688 | T0651 |
| G131 | P38 | R090 | cached | 3/3 | B0689 | T0652 |
| G132 | P38 | R091 | cached | 23/23 | B0690 | T0653 |
| G133 | P38 | R092 | cached | 2/2 | B0691 | T0654 |
| G134 | P38 | R093 | cached | 1/1 | B0692 | T0655 |
| G135 | P38 | R094 | cached | 6/6 | B0693 | T0656 |
| G136 | P38 | R095 | cached | 8/8 | B0694 | T0657 |
| G137 | P38 | R096 | cached | 4/4 | B0695 | T0658 |
| G138 | P38 | R097 | cached | 10/10 | B0696 | T0659 |
| G139 | P38 | R098 | cached | 1/1 | B0697 | T0660 |
| G140 | P38 | R099 | cached | 1/1 | B0698 | T0661 |
| G141 | P38 | R100 | cached | 1/1 | B0699 | T0662 |
| G142 | P38 | R101 | cached | 1/1 | B0700 | T0663 |
| G143 | P38 | R102 | cached | 3/3 | B0701 | T0664 |
| G144 | P38 | R103 | cached | 34/34 | B0702 | T0665 |
| G145 | P38 | R104 | cached | 8/8 | B0703 | T0666 |
| G146 | P38 | R105 | cached | 13/13 | B0704 | T0667 |
| G147 | P38 | R106 | cached | 6/6 | B0705 | T0668 |
| G148 | P38 | R107 | cached | 1/1 | B0706 | T0669 |
| G149 | P38 | R108 | cached | 1/1 | B0707 | T0670 |
| G150 | P38 | R109 | cached | 5/5 | B0708 | T0671 |
| G151 | P38 | R110 | cached | 19/19 | B0709 | T0672 |
| G152 | P38 | R111 | cached | 1/1 | B0710 | T0673 |
| G153 | P38 | R112 | cached | 1/1 | B0711 | T0674 |
| G154 | P38 | R113 | cached | 1/1 | B0712 | T0675 |
| G155 | P38 | R114 | cached | 1/1 | B0713 | T0676 |
| G156 | P38 | R115 | cached | 1/1 | B0714 | T0677 |
| G157 | P38 | R116 | cached | 1/1 | B0715 | T0678 |
| G158 | P38 | R117 | cached | 1/1 | B0716 | T0679 |
| G159 | P38 | R118 | cached | 1/1 | B0717 | T0680 |
| G160 | P38 | R119 | cached | 2/2 | B0718 | T0681 |
| G161 | P38 | R120 | cached | 1/1 | B0719 | T0682 |
| G162 | P38 | R121 | cached | 1/1 | B0720 | T0683 |
| G163 | P38 | R122 | cached | 1/1 | B0721 | T0684 |
| G164 | P38 | R123 | cached | 43/43 | B0722 | T0685 |
| G165 | P38 | R124 | cached | 2/2 | B0723 | T0686 |
| G166 | P38 | R125 | cached | 4/4 | B0724 | T0687 |
| G167 | X004 | R126 | unverified | 0/0 | B0725 | T0688 |
| G168 | X004 | - | none | 0/0 | - | T0689 |
| G169 | X004 | – | Empty sentinel, skipped | – | – | – |
| G170 | X006 | R127 | cached | 27/27 | B0726 | T0690 |
| G171 | X007 | R128 | cached | 1/1 S | B0727 | T0691 |
| G172 | X007 | R128 | cached | 1/1 S | B0728 | T0692 |
| G173 | X007 | R071 | cached | 1/1 S | B0729 | T0693 |
| G174 | X007 | R129 | cached | 1/1 S | B0730 | T0694 |
| G175 | X007 | R059 | cached | 1/1 S | B0731 | T0695 |
| G176 | X007 | R059 | cached | 1/1 S | B0732 | T0696 |
| G177–G1113 | X013 | – | Bare, one path per store | – | – | T0697–T1633 |
| G1114 | X013 | R059 | unverified | 0/0 S | - | T1634 |
| G1115 | X013 | D05 | live | 17/17 | B0733 | T1635 |
| G1116 | X013 | - | none | 0/0 S | B0734 | T1636 |
| G1117 | X013 | R056 | cached | 141/141 | B0735 | T1637 |
| G1118 | X013 | R065 | cached | 168/168 | B0736 | T1638 |
| G1119 | X013 | R071 | cached | 79/79 | B0737 | T1639 |
| G1120 | X013 | R073 | cached | 192/192 | B0738 | T1640 |
| G1121 | X013 | R056 | cached | 141/141 | B0739 | T1641 |
| G1122 | X013 | R056 | cached | 65/65 | B0740 | T1642 |
| G1123 | X013 | R056 | cached | 65/65 | B0741 | T1643 |
| G1124 | X013 | R065 | cached | 167/167 | B0742 | T1644 |
| G1125 | X013 | R071 | cached | 79/79 | B0743 | T1645 |
| G1126 | X013 | R060 | cached | 1057/1057 | B0744 | T1646 |
| G1127 | X013 | D05 | live | 1/17 | B0745–B0746 | T1647 |
| G1128 | X013 | R130 | cached | 159/159 | B0747 | T1648 |
| G1129 | X013 | R024 | cached | 97/97 | B0748 | T1649 |
| G1130 | X013 | R072 | cached | 1/1 | B0749 | T1650 |
| G1131 | X013 | R075 | cached | 17/17 | B0750 | T1651 |
| G1132 | X013 | R024 | cached | 97/97 | B0751 | T1652 |
| G1133 | X013 | R072 | cached | 1/1 | B0752 | T1653 |
| G1134 | X013 | R075 | cached | 17/17 | B0753 | T1654 |
| G1135 | X013 | - | none | 0/0 | B0754 | T1655–T1656 |
| G1136 | X013 | - | none | 0/0 | B0755 | T1657 |
| G1137 | X013 | R071 | unverified | 0/0 | - | T1658 |
| G1138 | X013 | R071 | cached | 69/69 | B0756 | T1659 |
| G1139 | X013 | R073 | unverified | 0/0 | - | T1660 |
| G1140 | X013 | R071 | cached | 40/40 | B0757 | T1661 |
| G1141 | X013 | R056 | cached | 65/65 | B0758 | T1662 |
| G1142 | X013 | R056 | cached | 65/65 | B0759 | T1663 |
| G1143 | P16–P36, X013, X063 | D07 | live | 524/525 S | B0760–B1419 | T1664–T1973 |
| G1144 | X014 | R074 | cached | 2/2 | B1420 | T1974 |
| G1145 | X018 | - | none | 0/0 | - | T1975 |
| G1146 | X018 | - | none | 0/0 | - | T1976 |
| G1147 | X032 | R056 | cached | 1/1 S | B1421 | T1977 |
| G1148 | X033 | R060 | cached | 1/1 S | B1422 | T1978 |
| G1149 | X040 | R072 | cached | 1/1 S | B1423 | T1979 |
| G1150 | X043 | R059 | cached | 1/1 S | B1424 | T1980 |
| G1151 | X063 | D07 | live | 6/525 | B1425–B1427 | T1981–T1982 |
| G1152 | X063 | D07 | live | 258/525 | B1428 | T1983–T1985 |
| G1153 | P17, X063 | R082 | cached | 16/16 | B1429 | T1986–T1987 |
| G1154 | P17, X063 | R083 | cached | 82/82 | B1430 | T1988–T1989 |
| G1155 | P17, X063 | R084 | cached | 1/1 | B1431 | T1990–T1991 |
| G1156 | P17, X063 | R082 | cached | 16/16 | B1432 | T1992–T1993 |
| G1157 | P17, X063 | R085 | cached | 4/4 | B1433 | T1994–T1995 |
| G1158 | P17, X063 | R082 | cached | 16/16 | B1434 | T1996–T1997 |
| G1159 | P17, X063 | R083 | cached | 80/80 | B1435 | T1998–T1999 |
| G1160 | P17, X063 | R084 | cached | 1/1 | B1436 | T2000–T2001 |
| G1161 | P17, X063 | R082 | cached | 16/16 | B1437 | T2002–T2003 |
| G1162 | P17, X063 | R085 | cached | 4/4 | B1438 | T2004–T2005 |

### Branch and checkout ledger

Read IDs against the store index. A branch row records branch, store, local revision, peer comparison, commits outside available peer histories and PR evidence. `=` means identical tip. `+a/-b` means ahead and behind. `diff` lacks a full delta. `missing` refers to a peer name. PR codes O, M and C mean open, merged and closed. `+name` flags additional same-name evidence only. A dash means no match or not applicable. A question mark means unverified.

Checkout rows record path ID, store, location, state, branch, revision, allocated MB, tracked/staged/untracked/unmerged/ignored counts, observed use and the same comparison fields. `check` means inspected. `admin` is Git metadata. `collision` is counted only in its actual store. `unknown` was not traversed. `extra` marks an associated physical path outside the reported list. `op` marks a rebase reference. No registration authorizes removal.

<details>
<summary>Local branch rows</summary>

```text
B store tip peer outside PR
B0001 G001 A0001 = 0 -
B0002 G002 A0002 missing 0 ?
B0003 G002 A0003 = 0 ?
B0004 G003 A0004 ? ? ?
B0005 G003 A0005 ? ? ?
B0006 G003 A0005 ? ? ?
B0007 G003 A0005 ? ? ?
B0008 G003 A0005 ? ? ?
B0009 G004 A0006 = 0 ?
B0010 G005 A0007 = 0 ?
B0011 G006 A0008 = 0 ?
B0012 G007 A0009 = 0 ?
B0013 G008 A0010 = 0 ?
B0014 G009 A0011 = 0 ?
B0015 G010 A0012 = 0 ?
B0016 G011 A0013 = 0 ?
B0017 G012 A0014 = 0 ?
B0018 G013 A0015 = 0 ?
B0019 G014 A0016 = 0 ?
B0020 G015 A0017 = 0 ?
B0021 G016 A0018 = 0 ?
B0022 G017 A0019 = 0 ?
B0023 G018 A0020 = 0 ?
B0024 G019 A0021 = 0 ?
B0025 G020 A0022 = 0 ?
B0026 G021 A0023 = 0 ?
B0027 G022 A0024 = 0 ?
B0028 G023 A0025 = 0 ?
B0029 G024 A0026 = 0 ?
B0030 G025 A0027 = 0 ?
B0031 G026 A0028 = 0 ?
B0032 G027 A0029 = 0 ?
B0033 G028 A0030 = 0 ?
B0034 G029 A0031 = 0 ?
B0035 G030 A0032 = 0 ?
B0036 G031 A0033 = 0 ?
B0037 G032 A0034 = 0 ?
B0038 G033 A0035 = 0 ?
B0039 G034 A0036 = 0 ?
B0040 G035 A0037 = 0 ?
B0041 G036 A0038 = 0 ?
B0042 G037 A0039 = 0 ?
B0043 G038 A0040 = 0 ?
B0044 G039 A0041 = 0 ?
B0045 G040 A0042 = 0 ?
B0046 G041 A0043 = 0 ?
B0047 G042 A0044 = 0 ?
B0048 G043 A0045 = 0 ?
B0049 G044 A0046 = 0 ?
B0050 G045 A0047 = 0 ?
B0051 G046 A0048 = 0 ?
B0052 G047 A0049 = 0 ?
B0053 G048 A0050 = 0 ?
B0054 G049 A0051 = 0 ?
B0055 G050 A0052 = 0 ?
B0056 G051 A0001 = 0 ?
B0057 G052 A0053 = 0 ?
B0058 G053 A0054 = 0 ?
B0059 G054 A0055 = 0 ?
B0060 G055 A0056 = 0 ?
B0061 G056 A0057 = 0 ?
B0062 G057 A0058 = 0 ?
B0063 G058 A0059 = 0 ?
B0064 G059 A0001 = 0 ?
B0065 G060 A0060 = 0 ?
B0066 G061 A0061 = 0 ?
B0067 G062 A0062 = 0 ?
B0068 G063 A0063 = 0 ?
B0069 G064 A0064 = 0 ?
B0070 G065 A0065 = 0 ?
B0071 G066 A0066 = 0 ?
B0072 G067 A0067 = 0 ?
B0073 G068 A0068 = 0 ?
B0074 G069 A0069 = 0 ?
B0075 G070 A0070 = 0 ?
B0076 G071 A0071 = 0 ?
B0077 G072 A0072 = 0 ?
B0078 G073 A0073 missing 0 ?
B0079 G073 A0074 = 0 ?
B0080 G073 A0075 = 0 ?
B0081 G073 A0076 +2/-0 0 ?
B0082 G073 A0077 = 0 ?
B0083 G073 A0078 +0/-107 0 ?
B0084 G073 A0079 = 0 ?
B0085 G073 A0080 +0/-118 0 ?
B0086 G073 A0081 missing 0 ?
B0087 G073 A0082 = 0 ?
B0088 G073 A0083 = 0 ?
B0089 G073 A0084 = 0 ?
B0090 G074 A0004 ? ? ?
B0091 G074 A0005 ? ? ?
B0092 G074 A0005 ? ? ?
B0093 G074 A0005 ? ? ?
B0094 G074 A0005 ? ? ?
B0095 G075 A0006 = 0 ?
B0096 G076 A0086 missing 0 ?
B0097 G076 A0087 missing 1 ?
B0098 G076 A0088 missing 1 ?
B0099 G076 A0089 missing 0 ?
B0100 G076 A0090 missing 0 ?
B0101 G076 A0091 missing 0 ?
B0102 G076 A0092 missing 0 ?
B0103 G076 A0093 missing 0 ?
B0104 G076 A0094 missing 0 ?
B0105 G076 A0095 missing 0 ?
B0106 G076 A0096 missing 0 ?
B0107 G076 A0097 missing 0 ?
B0108 G076 A0098 missing 0 ?
B0109 G076 A0099 missing 0 ?
B0110 G076 A0100 missing 0 ?
B0111 G076 A0101 missing 0 ?
B0112 G076 A0102 missing 0 ?
B0113 G076 A0103 missing 0 ?
B0114 G076 A0104 missing 0 ?
B0115 G076 A0105 missing 0 ?
B0116 G076 A0106 missing 0 ?
B0117 G076 A0107 missing 0 ?
B0118 G076 A0108 +0/-76 0 ?
B0119 G076 A0109 missing 0 ?
B0120 G076 A0110 missing 0 ?
B0121 G076 A0111 missing 0 ?
B0122 G077 A0113 = 0 ?
B0123 G078 A0114 = 0 ?
B0124 G079 A0115 = 0 M
B0125 G079 A0116 = 0 M
B0126 G079 A0117 = 0 M
B0127 G079 A0118 = 0 M
B0128 G079 A0119 = 0 M
B0129 G079 A0120 = 0 -
B0130 G080 A0121 = 0 -
B0131 G080 A0122 = 0 M
B0132 G080 A0123 = 0 M
B0133 G080 A0124 = 0 M
B0134 G080 A0125 = 0 M
B0135 G080 A0126 = 0 M
B0136 G080 A0127 = 0 M
B0137 G080 A0128 = 0 M
B0138 G080 A0129 = 0 M
B0139 G080 A0130 = 0 M
B0140 G080 A0131 = 0 M
B0141 G080 A0132 = 0 M
B0142 G080 A0133 = 0 M
B0143 G080 A0134 = 0 M
B0144 G080 A0135 = 0 M
B0145 G080 A0136 = 0 M
B0146 G081 A0137 +98/-0 98 -
B0147 G081 A0138 = 0 -
B0148 G082 A0139 = 0 ?
B0149 G083 A0141 = 0 ?
B0150 G084 A0143 = 0 ?
B0151 G085 A0139 = 0 ?
B0152 G086 A0146 = 0 ?
B0153 G087 A0148 missing 0 -
B0154 G087 A0149 +0/-44 0 -
B0155 G087 A0150 +0/-6 0 -
B0156 G088 A0151 diff ? -
B0157 G089 A0152 = 0 ?
B0158 G090 A0153 = 0 ?
B0159 G091 A0143 = 0 ?
B0160 G092 A0154 = 0 ?
B0161 G093 A0146 = 0 ?
B0162 G094 A0155 = 0 ?
B0163 G095 A0156 = 0 ?
B0164 G096 A0143 = 0 ?
B0165 G097 A0155 = 0 ?
B0166 G098 A0146 = 0 ?
B0167 G099 A0157 = 0 ?
B0168 G100 A0156 = 0 ?
B0169 G101 A0143 = 0 ?
B0170 G102 A0157 = 0 ?
B0171 G103 A0146 = 0 ?
B0172 G104 A0158 = 0 ?
B0173 G105 A0159 = 0 ?
B0174 G106 A0143 = 0 ?
B0175 G107 A0158 = 0 ?
B0176 G108 A0146 = 0 ?
B0177 G109 A0157 = 0 ?
B0178 G110 A0160 = 0 ?
B0179 G111 A0143 = 0 ?
B0180 G112 A0157 = 0 ?
B0181 G113 A0146 = 0 ?
B0182 G114 A0157 = 0 ?
B0183 G115 A0156 = 0 ?
B0184 G116 A0143 = 0 ?
B0185 G117 A0157 = 0 ?
B0186 G118 A0146 = 0 ?
B0187 G119 A0161 = 0 ?
B0188 G120 A0162 = 0 ?
B0189 G121 A0143 = 0 ?
B0190 G122 A0161 = 0 ?
B0191 G123 A0146 = 0 ?
B0192 G124 A0163 diff 0 -
B0193 G124 A0164 missing 2 -
B0194 G124 A0165 = 0 M
B0195 G124 A0166 missing 2 -
B0196 G124 A0167 = 0 -
B0197 G124 A0168 = 0 -
B0198 G124 A0169 missing 0 -
B0199 G124 A0170 missing 0 -
B0200 G124 A0171 missing 0 -
B0201 G124 A0172 = 0 -
B0202 G124 A0173 = 0 M
B0203 G124 A0174 = 0 M
B0204 G124 A0175 diff 0 -
B0205 G124 A0176 diff 0 -
B0206 G124 A0177 = 0 O
B0207 G124 A0178 = 0 M
B0208 G124 A0179 = 0 O
B0209 G124 A0180 = 0 M
B0210 G124 A0181 = 0 M
B0211 G124 A0182 = 0 M
B0212 G124 A0183 +20/-61 2 -+name
B0213 G124 A0184 +22/-0 0 M
B0214 G124 A0185 = 0 M
B0215 G124 A0186 = 0 M
B0216 G124 A0187 = 0 M
B0217 G124 A0188 missing 1 -
B0218 G124 A0189 = 0 M
B0219 G124 A0190 = 0 M
B0220 G124 A0191 = 0 M
B0221 G124 A0179 missing 0 O
B0222 G124 A0192 = 0 O
B0223 G124 A0193 = 0 M
B0224 G124 A0194 = 0 M
B0225 G124 A0195 = 0 M
B0226 G124 A0196 = 0 M
B0227 G124 A0197 = 0 -
B0228 G124 A0197 missing 0 -
B0229 G124 A0197 missing 0 -
B0230 G124 A0198 missing 0 -
B0231 G124 A0169 missing 0 -
B0232 G124 A0199 missing 0 -
B0233 G124 A0200 missing 1 -
B0234 G124 A0201 missing 0 -
B0235 G124 A0202 = 0 -
B0236 G124 A0203 missing 0 -
B0237 G124 A0204 missing 0 -
B0238 G124 A0205 missing 0 -
B0239 G124 A0206 missing 0 -
B0240 G124 A0207 missing 0 -
B0241 G124 A0208 missing 0 -
B0242 G124 A0209 missing 0 -
B0243 G124 A0210 missing 0 -
B0244 G124 A0205 missing 0 -
B0245 G124 A0198 = 0 -
B0246 G124 A0211 = 0 -
B0247 G124 A0199 = 0 -
B0248 G124 A0212 missing 1 -
B0249 G124 A0213 missing 0 -
B0250 G124 A0201 missing 0 -
B0251 G124 A0214 missing 0 -
B0252 G124 A0215 diff 2 -
B0253 G124 A0216 = 0 M
B0254 G124 A0217 +34/-0 0 -+name
B0255 G124 A0218 = 0 -
B0256 G124 A0219 missing 0 -
B0257 G124 A0220 missing 0 -
B0258 G124 A0221 missing 1 -
B0259 G124 A0222 missing 0 -
B0260 G124 A0222 missing 0 -
B0261 G124 A0219 missing 0 -
B0262 G124 A0223 = 0 -
B0263 G124 A0224 = 0 M
B0264 G124 A0225 = 0 M
B0265 G124 A0226 missing 38 M
B0266 G124 A0227 = 0 M
B0267 G124 A0228 = 0 M
B0268 G124 A0229 = 0 M
B0269 G124 A0230 = 0 M
B0270 G124 A0231 = 0 M
B0271 G124 A0232 = 0 M
B0272 G124 A0233 = 0 M
B0273 G124 A0234 = 0 M
B0274 G124 A0235 = 0 M
B0275 G124 A0236 = 0 M
B0276 G124 A0237 = 0 M
B0277 G124 A0238 = 0 M
B0278 G124 A0239 = 0 M
B0279 G124 A0240 = 0 M
B0280 G124 A0241 = 0 M
B0281 G124 A0242 = 0 M
B0282 G124 A0243 = 0 M
B0283 G124 A0244 = 0 M
B0284 G124 A0245 diff 0 M
B0285 G124 A0246 diff 0 M
B0286 G124 A0247 = 0 M
B0287 G124 A0248 = 0 M
B0288 G124 A0249 = 0 M
B0289 G124 A0250 = 0 M
B0290 G124 A0251 = 0 M
B0291 G124 A0252 = 0 M
B0292 G124 A0253 = 0 M
B0293 G124 A0254 missing 0 -
B0294 G124 A0255 missing 0 -
B0295 G124 A0256 = 0 M
B0296 G124 A0257 = 0 M
B0297 G124 A0258 = 0 M
B0298 G124 A0259 = 0 M
B0299 G124 A0260 = 0 M
B0300 G124 A0261 = 0 M
B0301 G124 A0262 = 0 M
B0302 G124 A0263 = 0 M
B0303 G124 A0264 = 0 M
B0304 G124 A0265 = 0 M
B0305 G124 A0266 diff 0 M
B0306 G124 A0267 = 0 M
B0307 G124 A0268 = 0 M
B0308 G124 A0269 = 0 M
B0309 G124 A0270 = 0 M
B0310 G124 A0271 missing 0 -
B0311 G124 A0272 diff 0 -
B0312 G124 A0273 = 0 M
B0313 G124 A0274 = 0 M
B0314 G124 A0275 = 0 M
B0315 G124 A0276 = 0 M
B0316 G124 A0277 = 0 M
B0317 G124 A0278 = 0 M
B0318 G124 A0279 = 0 M
B0319 G124 A0280 = 0 M
B0320 G124 A0281 = 0 M
B0321 G124 A0282 diff 0 M
B0322 G124 A0283 = 0 M
B0323 G124 A0179 missing 0 O
B0324 G124 A0179 missing 0 O
B0325 G124 A0284 missing 0 -
B0326 G124 A0285 = 0 M
B0327 G124 A0286 = 0 M
B0328 G124 A0287 = 0 M
B0329 G124 A0288 diff 0 M
B0330 G124 A0289 = 0 M
B0331 G124 A0290 = 0 M
B0332 G124 A0291 = 0 M
B0333 G124 A0292 = 0 M
B0334 G124 A0293 = 0 M
B0335 G124 A0294 = 0 M
B0336 G124 A0295 = 0 M
B0337 G124 A0296 = 0 M
B0338 G124 A0297 = 0 M
B0339 G124 A0298 = 0 M
B0340 G124 A0299 = 0 M
B0341 G124 A0300 diff 0 M
B0342 G124 A0301 = 0 M
B0343 G124 A0302 = 0 M
B0344 G124 A0303 = 0 M
B0345 G124 A0179 missing 0 O
B0346 G124 A0304 = 0 M
B0347 G124 A0179 missing 0 O
B0348 G124 A0305 = 0 M
B0349 G124 A0306 = 0 M
B0350 G124 A0307 = 0 -
B0351 G124 A0308 = 0 M
B0352 G124 A0309 = 0 M
B0353 G124 A0310 = 0 M
B0354 G124 A0311 = 0 M
B0355 G124 A0312 +31/-0 0 M
B0356 G124 A0313 +0/-35 0 -+name
B0357 G124 A0314 = 0 M
B0358 G124 A0315 missing 2 M
B0359 G124 A0316 = 0 M
B0360 G124 A0317 = 0 M
B0361 G124 A0318 missing 0 -
B0362 G124 A0319 = 0 M
B0363 G124 A0320 = 0 M
B0364 G124 A0321 = 0 M
B0365 G124 A0322 = 0 M
B0366 G124 A0323 +1/-0 1 -+name
B0367 G124 A0324 = 0 M
B0368 G124 A0325 = 0 M
B0369 G124 A0326 = 0 M
B0370 G124 A0327 = 0 M
B0371 G124 A0328 = 0 M
B0372 G124 A0329 = 0 M
B0373 G124 A0330 = 0 M
B0374 G124 A0331 = 0 M
B0375 G124 A0332 = 0 M
B0376 G124 A0333 = 0 M
B0377 G124 A0334 = 0 M
B0378 G124 A0335 = 0 M
B0379 G124 A0336 = 0 M
B0380 G124 A0337 = 0 M
B0381 G124 A0338 = 0 M
B0382 G124 A0339 missing 3 -
B0383 G124 A0340 = 0 M
B0384 G124 A0341 missing 0 -
B0385 G124 A0342 = 0 M
B0386 G124 A0343 = 0 M
B0387 G124 A0344 = 0 M
B0388 G124 A0345 = 0 M
B0389 G124 A0346 = 0 M
B0390 G124 A0347 = 0 M
B0391 G124 A0348 = 0 M
B0392 G124 A0349 = 0 M
B0393 G124 A0350 = 0 M
B0394 G124 A0351 = 0 M
B0395 G124 A0352 = 0 M
B0396 G124 A0353 = 0 M
B0397 G124 A0354 = 0 M
B0398 G124 A0318 missing 0 -
B0399 G124 A0355 missing 0 -
B0400 G124 A0356 missing 0 -
B0401 G124 A0357 missing 0 -
B0402 G124 A0358 = 0 -
B0403 G124 A0359 missing 0 -
B0404 G124 A0360 missing 0 -
B0405 G124 A0357 missing 0 -
B0406 G124 A0361 missing 0 -
B0407 G124 A0362 = 0 -
B0408 G124 A0363 +1/-0 1 -
B0409 G124 A0357 missing 0 -
B0410 G124 A0364 missing 0 -
B0411 G124 A0214 missing 0 -
B0412 G124 A0360 missing 0 -
B0413 G124 A0206 missing 0 -
B0414 G124 A0169 missing 0 -
B0415 G124 A0359 missing 0 -
B0416 G124 A0318 missing 0 -
B0417 G124 A0365 missing 0 -
B0418 G124 A0366 diff 0 M
B0419 G124 A0367 diff 0 M
B0420 G124 A0368 = 0 M
B0421 G124 A0369 = 0 M
B0422 G124 A0370 = 0 M
B0423 G124 A0371 = 0 M
B0424 G124 A0372 = 0 M
B0425 G124 A0373 = 0 M
B0426 G124 A0374 diff 0 M
B0427 G124 A0375 = 0 M
B0428 G124 A0376 = 0 M
B0429 G124 A0377 missing 1 -
B0430 G124 A0378 diff 0 M
B0431 G124 A0379 = 0 M
B0432 G124 A0380 = 0 M
B0433 G124 A0381 diff 0 M
B0434 G124 A0382 missing 0 -
B0435 G124 A0383 = 0 M
B0436 G124 A0384 = 0 M
B0437 G124 A0385 diff 0 M
B0438 G124 A0386 = 0 M
B0439 G124 A0387 = 0 M
B0440 G124 A0388 = 0 M
B0441 G124 A0389 diff 0 M
B0442 G124 A0390 = 0 M
B0443 G124 A0391 = 0 M
B0444 G124 A0392 = 0 M
B0445 G124 A0393 = 0 C
B0446 G124 A0394 = 0 M
B0447 G124 A0395 = 0 M
B0448 G124 A0396 diff 0 M
B0449 G124 A0397 = 0 M
B0450 G124 A0398 = 0 M
B0451 G124 A0399 = 0 M
B0452 G124 A0400 = 0 M
B0453 G124 A0401 = 0 M
B0454 G124 A0402 = 0 M
B0455 G124 A0403 = 0 M
B0456 G124 A0404 = 0 M
B0457 G124 A0405 = 0 M
B0458 G124 A0406 = 0 M
B0459 G124 A0407 = 0 M
B0460 G124 A0408 = 0 M
B0461 G124 A0409 = 0 M
B0462 G124 A0410 diff 0 M
B0463 G124 A0411 = 0 M
B0464 G124 A0412 = 0 M
B0465 G124 A0413 = 0 M
B0466 G124 A0414 = 0 M
B0467 G124 A0415 diff 0 M
B0468 G124 A0416 = 0 M
B0469 G124 A0417 = 0 M
B0470 G124 A0418 = 0 M
B0471 G124 A0419 = 0 M
B0472 G124 A0420 = 0 M
B0473 G124 A0421 = 0 M
B0474 G124 A0422 = 0 M
B0475 G124 A0423 = 0 M
B0476 G124 A0424 = 0 M
B0477 G124 A0425 = 0 M
B0478 G124 A0426 = 0 M
B0479 G124 A0427 = 0 M
B0480 G124 A0428 = 0 M
B0481 G124 A0429 = 0 M
B0482 G124 A0430 = 0 M
B0483 G124 A0431 = 0 M
B0484 G124 A0432 = 0 M
B0485 G124 A0433 = 0 M
B0486 G124 A0434 = 0 M
B0487 G124 A0435 = 0 M
B0488 G124 A0436 = 0 M
B0489 G124 A0437 = 0 M
B0490 G124 A0438 diff 0 M
B0491 G124 A0439 = 0 M
B0492 G124 A0440 = 0 M
B0493 G124 A0441 = 0 M
B0494 G124 A0442 missing 0 -
B0495 G124 A0443 = 0 M
B0496 G124 A0444 = 0 M
B0497 G124 A0445 = 0 M
B0498 G124 A0446 = 0 M
B0499 G124 A0447 = 0 M
B0500 G124 A0448 = 0 -
B0501 G124 A0449 +1/-4 1 -+name
B0502 G124 A0450 diff 0 M
B0503 G124 A0451 = 0 -
B0504 G124 A0452 = 0 M
B0505 G124 A0382 diff 0 -
B0506 G124 A0453 = 0 M
B0507 G124 A0454 = 0 M
B0508 G124 A0455 missing 0 -
B0509 G124 A0176 diff 0 -
B0510 G124 A0456 = 0 M
B0511 G124 A0457 = 0 M
B0512 G124 A0458 = 0 M
B0513 G124 A0459 = 0 M
B0514 G124 A0460 = 0 M
B0515 G124 A0461 = 0 M
B0516 G124 A0462 = 0 M
B0517 G124 A0463 = 0 M
B0518 G124 A0464 diff 0 M
B0519 G124 A0465 = 0 M
B0520 G124 A0466 = 0 M
B0521 G124 A0467 = 0 M
B0522 G124 A0468 = 0 C+name
B0523 G124 A0469 = 0 M
B0524 G124 A0470 = 0 M
B0525 G124 A0471 = 0 M
B0526 G124 A0472 = 0 M
B0527 G124 A0473 = 0 M
B0528 G124 A0474 = 0 M
B0529 G124 A0475 = 0 M
B0530 G124 A0476 = 0 M
B0531 G124 A0477 = 0 M
B0532 G124 A0478 = 0 M
B0533 G124 A0479 = 0 M
B0534 G124 A0480 diff 0 M
B0535 G124 A0481 = 0 M
B0536 G124 A0482 missing 3 -
B0537 G124 A0483 = 0 M
B0538 G124 A0484 = 0 M
B0539 G124 A0485 = 0 M
B0540 G124 A0486 = 0 M
B0541 G124 A0487 = 0 M
B0542 G124 A0488 = 0 M
B0543 G124 A0489 = 0 M
B0544 G124 A0490 = 0 M
B0545 G124 A0491 = 0 M
B0546 G124 A0492 diff 1 -
B0547 G124 A0493 missing 1 -
B0548 G124 A0494 = 0 M
B0549 G124 A0495 = 0 M
B0550 G124 A0496 = 0 M
B0551 G124 A0497 = 0 M
B0552 G124 A0498 = 0 M
B0553 G124 A0499 = 0 M
B0554 G124 A0500 = 0 M
B0555 G124 A0501 = 0 M
B0556 G124 A0502 = 0 M
B0557 G124 A0503 = 0 M
B0558 G124 A0504 = 0 M
B0559 G124 A0505 = 0 M
B0560 G124 A0506 = 0 M
B0561 G124 A0507 = 0 M
B0562 G124 A0508 missing 0 -
B0563 G124 A0509 diff 0 -+name
B0564 G124 A0510 diff 0 -
B0565 G124 A0179 missing 0 O
B0566 G124 A0511 = 0 M
B0567 G124 A0512 diff 0 -
B0568 G124 A0513 missing 0 -
B0569 G124 A0514 diff 0 -
B0570 G124 A0515 = 0 M
B0571 G124 A0185 missing 0 M
B0572 G124 A0516 = 0 C
B0573 G124 A0517 = 0 M
B0574 G124 A0518 = 0 M
B0575 G124 A0519 = 0 O
B0576 G124 A0520 missing 0 -
B0577 G124 A0521 missing 2 -
B0578 G124 A0522 = 0 M
B0579 G124 A0523 = 0 M
B0580 G124 A0524 = 0 M
B0581 G124 A0525 = 0 M
B0582 G124 A0526 = 0 M
B0583 G124 A0527 missing 0 -
B0584 G124 A0179 missing 0 O
B0585 G124 A0179 missing 0 O
B0586 G124 A0528 = 0 M
B0587 G124 A0529 = 0 M
B0588 G124 A0214 missing 0 -
B0589 G124 A0530 = 0 -
B0590 G124 A0358 missing 0 -
B0591 G124 A0357 missing 0 -
B0592 G124 A0214 missing 0 -
B0593 G124 A0531 = 0 M
B0594 G124 A0532 = 0 -
B0595 G124 A0533 = 0 -
B0596 G124 A0534 diff 1 -
B0597 G124 A0535 = 0 M
B0598 G124 A0359 missing 0 -
B0599 G125 A0576 = 0 M
B0600 G125 A0577 = 0 M
B0601 G125 A0578 = 0 M
B0602 G125 A0579 = 0 M
B0603 G125 A0580 = 0 M
B0604 G125 A0581 = 0 M
B0605 G125 A0582 = 0 M
B0606 G125 A0583 = 0 M
B0607 G125 A0584 = 0 M
B0608 G125 A0585 = 0 M
B0609 G125 A0586 = 0 M
B0610 G125 A0587 = 0 M
B0611 G125 A0588 = 0 M
B0612 G125 A0589 = 0 M
B0613 G125 A0590 = 0 M
B0614 G125 A0591 = 0 M
B0615 G125 A0592 = 0 M
B0616 G125 A0593 = 0 M
B0617 G125 A0594 = 0 M
B0618 G125 A0595 = 0 M
B0619 G125 A0596 = 0 M
B0620 G125 A0597 = 0 M
B0621 G125 A0598 = 0 M
B0622 G125 A0599 = 0 M
B0623 G125 A0600 = 0 M
B0624 G125 A0601 = 0 M
B0625 G125 A0602 = 0 M
B0626 G125 A0603 = 0 M
B0627 G125 A0604 missing 1 -
B0628 G125 A0605 = 0 M
B0629 G125 A0606 = 0 M
B0630 G125 A0607 = 0 M
B0631 G125 A0608 = 0 M
B0632 G125 A0609 = 0 M
B0633 G125 A0610 = 0 M
B0634 G125 A0611 = 0 M
B0635 G125 A0612 = 0 M
B0636 G125 A0613 = 0 M
B0637 G125 A0614 = 0 M
B0638 G125 A0615 = 0 M
B0639 G125 A0616 = 0 O
B0640 G125 A0617 = 0 M
B0641 G125 A0618 = 0 M
B0642 G125 A0619 = 0 M
B0643 G125 A0620 = 0 M
B0644 G125 A0621 = 0 C
B0645 G125 A0622 = 0 -
B0646 G125 A0623 = 0 M
B0647 G125 A0624 = 0 M
B0648 G125 A0625 = 0 M
B0649 G125 A0626 = 0 M
B0650 G125 A0627 = 0 M
B0651 G125 A0628 = 0 M
B0652 G125 A0629 = 0 M
B0653 G125 A0630 = 0 M
B0654 G125 A0631 = 0 M
B0655 G125 A0632 = 0 M
B0656 G125 A0633 = 0 M
B0657 G125 A0634 = 0 C
B0658 G125 A0635 = 0 C
B0659 G125 A0636 = 0 M
B0660 G125 A0637 = 0 M
B0661 G125 A0638 = 0 M
B0662 G125 A0639 = 0 M
B0663 G125 A0640 = 0 M
B0664 G125 A0641 = 0 M
B0665 G125 A0642 = 0 M
B0666 G125 A0643 = 0 M
B0667 G125 A0644 +0/-1 0 -+name
B0668 G125 A0645 missing 0 C
B0669 G125 A0646 missing 1 -
B0670 G125 A0647 = 0 M
B0671 G125 A0648 = 0 M
B0672 G125 A0649 missing 0 -
B0673 G125 A0650 = 0 -
B0674 G125 A0651 = 0 M
B0675 G125 A0652 = 0 M
B0676 G125 A0653 = 0 M
B0677 G125 A0654 = 0 M
B0678 G125 A0655 = 0 M
B0679 G125 A0656 = 0 M
B0680 G125 A0657 = 0 M
B0681 G125 A0658 = 0 M
B0682 G125 A0659 = 0 M
B0683 G125 A0660 = 0 M
B0684 G126 A0661 ? ? ?
B0685 G127 A0662 = 0 ?
B0686 G128 A0663 = 0 ?
B0687 G129 A0664 = 0 ?
B0688 G130 A0665 = 0 ?
B0689 G131 A0666 = 0 ?
B0690 G132 A0667 = 0 ?
B0691 G133 A0668 = 0 ?
B0692 G134 A0669 = 0 ?
B0693 G135 A0670 = 0 ?
B0694 G136 A0671 = 0 ?
B0695 G137 A0672 = 0 ?
B0696 G138 A0673 = 0 ?
B0697 G139 A0674 = 0 ?
B0698 G140 A0675 = 0 ?
B0699 G141 A0676 = 0 ?
B0700 G142 A0677 = 0 ?
B0701 G143 A0678 = 0 ?
B0702 G144 A0679 = 0 ?
B0703 G145 A0680 = 0 ?
B0704 G146 A0681 = 0 ?
B0705 G147 A0682 = 0 ?
B0706 G148 A0683 = 0 ?
B0707 G149 A0684 = 0 ?
B0708 G150 A0685 = 0 ?
B0709 G151 A0686 = 0 ?
B0710 G152 A0687 = 0 ?
B0711 G153 A0688 = 0 ?
B0712 G154 A0689 = 0 ?
B0713 G155 A0690 = 0 ?
B0714 G156 A0691 = 0 ?
B0715 G157 A0692 = 0 ?
B0716 G158 A0693 = 0 ?
B0717 G159 A0694 = 0 ?
B0718 G160 A0695 = 0 ?
B0719 G161 A0696 = 0 ?
B0720 G162 A0697 = 0 ?
B0721 G163 A0698 = 0 ?
B0722 G164 A0699 = 0 ?
B0723 G165 A0700 = 0 ?
B0724 G166 A0701 = 0 ?
B0725 G167 A0702 ? ? ?
B0726 G170 A0703 +9/-0 9 ?
B0727 G171 A0704 = 0 ?
B0728 G172 A0705 = 0 ?
B0729 G173 A0706 = 0 ?
B0730 G174 A0707 = 0 ?
B0731 G175 A0708 +56/-0 56 ?
B0732 G176 A0709 = 0 ?
B0733 G1115 A0121 = 0 -
B0734 G1116 A0711 ? ? ?
B0735 G1117 A0712 = 0 ?
B0736 G1118 A0713 = 0 ?
B0737 G1119 A0714 = 0 ?
B0738 G1120 A0715 = 0 ?
B0739 G1121 A0712 = 0 ?
B0740 G1122 A0717 = 0 ?
B0741 G1123 A0718 = 0 ?
B0742 G1124 A0719 = 0 ?
B0743 G1125 A0714 = 0 ?
B0744 G1126 A0720 = 0 ?
B0745 G1127 A0721 = 0 -
B0746 G1127 A0722 diff 2 -
B0747 G1128 A0723 = 0 ?
B0748 G1129 A0724 = 0 ?
B0749 G1130 A0725 = 0 ?
B0750 G1131 A0726 = 0 ?
B0751 G1132 A0724 = 0 ?
B0752 G1133 A0725 = 0 ?
B0753 G1134 A0726 = 0 ?
B0754 G1135 A0728 ? ? ?
B0755 G1136 A0729 ? ? ?
B0756 G1138 A0730 = 0 ?
B0757 G1140 A0731 = 0 ?
B0758 G1141 A0717 = 0 ?
B0759 G1142 A0718 = 0 ?
B0760 G1143 A0163 diff 0 -
B0761 G1143 A0164 missing 2 -
B0762 G1143 A0732 missing 12 -
B0763 G1143 A0165 = 0 M
B0764 G1143 A0733 missing 0 -
B0765 G1143 A0167 = 0 -
B0766 G1143 A0168 = 0 -
B0767 G1143 A0734 = 0 M
B0768 G1143 A0735 = 0 M
B0769 G1143 A0736 = 0 M
B0770 G1143 A0737 = 0 M
B0771 G1143 A0738 = 0 M
B0772 G1143 A0739 = 0 M
B0773 G1143 A0740 = 0 M
B0774 G1143 A0741 = 0 M
B0775 G1143 A0742 = 0 M
B0776 G1143 A0743 = 0 M
B0777 G1143 A0744 = 0 M
B0778 G1143 A0745 = 0 M
B0779 G1143 A0746 missing 0 -
B0780 G1143 A0747 = 0 M
B0781 G1143 A0748 missing 0 -
B0782 G1143 A0749 = 0 M
B0783 G1143 A0750 = 0 M
B0784 G1143 A0751 = 0 M
B0785 G1143 A0752 missing 0 -
B0786 G1143 A0753 = 0 M
B0787 G1143 A0754 = 0 M
B0788 G1143 A0755 diff 0 -
B0789 G1143 A0756 missing 0 -
B0790 G1143 A0757 diff 0 M
B0791 G1143 A0758 = 0 M
B0792 G1143 A0759 = 0 M
B0793 G1143 A0760 = 0 M
B0794 G1143 A0761 = 0 M
B0795 G1143 A0762 = 0 M
B0796 G1143 A0763 = 0 M
B0797 G1143 A0764 = 0 M
B0798 G1143 A0765 = 0 M
B0799 G1143 A0766 = 0 M
B0800 G1143 A0767 = 0 M
B0801 G1143 A0768 = 0 M
B0802 G1143 A0769 = 0 M
B0803 G1143 A0770 = 0 M
B0804 G1143 A0771 missing 0 -
B0805 G1143 A0772 diff 0 M
B0806 G1143 A0773 = 0 M
B0807 G1143 A0774 = 0 M
B0808 G1143 A0169 missing 0 -
B0809 G1143 A0775 = 0 M
B0810 G1143 A0776 = 0 M
B0811 G1143 A0777 = 0 M
B0812 G1143 A0752 missing 0 -
B0813 G1143 A0778 = 0 M
B0814 G1143 A0779 missing 2 M
B0815 G1143 A0780 = 0 M
B0816 G1143 A0170 missing 0 -
B0817 G1143 A0171 missing 0 -
B0818 G1143 A0781 diff 0 -
B0819 G1143 A0172 = 0 -
B0820 G1143 A0782 missing 1 -
B0821 G1143 A0783 = 0 M
B0822 G1143 A0784 diff 0 M
B0823 G1143 A0785 missing 0 -
B0824 G1143 A0786 = 0 M
B0825 G1143 A0787 = 0 C
B0826 G1143 A0788 diff 0 -
B0827 G1143 A0789 = 0 M
B0828 G1143 A0173 = 0 M
B0829 G1143 A0174 = 0 M
B0830 G1143 A0790 = 0 M
B0831 G1143 A0791 = 0 C
B0832 G1143 A0175 diff 0 -
B0833 G1143 A0176 diff 0 -
B0834 G1143 A0792 diff 0 -
B0835 G1143 A0177 = 0 O
B0836 G1143 A0755 missing 0 -
B0837 G1143 A0793 = 0 M
B0838 G1143 A0794 missing 0 M
B0839 G1143 A0795 missing 0 -
B0840 G1143 A0796 = 0 M
B0841 G1143 A0797 diff 0 -
B0842 G1143 A0798 = 0 O
B0843 G1143 A0799 diff 0 -
B0844 G1143 A0799 diff 0 -
B0845 G1143 A0800 diff 0 -
B0846 G1143 A0801 = 0 M
B0847 G1143 A0802 missing 2 M
B0848 G1143 A0803 missing 2 M
B0849 G1143 A0804 missing 1 -
B0850 G1143 A0805 missing 1 M
B0851 G1143 A0806 missing 6 M
B0852 G1143 A0807 missing 1 M
B0853 G1143 A0808 missing 0 -
B0854 G1143 A0178 = 0 M
B0855 G1143 A0179 = 0 O
B0856 G1143 A0180 = 0 M
B0857 G1143 A0181 = 0 M
B0858 G1143 A0182 = 0 M
B0859 G1143 A0183 +20/-61 2 -+name
B0860 G1143 A0184 +22/-0 0 M
B0861 G1143 A0185 = 0 M
B0862 G1143 A0186 = 0 M
B0863 G1143 A0187 = 0 M
B0864 G1143 A0188 missing 1 -
B0865 G1143 A0189 = 0 M
B0866 G1143 A0190 = 0 M
B0867 G1143 A0809 +2/-1 0 -+name
B0868 G1143 A0810 = 0 M
B0869 G1143 A0811 = 0 M
B0870 G1143 A0812 = 0 M
B0871 G1143 A0813 = 0 M
B0872 G1143 A0810 missing 0 M
B0873 G1143 A0814 diff 0 -
B0874 G1143 A0815 = 0 M
B0875 G1143 A0816 = 0 M
B0876 G1143 A0817 = 0 M
B0877 G1143 A0818 missing 0 M
B0878 G1143 A0819 missing 0 -
B0879 G1143 A0748 missing 0 -
B0880 G1143 A0818 = 0 M
B0881 G1143 A0820 = 0 M
B0882 G1143 A0821 = 0 M
B0883 G1143 A0822 = 0 M
B0884 G1143 A0823 = 0 M
B0885 G1143 A0824 missing 0 -
B0886 G1143 A0825 diff 0 -
B0887 G1143 A0752 missing 0 -
B0888 G1143 A0826 = 0 M+name
B0889 G1143 A0827 = 0 M
B0890 G1143 A0828 missing 0 -
B0891 G1143 A0732 +12/-17 12 -+name
B0892 G1143 A0829 missing 0 M
B0893 G1143 A0830 = 0 M
B0894 G1143 A0191 = 0 M
B0895 G1143 A0831 = 0 M
B0896 G1143 A0832 diff 0 M
B0897 G1143 A0833 missing 1 M
B0898 G1143 A0834 missing 0 -
B0899 G1143 A0835 missing 0 -
B0900 G1143 A0836 = 0 M
B0901 G1143 A0837 = 0 M
B0902 G1143 A0838 diff 1 -
B0903 G1143 A0839 = 0 M
B0904 G1143 A0840 = 0 M
B0905 G1143 A0841 diff 0 -
B0906 G1143 A0842 diff 0 M
B0907 G1143 A0843 diff 2 M
B0908 G1143 A0844 = 0 M
B0909 G1143 A0845 diff 0 -
B0910 G1143 A0846 missing 0 -
B0911 G1143 A0847 missing 0 -
B0912 G1143 A0848 missing 6 M
B0913 G1143 A0849 = 0 C
B0914 G1143 A0850 missing 0 -
B0915 G1143 A0851 = 0 M
B0916 G1143 A0852 = 0 M
B0917 G1143 A0179 missing 0 O
B0918 G1143 A0192 = 0 O
B0919 G1143 A0193 = 0 M
B0920 G1143 A0194 = 0 M
B0921 G1143 A0195 = 0 M
B0922 G1143 A0196 = 0 M
B0923 G1143 A0853 missing 0 -
B0924 G1143 A0854 missing 0 -
B0925 G1143 A0855 = 0 M
B0926 G1143 A0856 diff 0 -
B0927 G1143 A0857 = 0 M
B0928 G1143 A0858 diff 0 M
B0929 G1143 A0859 = 0 M
B0930 G1143 A0860 diff 0 M
B0931 G1143 A0861 diff 0 M
B0932 G1143 A0862 = 0 M
B0933 G1143 A0863 missing 0 -
B0934 G1143 A0864 diff 0 M
B0935 G1143 A0865 +0/-14 0 -+name
B0936 G1143 A0866 missing 0 -
B0937 G1143 A0867 diff 0 M
B0938 G1143 A0868 = 0 M
B0939 G1143 A0869 diff 0 M
B0940 G1143 A0870 = 0 M
B0941 G1143 A0871 = 0 M
B0942 G1143 A0872 = 0 M
B0943 G1143 A0873 = 0 M
B0944 G1143 A0874 = 0 M
B0945 G1143 A0875 = 0 M
B0946 G1143 A0876 diff 0 M
B0947 G1143 A0877 = 0 M
B0948 G1143 A0878 = 0 M
B0949 G1143 A0879 missing 0 -
B0950 G1143 A0880 = 0 M
B0951 G1143 A0881 diff 0 M
B0952 G1143 A0882 = 0 M
B0953 G1143 A0883 = 0 M
B0954 G1143 A0884 = 0 M
B0955 G1143 A0885 = 0 M
B0956 G1143 A0886 = 0 O
B0957 G1143 A0887 = 0 M
B0958 G1143 A0888 missing 0 -
B0959 G1143 A0197 = 0 -
B0960 G1143 A0197 missing 0 -
B0961 G1143 A0197 missing 0 -
B0962 G1143 A0198 missing 0 -
B0963 G1143 A0169 missing 0 -
B0964 G1143 A0199 missing 0 -
B0965 G1143 A0200 missing 1 -
B0966 G1143 A0201 missing 0 -
B0967 G1143 A0202 = 0 -
B0968 G1143 A0203 missing 0 -
B0969 G1143 A0204 missing 0 -
B0970 G1143 A0205 missing 0 -
B0971 G1143 A0206 missing 0 -
B0972 G1143 A0207 missing 0 -
B0973 G1143 A0208 missing 0 -
B0974 G1143 A0209 missing 0 -
B0975 G1143 A0210 missing 0 -
B0976 G1143 A0205 missing 0 -
B0977 G1143 A0198 = 0 -
B0978 G1143 A0211 = 0 -
B0979 G1143 A0199 = 0 -
B0980 G1143 A0212 missing 1 -
B0981 G1143 A0213 missing 0 -
B0982 G1143 A0201 missing 0 -
B0983 G1143 A0214 missing 0 -
B0984 G1143 A0889 +15/-0 0 -
B0985 G1143 A0890 diff 0 M
B0986 G1143 A0891 diff 0 -
B0987 G1143 A0889 missing 0 -
B0988 G1143 A0892 = 0 M
B0989 G1143 A0893 missing 4 -
B0990 G1143 A0894 = 0 M
B0991 G1143 A0895 = 0 M
B0992 G1143 A0896 = 0 M
B0993 G1143 A0216 = 0 M
B0994 G1143 A0897 missing 9 -
B0995 G1143 A0898 = 0 M
B0996 G1143 A0899 missing 2 M
B0997 G1143 A0900 missing 3 -
B0998 G1143 A0901 diff 0 -
B0999 G1143 A0902 = 0 M
B1000 G1143 A0903 = 0 M
B1001 G1143 A0217 +34/-0 0 -+name
B1002 G1143 A0218 = 0 -
B1003 G1143 A0219 missing 0 -
B1004 G1143 A0220 missing 0 -
B1005 G1143 A0221 missing 1 -
B1006 G1143 A0222 missing 0 -
B1007 G1143 A0222 missing 0 -
B1008 G1143 A0219 missing 0 -
B1009 G1143 A0904 = 0 M
B1010 G1143 A0905 = 0 M
B1011 G1143 A0906 = 0 M
B1012 G1143 A0907 diff 0 M
B1013 G1143 A0908 = 0 M
B1014 G1143 A0909 = 0 M
B1015 G1143 A0223 = 0 -
B1016 G1143 A0910 = 0 M
B1017 G1143 A0911 = 0 M
B1018 G1143 A0834 diff 0 -
B1019 G1143 A0834 diff 0 -
B1020 G1143 A0912 missing 0 -
B1021 G1143 A0913 missing 6 M
B1022 G1143 A0808 missing 0 -
B1023 G1143 A0914 missing 4 M
B1024 G1143 A0915 missing 0 -
B1025 G1143 A0916 = 0 M
B1026 G1143 A0917 = 0 M
B1027 G1143 A0224 = 0 M
B1028 G1143 A0918 missing 0 -
B1029 G1143 A0919 = 0 M
B1030 G1143 A0225 = 0 M
B1031 G1143 A0920 diff 0 M
B1032 G1143 A0921 diff 0 M
B1033 G1143 A0226 missing 38 M
B1034 G1143 A0227 = 0 M
B1035 G1143 A0228 = 0 M
B1036 G1143 A0922 = 0 M
B1037 G1143 A0923 diff 0 M
B1038 G1143 A0229 = 0 M
B1039 G1143 A0924 missing 0 -
B1040 G1143 A0925 = 0 M
B1041 G1143 A0230 = 0 M
B1042 G1143 A0926 = 0 M
B1043 G1143 A0231 = 0 M
B1044 G1143 A0232 = 0 M
B1045 G1143 A0233 = 0 M
B1046 G1143 A0234 = 0 M
B1047 G1143 A0235 = 0 M
B1048 G1143 A0236 = 0 M
B1049 G1143 A0237 = 0 M
B1050 G1143 A0238 = 0 M
B1051 G1143 A0239 = 0 M
B1052 G1143 A0240 = 0 M
B1053 G1143 A0241 = 0 M
B1054 G1143 A0242 = 0 M
B1055 G1143 A0243 = 0 M
B1056 G1143 A0244 = 0 M
B1057 G1143 A0245 diff 0 M
B1058 G1143 A0246 diff 0 M
B1059 G1143 A0927 missing 0 -
B1060 G1143 A0247 = 0 M
B1061 G1143 A0248 = 0 M
B1062 G1143 A0249 = 0 M
B1063 G1143 A0250 = 0 M
B1064 G1143 A0251 = 0 M
B1065 G1143 A0252 = 0 M
B1066 G1143 A0253 = 0 M
B1067 G1143 A0254 missing 0 -
B1068 G1143 A0255 missing 0 -
B1069 G1143 A0256 = 0 M
B1070 G1143 A0257 = 0 M
B1071 G1143 A0258 = 0 M
B1072 G1143 A0259 = 0 M
B1073 G1143 A0260 = 0 M
B1074 G1143 A0261 = 0 M
B1075 G1143 A0928 = 0 M
B1076 G1143 A0756 diff 0 -
B1077 G1143 A0928 missing 0 M
B1078 G1143 A0929 = 0 M
B1079 G1143 A0930 missing 0 -
B1080 G1143 A0931 missing 0 -
B1081 G1143 A0932 = 0 M
B1082 G1143 A0933 missing 0 -
B1083 G1143 A0934 = 0 M
B1084 G1143 A0935 = 0 M
B1085 G1143 A0936 = 0 M
B1086 G1143 A0262 = 0 M
B1087 G1143 A0263 = 0 M
B1088 G1143 A0264 = 0 M
B1089 G1143 A0265 = 0 M
B1090 G1143 A0266 diff 0 M
B1091 G1143 A0267 = 0 M
B1092 G1143 A0268 = 0 M
B1093 G1143 A0269 = 0 M
B1094 G1143 A0270 = 0 M
B1095 G1143 A0937 = 0 M
B1096 G1143 A0792 diff 0 -
B1097 G1143 A0938 = 0 M
B1098 G1143 A0939 = 0 M
B1099 G1143 A0940 = 0 M
B1100 G1143 A0941 = 0 M
B1101 G1143 A0942 diff 0 -
B1102 G1143 A0271 missing 0 -
B1103 G1143 A0943 = 0 M
B1104 G1143 A0272 diff 0 -
B1105 G1143 A0944 missing 0 -
B1106 G1143 A0945 = 0 M
B1107 G1143 A0273 = 0 M
B1108 G1143 A0274 = 0 M
B1109 G1143 A0275 = 0 M
B1110 G1143 A0276 = 0 M
B1111 G1143 A0277 = 0 M
B1112 G1143 A0278 = 0 M
B1113 G1143 A0279 = 0 M
B1114 G1143 A0280 = 0 M
B1115 G1143 A0281 = 0 M
B1116 G1143 A0282 diff 0 M
B1117 G1143 A0283 = 0 M
B1118 G1143 A0179 missing 0 O
B1119 G1143 A0946 missing 0 -
B1120 G1143 A0947 = 0 M
B1121 G1143 A0179 missing 0 O
B1122 G1143 A0284 missing 0 -
B1123 G1143 A0285 = 0 M
B1124 G1143 A0286 = 0 M
B1125 G1143 A0287 = 0 M
B1126 G1143 A0948 = 0 M
B1127 G1143 A0949 = 0 M
B1128 G1143 A0950 = 0 M
B1129 G1143 A0951 missing 1 -
B1130 G1143 A0288 diff 0 M
B1131 G1143 A0289 = 0 M
B1132 G1143 A0290 = 0 M
B1133 G1143 A0291 = 0 M
B1134 G1143 A0292 = 0 M
B1135 G1143 A0293 = 0 M
B1136 G1143 A0294 = 0 M
B1137 G1143 A0295 = 0 M
B1138 G1143 A0296 = 0 M
B1139 G1143 A0297 = 0 M
B1140 G1143 A0298 = 0 M
B1141 G1143 A0299 = 0 M
B1142 G1143 A0300 diff 0 M
B1143 G1143 A0301 = 0 M
B1144 G1143 A0302 = 0 M
B1145 G1143 A0303 = 0 M
B1146 G1143 A0179 missing 0 O
B1147 G1143 A0304 = 0 M
B1148 G1143 A0179 missing 0 O
B1149 G1143 A0305 = 0 M
B1150 G1143 A0306 = 0 M
B1151 G1143 A0307 = 0 -
B1152 G1143 A0308 = 0 M
B1153 G1143 A0309 = 0 M
B1154 G1143 A0310 = 0 M
B1155 G1143 A0311 = 0 M
B1156 G1143 A0312 +31/-0 0 M
B1157 G1143 A0313 +0/-35 0 -+name
B1158 G1143 A0314 = 0 M
B1159 G1143 A0315 missing 2 M
B1160 G1143 A0316 = 0 M
B1161 G1143 A0317 = 0 M
B1162 G1143 A0318 missing 0 -
B1163 G1143 A0319 = 0 M
B1164 G1143 A0320 = 0 M
B1165 G1143 A0321 = 0 M
B1166 G1143 A0322 = 0 M
B1167 G1143 A0323 +1/-0 1 -+name
B1168 G1143 A0324 = 0 M
B1169 G1143 A0325 = 0 M
B1170 G1143 A0326 = 0 M
B1171 G1143 A0327 = 0 M
B1172 G1143 A0328 = 0 M
B1173 G1143 A0329 = 0 M
B1174 G1143 A0330 = 0 M
B1175 G1143 A0331 = 0 M
B1176 G1143 A0332 = 0 M
B1177 G1143 A0333 = 0 M
B1178 G1143 A0334 = 0 M
B1179 G1143 A0335 = 0 M
B1180 G1143 A0336 = 0 M
B1181 G1143 A0337 = 0 M
B1182 G1143 A0338 = 0 M
B1183 G1143 A0339 missing 3 -
B1184 G1143 A0340 = 0 M
B1185 G1143 A0341 missing 0 -
B1186 G1143 A0342 = 0 M
B1187 G1143 A0343 = 0 M
B1188 G1143 A0344 = 0 M
B1189 G1143 A0345 = 0 M
B1190 G1143 A0346 = 0 M
B1191 G1143 A0347 = 0 M
B1192 G1143 A0348 = 0 M
B1193 G1143 A0349 = 0 M
B1194 G1143 A0350 = 0 M
B1195 G1143 A0351 = 0 M
B1196 G1143 A0352 = 0 M
B1197 G1143 A0353 = 0 M
B1198 G1143 A0952 missing 1 -
B1199 G1143 A0354 = 0 M
B1200 G1143 A0953 = 0 M
B1201 G1143 A0318 missing 0 -
B1202 G1143 A0355 missing 0 -
B1203 G1143 A0356 missing 0 -
B1204 G1143 A0954 missing 0 -
B1205 G1143 A0357 missing 0 -
B1206 G1143 A0358 = 0 -
B1207 G1143 A0359 missing 0 -
B1208 G1143 A0360 missing 0 -
B1209 G1143 A0357 missing 0 -
B1210 G1143 A0361 missing 0 -
B1211 G1143 A0362 = 0 -
B1212 G1143 A0363 +1/-0 0 -
B1213 G1143 A0357 missing 0 -
B1214 G1143 A0364 missing 0 -
B1215 G1143 A0214 missing 0 -
B1216 G1143 A0360 missing 0 -
B1217 G1143 A0206 missing 0 -
B1218 G1143 A0169 missing 0 -
B1219 G1143 A0359 missing 0 -
B1220 G1143 A0318 missing 0 -
B1221 G1143 A0365 missing 0 -
B1222 G1143 A0366 diff 0 M
B1223 G1143 A0367 diff 0 M
B1224 G1143 A0368 = 0 M
B1225 G1143 A0369 = 0 M
B1226 G1143 A0370 = 0 M
B1227 G1143 A0371 = 0 M
B1228 G1143 A0372 = 0 M
B1229 G1143 A0373 = 0 M
B1230 G1143 A0374 diff 0 M
B1231 G1143 A0375 = 0 M
B1232 G1143 A0955 = 0 M
B1233 G1143 A0942 diff 0 -
B1234 G1143 A0956 missing 4 M
B1235 G1143 A0957 = 0 M
B1236 G1143 A0376 = 0 M
B1237 G1143 A0377 missing 1 -
B1238 G1143 A0378 diff 0 M
B1239 G1143 A0379 = 0 M
B1240 G1143 A0380 = 0 M
B1241 G1143 A0381 diff 0 M
B1242 G1143 A0382 missing 0 -
B1243 G1143 A0383 = 0 M
B1244 G1143 A0384 = 0 M
B1245 G1143 A0385 diff 0 M
B1246 G1143 A0386 = 0 M
B1247 G1143 A0387 = 0 M
B1248 G1143 A0388 = 0 M
B1249 G1143 A0389 diff 0 M
B1250 G1143 A0390 = 0 M
B1251 G1143 A0391 = 0 M
B1252 G1143 A0392 = 0 M
B1253 G1143 A0393 = 0 C
B1254 G1143 A0394 = 0 M
B1255 G1143 A0395 = 0 M
B1256 G1143 A0396 diff 0 M
B1257 G1143 A0397 = 0 M
B1258 G1143 A0398 = 0 M
B1259 G1143 A0399 = 0 M
B1260 G1143 A0400 = 0 M
B1261 G1143 A0401 = 0 M
B1262 G1143 A0402 = 0 M
B1263 G1143 A0403 = 0 M
B1264 G1143 A0404 = 0 M
B1265 G1143 A0405 = 0 M
B1266 G1143 A0406 = 0 M
B1267 G1143 A0407 = 0 M
B1268 G1143 A0408 = 0 M
B1269 G1143 A0409 = 0 M
B1270 G1143 A0410 diff 0 M
B1271 G1143 A0411 = 0 M
B1272 G1143 A0412 = 0 M
B1273 G1143 A0413 = 0 M
B1274 G1143 A0414 = 0 M
B1275 G1143 A0415 diff 0 M
B1276 G1143 A0416 = 0 M
B1277 G1143 A0417 = 0 M
B1278 G1143 A0418 = 0 M
B1279 G1143 A0419 = 0 M
B1280 G1143 A0420 = 0 M
B1281 G1143 A0421 = 0 M
B1282 G1143 A0422 = 0 M
B1283 G1143 A0423 = 0 M
B1284 G1143 A0424 = 0 M
B1285 G1143 A0425 = 0 M
B1286 G1143 A0958 = 0 M
B1287 G1143 A0426 = 0 M
B1288 G1143 A0427 = 0 M
B1289 G1143 A0428 = 0 M
B1290 G1143 A0429 = 0 M
B1291 G1143 A0430 = 0 M
B1292 G1143 A0431 = 0 M
B1293 G1143 A0432 = 0 M
B1294 G1143 A0433 = 0 M
B1295 G1143 A0434 = 0 M
B1296 G1143 A0435 = 0 M
B1297 G1143 A0436 = 0 M
B1298 G1143 A0437 = 0 M
B1299 G1143 A0959 = 0 M
B1300 G1143 A0438 diff 0 M
B1301 G1143 A0439 = 0 M
B1302 G1143 A0440 = 0 M
B1303 G1143 A0441 = 0 M
B1304 G1143 A0442 missing 0 -
B1305 G1143 A0443 = 0 M
B1306 G1143 A0444 = 0 M
B1307 G1143 A0445 = 0 M
B1308 G1143 A0446 = 0 M
B1309 G1143 A0447 = 0 M
B1310 G1143 A0960 = 0 M
B1311 G1143 A0448 = 0 -
B1312 G1143 A0449 +1/-4 1 -+name
B1313 G1143 A0450 diff 0 M
B1314 G1143 A0961 missing 0 M
B1315 G1143 A0962 = 0 M
B1316 G1143 A0451 = 0 -
B1317 G1143 A0452 = 0 M
B1318 G1143 A0382 diff 0 -
B1319 G1143 A0453 = 0 M
B1320 G1143 A0454 = 0 M
B1321 G1143 A0455 missing 0 -
B1322 G1143 A0176 diff 0 -
B1323 G1143 A0456 = 0 M
B1324 G1143 A0457 = 0 M
B1325 G1143 A0458 = 0 M
B1326 G1143 A0459 = 0 M
B1327 G1143 A0460 = 0 M
B1328 G1143 A0461 = 0 M
B1329 G1143 A0462 = 0 M
B1330 G1143 A0463 = 0 M
B1331 G1143 A0464 diff 0 M
B1332 G1143 A0465 = 0 M
B1333 G1143 A0466 = 0 M
B1334 G1143 A0467 = 0 M
B1335 G1143 A0468 = 0 C+name
B1336 G1143 A0469 = 0 M
B1337 G1143 A0470 = 0 M
B1338 G1143 A0471 = 0 M
B1339 G1143 A0472 = 0 M
B1340 G1143 A0473 = 0 M
B1341 G1143 A0474 = 0 M
B1342 G1143 A0475 = 0 M
B1343 G1143 A0476 = 0 M
B1344 G1143 A0477 = 0 M
B1345 G1143 A0478 = 0 M
B1346 G1143 A0479 = 0 M
B1347 G1143 A0480 diff 0 M
B1348 G1143 A0481 = 0 M
B1349 G1143 A0482 missing 3 -
B1350 G1143 A0483 = 0 M
B1351 G1143 A0484 = 0 M
B1352 G1143 A0485 = 0 M
B1353 G1143 A0486 = 0 M
B1354 G1143 A0487 = 0 M
B1355 G1143 A0488 = 0 M
B1356 G1143 A0489 = 0 M
B1357 G1143 A0490 = 0 M
B1358 G1143 A0491 = 0 M
B1359 G1143 A0492 diff 1 -
B1360 G1143 A0493 missing 1 -
B1361 G1143 A0494 = 0 M
B1362 G1143 A0495 = 0 M
B1363 G1143 A0496 = 0 M
B1364 G1143 A0497 = 0 M
B1365 G1143 A0498 = 0 M
B1366 G1143 A0499 = 0 M
B1367 G1143 A0500 = 0 M
B1368 G1143 A0501 = 0 M
B1369 G1143 A0963 diff 0 -
B1370 G1143 A0502 = 0 M
B1371 G1143 A0503 = 0 M
B1372 G1143 A0504 = 0 M
B1373 G1143 A0505 = 0 M
B1374 G1143 A0506 = 0 M
B1375 G1143 A0507 = 0 M
B1376 G1143 A0794 = 0 M
B1377 G1143 A0835 missing 0 -
B1378 G1143 A0508 missing 0 -
B1379 G1143 A0509 +0/-23 0 -+name
B1380 G1143 A0954 diff 0 -
B1381 G1143 A0179 missing 0 O
B1382 G1143 A0511 = 0 M
B1383 G1143 A0512 diff 0 -
B1384 G1143 A0513 missing 0 -
B1385 G1143 A0514 diff 0 -
B1386 G1143 A0515 = 0 M
B1387 G1143 A0964 missing 0 -
B1388 G1143 A0510 missing 0 -
B1389 G1143 A0853 missing 0 -
B1390 G1143 A0185 missing 0 M
B1391 G1143 A0516 = 0 C
B1392 G1143 A0517 = 0 M
B1393 G1143 A0518 = 0 M
B1394 G1143 A0519 = 0 O
B1395 G1143 A0965 missing 1 M
B1396 G1143 A0520 missing 0 -
B1397 G1143 A0521 missing 2 -
B1398 G1143 A0522 = 0 M
B1399 G1143 A0523 = 0 M
B1400 G1143 A0524 = 0 M
B1401 G1143 A0525 = 0 M
B1402 G1143 A0526 = 0 M
B1403 G1143 A0527 missing 0 -
B1404 G1143 A0179 missing 0 O
B1405 G1143 A0179 missing 0 O
B1406 G1143 A0966 = 0 M
B1407 G1143 A0528 = 0 M
B1408 G1143 A0529 = 0 M
B1409 G1143 A0214 missing 0 -
B1410 G1143 A0530 = 0 -
B1411 G1143 A0358 missing 0 -
B1412 G1143 A0357 missing 0 -
B1413 G1143 A0214 missing 0 -
B1414 G1143 A0531 = 0 M
B1415 G1143 A0532 = 0 -
B1416 G1143 A0533 = 0 -
B1417 G1143 A0534 diff 1 -
B1418 G1143 A0535 = 0 M
B1419 G1143 A0359 missing 0 -
B1420 G1144 A0978 = 0 ?
B1421 G1147 A0979 = 0 ?
B1422 G1148 A0980 = 0 ?
B1423 G1149 A0981 = 0 ?
B1424 G1150 A0982 = 0 ?
B1425 G1151 A0983 = 0 M
B1426 G1151 A0984 = 0 M
B1427 G1151 A0985 diff 0 -
B1428 G1152 A0985 diff 0 -
B1429 G1153 A0988 = 0 ?
B1430 G1154 A0989 = 0 ?
B1431 G1155 A0143 = 0 ?
B1432 G1156 A0988 = 0 ?
B1433 G1157 A0146 = 0 ?
B1434 G1158 A0988 = 0 ?
B1435 G1159 A0990 = 0 ?
B1436 G1160 A0143 = 0 ?
B1437 G1161 A0988 = 0 ?
B1438 G1162 A0146 = 0 ?
```

</details>

<details>
<summary>Checkout and registration rows, excluding the compact bare range</summary>

```text
T store location state branch tip MB changes use peer outside PR
T0001 G001 P03 check B0001 A0001 2.13 14/0/46/0/1 0/0/0 = 0 -
T0002 G002 P04 check B0003 A0003 614.20 0/0/0/0/4 0/0/0 = 0 ?
T0003 G002 P04 check B0002 A0002 589.42 15/0/0/0/22 0/0/0 missing 0 ?
T0004 G003 P04 check B0007 A0005 80.31 3/1/7/0/10 0/0/0 ? ? ?
T0005 G003 outside missing B0005 A0005 - - - ? ? ?
T0006 G003 outside missing B0008 A0005 - - - ? ? ?
T0007 G003 outside missing B0006 A0005 - - - ? ? ?
T0008 G003 outside missing B0004 A0004 - - - ? ? ?
T0009 G004 P04 check B0009 A0006 12.17 0/0/0/0/4 0/0/0 = 0 ?
T0010 G005 P04 check B0010 A0007 92.66 0/0/0/0/3 0/0/0 = 0 ?
T0011 G006 P04 check B0011 A0008 592.62 0/0/0/0/1 0/0/0 = 0 ?
T0012 G007 P04 check B0012 A0009 71.73 0/0/0/0/0 0/0/0 = 0 ?
T0013 G008 P04 check B0013 A0010 58.48 0/0/0/0/0 0/0/0 = 0 ?
T0014 G009 P04 check B0014 A0011 89.61 0/0/0/0/3 0/0/0 = 0 ?
T0015 G010 P04 check B0015 A0012 28.00 0/0/0/0/0 0/0/0 = 0 ?
T0016 G011 P04 check B0016 A0013 664.46 0/0/0/0/4 0/0/0 = 0 ?
T0017 G012 P04 check B0017 A0014 22.08 0/0/0/0/0 0/0/0 = 0 ?
T0018 G013 P04 check B0018 A0015 111.32 0/0/0/0/1 0/0/0 = 0 ?
T0019 G014 P04 check B0019 A0016 299.06 0/0/0/0/0 0/0/0 = 0 ?
T0020 G015 P04 check B0020 A0017 362.77 0/0/0/0/2 0/0/0 = 0 ?
T0021 G016 P04 check B0021 A0018 639.58 0/0/0/0/0 0/0/0 = 0 ?
T0022 G017 P04 check B0022 A0019 51.93 0/0/0/0/0 0/0/0 = 0 ?
T0023 G018 P04 check B0023 A0020 320.55 0/0/0/0/2 0/0/0 = 0 ?
T0024 G019 P04 check B0024 A0021 164.36 0/0/0/0/0 0/0/0 = 0 ?
T0025 G020 P04 check B0025 A0022 41.07 0/0/0/0/0 0/0/0 = 0 ?
T0026 G021 P04 check B0026 A0023 32.73 0/0/0/0/0 0/0/0 = 0 ?
T0027 G022 P04 check B0027 A0024 68.30 0/0/0/0/0 0/0/0 = 0 ?
T0028 G023 P04 check B0028 A0025 94.13 0/0/0/0/0 0/0/0 = 0 ?
T0029 G024 P04 check B0029 A0026 219.26 0/0/0/0/1 0/0/0 = 0 ?
T0030 G025 P04 check B0030 A0027 37.95 0/0/0/0/0 0/0/0 = 0 ?
T0031 G026 P04 check B0031 A0028 134.84 0/0/0/0/1 0/0/0 = 0 ?
T0032 G027 P04 check B0032 A0029 216.35 0/0/0/0/2 0/0/0 = 0 ?
T0033 G028 P04 check B0033 A0030 480.28 0/0/0/0/0 0/0/0 = 0 ?
T0034 G029 P04 check B0034 A0031 92.00 0/0/0/0/0 0/0/0 = 0 ?
T0035 G030 P04 check B0035 A0032 444.22 0/0/0/0/1 0/0/0 = 0 ?
T0036 G031 P04 check B0036 A0033 119.75 0/0/0/0/1 0/0/0 = 0 ?
T0037 G032 P04 check B0037 A0034 83.12 1/0/0/0/2 0/0/0 = 0 ?
T0038 G033 P04 check B0038 A0035 60.89 0/0/0/0/1 0/0/0 = 0 ?
T0039 G034 P04 check B0039 A0036 199.53 0/0/0/0/3 0/0/0 = 0 ?
T0040 G035 P04 check B0040 A0037 71.00 0/0/0/0/0 0/0/0 = 0 ?
T0041 G036 P04 check B0041 A0038 245.47 0/0/0/0/0 0/0/0 = 0 ?
T0042 G037 P04 check B0042 A0039 107.04 0/0/0/0/0 0/0/0 = 0 ?
T0043 G038 P04 check B0043 A0040 405.69 0/0/0/0/2 0/0/0 = 0 ?
T0044 G039 P04 check B0044 A0041 26.30 0/0/0/0/0 0/0/0 = 0 ?
T0045 G040 P04 check B0045 A0042 46.63 0/0/1/0/0 0/0/0 = 0 ?
T0046 G041 P04 check B0046 A0043 2.56 0/0/0/0/0 0/0/0 = 0 ?
T0047 G042 P04 check B0047 A0044 60.67 0/0/0/0/0 0/0/0 = 0 ?
T0048 G043 P04 check B0048 A0045 83.71 0/0/0/0/0 0/0/0 = 0 ?
T0049 G044 P04 check B0049 A0046 30.86 0/0/0/0/0 0/0/0 = 0 ?
T0050 G045 P04 check B0050 A0047 32.20 0/0/0/0/0 0/0/0 = 0 ?
T0051 G046 P04 check B0051 A0048 86.88 0/0/0/0/0 0/0/0 = 0 ?
T0052 G047 P04 check B0052 A0049 88.13 0/0/0/0/1 0/0/0 = 0 ?
T0053 G048 P04 check B0053 A0050 36.97 0/0/0/0/0 0/0/0 = 0 ?
T0054 G049 P04 check B0054 A0051 82.13 0/0/0/0/1 0/0/0 = 0 ?
T0055 G050 P04 check B0055 A0052 100.90 0/0/0/0/0 0/0/0 = 0 ?
T0056 G051 P04 check B0056 A0001 0.61 0/0/0/0/0 0/0/0 = 0 ?
T0057 G052 P04 check B0057 A0053 924.00 0/0/0/0/3 0/0/0 = 0 ?
T0058 G053 P04 check B0058 A0054 30.04 0/0/0/0/0 0/0/0 = 0 ?
T0059 G054 P04 check B0059 A0055 310.60 0/0/0/0/0 0/0/0 = 0 ?
T0060 G055 P04 check B0060 A0056 23.20 0/0/0/0/0 0/0/0 = 0 ?
T0061 G056 P04 check B0061 A0057 35.56 0/0/0/0/0 0/0/0 = 0 ?
T0062 G057 P04 check B0062 A0058 9.88 0/0/0/0/0 0/0/0 = 0 ?
T0063 G058 P04 check B0063 A0059 0.40 0/0/0/0/0 0/0/0 = 0 ?
T0064 G059 P04 check B0064 A0001 0.61 0/0/0/0/0 0/0/0 = 0 ?
T0065 G060 P04 check B0065 A0060 1.66 0/0/0/0/0 0/0/0 = 0 ?
T0066 G061 P04 check B0066 A0061 7.84 0/0/0/0/0 0/0/0 = 0 ?
T0067 G062 P04 check B0067 A0062 0.23 0/0/0/0/0 0/0/0 = 0 ?
T0068 G063 P04 check B0068 A0063 162.64 0/0/0/0/2 0/0/0 = 0 ?
T0069 G064 P04 check B0069 A0064 129.97 0/0/0/0/2 0/0/0 = 0 ?
T0070 G065 P04 check B0070 A0065 0.50 0/0/0/0/0 0/0/0 = 0 ?
T0071 G066 P04 check B0071 A0066 3.36 0/0/0/0/0 0/0/0 = 0 ?
T0072 G067 P04 check B0072 A0067 13.99 0/0/0/0/0 0/0/0 = 0 ?
T0073 G068 P04 check B0073 A0068 3.42 0/0/0/0/0 0/0/0 = 0 ?
T0074 G069 P04 check B0074 A0069 9.61 0/0/0/0/0 0/0/0 = 0 ?
T0075 G070 P04 check B0075 A0070 30.47 0/0/0/0/0 0/0/0 = 0 ?
T0076 G071 P04 check B0076 A0071 1.56 0/0/0/0/0 0/0/0 = 0 ?
T0077 G072 P04 check B0077 A0072 60.53 0/0/0/0/1 0/0/0 = 0 ?
T0078 G073 P05 check B0089 A0084 383.68 1/0/17/0/14 0/0/0 = 0 ?
T0079 G073 outside unknown B0080 A0075 - - - = 0 ?
T0080 G073 outside unknown B0082 A0077 - - - = 0 ?
T0081 G073 outside missing B0088 A0083 - - - = 0 ?
T0082 G073 outside missing B0086 A0081 - - - missing 0 ?
T0083 G073 outside missing B0083 A0078 - - - +0/-107 0 ?
T0084 G073 outside unknown B0081 A0076 - - - +2/-0 0 ?
T0085 G073 outside missing B0087 A0082 - - - = 0 ?
T0086 G073 outside unknown B0084 A0079 - - - = 0 ?
T0087 G073 outside unknown - A0085 - - - detached 0 ?
T0088 G073 outside missing B0078 A0073 - - - missing 0 ?
T0089 G074 P05 check B0093 A0005 80.33 3/1/7/0/12 0/0/0 ? ? ?
T0090 G074 outside missing B0091 A0005 - - - ? ? ?
T0091 G074 outside missing B0094 A0005 - - - ? ? ?
T0092 G074 outside missing B0092 A0005 - - - ? ? ?
T0093 G074 outside missing B0090 A0004 - - - ? ? ?
T0094 G075 P05 check B0095 A0006 12.17 0/0/0/0/4 0/0/0 = 0 ?
T0095 G076 P05 check B0100 A0090 7.25 0/0/0/0/0 0/0/0 missing 0 ?
T0096 G076 outside unknown B0098 A0088 - - - missing 1 ?
T0097 G076 outside unknown - A0112 - - - detached 2 ?
T0098 G076 P05 check B0104 A0094 379.99 0/0/0/0/14 0/0/0 missing 0 ?
T0099 G076 P05 check B0096 A0086 3.08 1/0/0/0/0 0/0/0 missing 0 ?
T0100 G076 P05 check B0106 A0096 43.51 0/0/0/0/13 0/0/0 missing 0 ?
T0101 G076 P05 check B0105 A0095 86.88 0/0/0/0/10 0/0/0 missing 0 ?
T0102 G076 P05 check B0119 A0109 41.21 0/0/0/0/10 0/0/0 missing 0 ?
T0103 G076 P05 check B0121 A0111 4.34 0/0/0/0/5 0/0/0 missing 0 ?
T0104 G076 P05 check B0120 A0110 4.36 0/0/0/0/5 0/0/0 missing 0 ?
T0105 G076 P05 check B0116 A0106 6.57 0/0/0/0/4 0/0/0 missing 0 ?
T0106 G076 P05 check B0097 A0087 3.49 0/0/0/0/0 0/0/0 missing 1 ?
T0107 G076 P05 check B0107 A0097 42.64 0/0/0/0/12 0/0/0 missing 0 ?
T0108 G076 P05 check B0099 A0089 3.44 0/0/0/0/3 0/0/0 missing 0 ?
T0109 G076 P05 check B0108 A0098 36.52 0/0/0/0/12 0/0/0 missing 0 ?
T0110 G076 P05 check B0113 A0103 342.47 0/0/0/0/12 0/0/0 missing 0 ?
T0111 G076 P05 check B0117 A0107 41.07 0/0/0/0/10 0/0/0 missing 0 ?
T0112 G076 P05 check B0103 A0093 2.97 0/0/0/0/0 0/0/0 missing 0 ?
T0113 G076 P05 check B0114 A0104 376.94 0/0/0/0/12 0/0/0 missing 0 ?
T0114 G076 P05 check B0101 A0091 3.32 0/0/0/0/0 0/0/0 missing 0 ?
T0115 G076 P05 check B0102 A0092 3.22 0/0/0/0/2 0/0/0 missing 0 ?
T0116 G076 P05 check B0115 A0105 339.60 0/0/0/0/2 0/0/0 missing 0 ?
T0117 G076 P05 check B0110 A0100 40.63 0/0/0/0/12 0/0/0 missing 0 ?
T0118 G076 P05 check B0109 A0099 39.77 0/0/0/0/12 0/0/0 missing 0 ?
T0119 G076 P05 check B0111 A0101 66.92 0/0/0/0/12 0/0/0 missing 0 ?
T0120 G076 P05 check B0112 A0102 41.35 0/0/0/0/11 0/0/0 missing 0 ?
T0121 G077 P05 check B0122 A0113 0.87 0/0/0/0/0 0/0/0 = 0 ?
T0122 G078 P05 check B0123 A0114 1.41 0/0/0/0/0 0/0/0 = 0 ?
T0123 G079 P06 check B0129 A0120 498.84 0/0/3/0/22 0/0/0 = 0 -
T0124 G080 P07 check B0130 A0121 2.09 0/0/0/0/0 0/0/0 = 0 -
T0125 G081 P10 check B0146 A0137 302.28 0/0/0/0/49 0/0/0 +98/-0 98 -
T0126 G082 P10 admin - A0140 - - - detached 0 ?
T0127 G082 P10 check+extra - A0140 1.24 0/0/0/0/0 0/0/0 detached 0 ?
T0128 G083 P10 admin - A0142 - - - detached 0 ?
T0129 G083 P10 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0130 G084 P10 admin - A0144 - - - detached 0 ?
T0131 G084 P10 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0132 G085 P10 admin - A0145 - - - detached 0 ?
T0133 G085 P10 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0134 G086 P10 admin - A0147 - - - detached 0 ?
T0135 G086 P10 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0136 G087 P11 check B0155 A0150 154.08 5/0/2/0/14 0/0/0 +0/-6 0 -
T0137 G087 P12 check B0153 A0148 2.31 0/0/1/0/6 0/0/0 missing 0 -
T0138 G087 P13 check B0154 A0149 141.48 1/0/11/0/13 0/0/0 +0/-44 0 -
T0139 G088 P14 check B0156 A0151 210.84 5/0/2/0/14 0/0/0 diff ? -
T0140 G089 P17 admin B0157 A0152 - - - = 0 ?
T0141 G089 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0142 G090 P17 admin - A0142 - - - detached 0 ?
T0143 G090 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0144 G091 P17 admin - A0144 - - - detached 0 ?
T0145 G091 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0146 G092 P17 admin - A0145 - - - detached 0 ?
T0147 G092 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0148 G093 P17 admin - A0147 - - - detached 0 ?
T0149 G093 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0150 G094 P17 admin - A0152 - - - detached 0 ?
T0151 G094 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0152 G095 P17 admin - A0142 - - - detached 0 ?
T0153 G095 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0154 G096 P17 admin - A0144 - - - detached 0 ?
T0155 G096 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0156 G097 P17 admin - A0145 - - - detached 0 ?
T0157 G097 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0158 G098 P17 admin - A0147 - - - detached 0 ?
T0159 G098 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0160 G099 P17 admin - A0152 - - - detached 0 ?
T0161 G099 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0162 G100 P17 admin - A0142 - - - detached 0 ?
T0163 G100 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0164 G101 P17 admin - A0144 - - - detached 0 ?
T0165 G101 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0166 G102 P17 admin - A0145 - - - detached 0 ?
T0167 G102 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0168 G103 P17 admin - A0147 - - - detached 0 ?
T0169 G103 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0170 G104 P17 admin - A0152 - - - detached 0 ?
T0171 G104 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0172 G105 P17 admin - A0142 - - - detached 0 ?
T0173 G105 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0174 G106 P17 admin - A0144 - - - detached 0 ?
T0175 G106 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0176 G107 P17 admin - A0145 - - - detached 0 ?
T0177 G107 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0178 G108 P17 admin - A0147 - - - detached 0 ?
T0179 G108 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0180 G109 P17 admin - A0152 - - - detached 0 ?
T0181 G109 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0182 G110 P17 admin - A0142 - - - detached 0 ?
T0183 G110 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0184 G111 P17 admin - A0144 - - - detached 0 ?
T0185 G111 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0186 G112 P17 admin - A0145 - - - detached 0 ?
T0187 G112 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0188 G113 P17 admin - A0147 - - - detached 0 ?
T0189 G113 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0190 G114 P17 admin - A0152 - - - detached 0 ?
T0191 G114 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0192 G115 P17 admin - A0142 - - - detached 0 ?
T0193 G115 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0194 G116 P17 admin - A0144 - - - detached 0 ?
T0195 G116 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0196 G117 P17 admin - A0145 - - - detached 0 ?
T0197 G117 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0198 G118 P17 admin - A0147 - - - detached 0 ?
T0199 G118 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0200 G119 P17 admin - A0152 - - - detached 0 ?
T0201 G119 P17 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T0202 G120 P17 admin - A0142 - - - detached 0 ?
T0203 G120 P17 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T0204 G121 P17 admin - A0144 - - - detached 0 ?
T0205 G121 P17 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T0206 G122 P17 admin - A0145 - - - detached 0 ?
T0207 G122 P17 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T0208 G123 P17 admin - A0147 - - - detached 0 ?
T0209 G123 P17 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T0210 G124 P17 check B0564 A0510 4013.36 3072/0/1567/0/121 0/0/0 diff 0 -
T0211 G124 outside missing B0398 A0318 - - - missing 0 -
T0212 G124 outside missing - A0318 - - - detached 0 -
T0213 G124 outside missing - A0508 - - - detached 0 -
T0214 G124 outside missing B0310 A0271 - - - missing 0 -
T0215 G124 outside missing B0361 A0318 - - - missing 0 -
T0216 G124 outside missing B0417 A0365 - - - missing 0 -
T0217 G124 outside missing - A0318 - - - detached 0 -
T0218 G124 outside missing B0404 A0360 - - - missing 0 -
T0219 G124 outside missing B0508 A0455 - - - missing 0 -
T0220 G124 outside missing - A0318 - - - detached 0 -
T0221 G124 outside missing B0562 A0508 - - - missing 0 -
T0222 G124 outside missing B0412 A0360 - - - missing 0 -
T0223 G124 outside missing B0414 A0169 - - - missing 0 -
T0224 G124 outside missing B0416 A0318 - - - missing 0 -
T0225 G124 outside missing - A0536 - - - detached 0 -
T0226 G124 outside missing - A0179 - - - detached 0 O
T0227 G124 outside missing B0262 A0223 - - - = 0 -
T0228 G124 outside missing B0269 A0230 - - - = 0 M
T0229 G124 outside missing B0204 A0175 - - - diff 0 -
T0230 G124 outside missing B0270 A0231 - - - = 0 M
T0231 G124 outside missing B0272 A0233 - - - = 0 M
T0232 G124 outside missing B0273 A0234 - - - = 0 M
T0233 G124 outside missing B0274 A0235 - - - = 0 M
T0234 G124 outside missing B0275 A0236 - - - = 0 M
T0235 G124 outside missing B0284 A0245 - - - diff 0 M
T0236 G124 outside missing B0285 A0246 - - - diff 0 M
T0237 G124 outside missing B0207 A0178 - - - = 0 M
T0238 G124 outside missing B0286 A0247 - - - = 0 M
T0239 G124 outside missing B0287 A0248 - - - = 0 M
T0240 G124 outside missing B0208 A0179 - - - = 0 O
T0241 G124 outside missing - A0537 - - - detached 0 -
T0242 G124 outside missing B0353 A0310 - - - = 0 M
T0243 G124 outside missing B0209 A0180 - - - = 0 M
T0244 G124 outside missing B0210 A0181 - - - = 0 M
T0245 G124 outside missing B0211 A0182 - - - = 0 M
T0246 G124 outside missing B0288 A0249 - - - = 0 M
T0247 G124 outside missing B0289 A0250 - - - = 0 M
T0248 G124 outside missing B0214 A0185 - - - = 0 M
T0249 G124 outside missing B0576 A0520 - - - missing 0 -
T0250 G124 outside missing B0571 A0185 - - - missing 0 M
T0251 G124 outside missing B0212 A0183 - - - +20/-61 2 -+name
T0252 G124 outside missing B0215 A0186 - - - = 0 M
T0253 G124 outside missing B0216 A0187 - - - = 0 M
T0254 G124 outside missing B0194 A0165 - - - = 0 M
T0255 G124 outside missing B0291 A0252 - - - = 0 M
T0256 G124 outside missing B0292 A0253 - - - = 0 M
T0257 G124 outside missing - A0538 - - - detached 0 -
T0258 G124 outside missing B0217 A0188 - - - missing 1 -
T0259 G124 outside missing B0577 A0521 - - - missing 2 -
T0260 G124 outside missing B0582 A0526 - - - = 0 M
T0261 G124 outside missing B0294 A0255 - - - missing 0 -
T0262 G124 outside missing B0295 A0256 - - - = 0 M
T0263 G124 outside missing B0296 A0257 - - - = 0 M
T0264 G124 outside missing B0297 A0258 - - - = 0 M
T0265 G124 outside missing B0298 A0259 - - - = 0 M
T0266 G124 outside missing B0299 A0260 - - - = 0 M
T0267 G124 outside missing B0344 A0303 - - - = 0 M
T0268 G124 outside missing - A0539 - - - detached 0 -
T0269 G124 outside missing - A0540 - - - detached 0 -
T0270 G124 outside missing B0305 A0266 - - - diff 0 M
T0271 G124 outside missing B0308 A0269 - - - = 0 M
T0272 G124 outside missing B0309 A0270 - - - = 0 M
T0273 G124 outside missing B0313 A0274 - - - = 0 M
T0274 G124 outside missing B0321 A0282 - - - diff 0 M
T0275 G124 outside missing B0323 A0179 - - - missing 0 O
T0276 G124 outside missing B0220 A0191 - - - = 0 M
T0277 G124 outside missing B0324 A0179 - - - missing 0 O
T0278 G124 outside missing B0328 A0287 - - - = 0 M
T0279 G124 outside missing - A0541 - - - detached 0 -
T0280 G124 outside missing B0347 A0179 - - - missing 0 O
T0281 G124 outside missing B0329 A0288 - - - diff 0 M
T0282 G124 outside missing B0331 A0290 - - - = 0 M
T0283 G124 outside missing B0332 A0291 - - - = 0 M
T0284 G124 outside missing B0333 A0292 - - - = 0 M
T0285 G124 outside missing B0337 A0296 - - - = 0 M
T0286 G124 outside missing B0339 A0298 - - - = 0 M
T0287 G124 outside missing B0341 A0300 - - - diff 0 M
T0288 G124 outside missing B0342 A0301 - - - = 0 M
T0289 G124 outside missing B0584 A0179 - - - missing 0 O
T0290 G124 outside missing B0546 A0492 - - - diff 1 -
T0291 G124 outside missing B0345 A0179 - - - missing 0 O
T0292 G124 outside missing B0221 A0179 - - - missing 0 O
T0293 G124 outside missing B0222 A0192 - - - = 0 O
T0294 G124 outside missing B0583 A0527 - - - missing 0 -
T0295 G124 outside missing B0348 A0305 - - - = 0 M
T0296 G124 outside missing B0573 A0517 - - - = 0 M
T0297 G124 outside missing B0223 A0193 - - - = 0 M
T0298 G124 outside missing B0574 A0518 - - - = 0 M
T0299 G124 outside missing B0359 A0316 - - - = 0 M
T0300 G124 outside missing B0360 A0317 - - - = 0 M
T0301 G124 outside missing B0362 A0319 - - - = 0 M
T0302 G124 outside missing B0363 A0320 - - - = 0 M
T0303 G124 outside missing B0364 A0321 - - - = 0 M
T0304 G124 outside missing B0370 A0327 - - - = 0 M
T0305 G124 outside missing B0366 A0323 - - - +1/-0 1 -+name
T0306 G124 outside missing B0367 A0324 - - - = 0 M
T0307 G124 outside missing B0368 A0325 - - - = 0 M
T0308 G124 outside missing B0369 A0326 - - - = 0 M
T0309 G124 outside missing B0371 A0328 - - - = 0 M
T0310 G124 outside missing B0372 A0329 - - - = 0 M
T0311 G124 outside missing B0192 A0163 - - - diff 0 -
T0312 G124 outside missing B0373 A0330 - - - = 0 M
T0313 G124 outside missing B0374 A0331 - - - = 0 M
T0314 G124 outside missing B0586 A0528 - - - = 0 M
T0315 G124 outside missing B0375 A0332 - - - = 0 M
T0316 G124 outside missing B0376 A0333 - - - = 0 M
T0317 G124 outside missing B0377 A0334 - - - = 0 M
T0318 G124 outside missing B0378 A0335 - - - = 0 M
T0319 G124 outside missing B0379 A0336 - - - = 0 M
T0320 G124 outside missing B0380 A0337 - - - = 0 M
T0321 G124 outside missing B0381 A0338 - - - = 0 M
T0322 G124 outside missing B0587 A0529 - - - = 0 M
T0323 G124 outside missing B0382 A0339 - - - missing 3 -
T0324 G124 outside missing B0383 A0340 - - - = 0 M
T0325 G124 outside missing B0386 A0343 - - - = 0 M
T0326 G124 outside missing B0387 A0344 - - - = 0 M
T0327 G124 outside missing B0388 A0345 - - - = 0 M
T0328 G124 outside missing B0389 A0346 - - - = 0 M
T0329 G124 outside missing B0390 A0347 - - - = 0 M
T0330 G124 outside missing B0391 A0348 - - - = 0 M
T0331 G124 outside missing B0199 A0170 - - - missing 0 -
T0332 G124 outside missing B0392 A0349 - - - = 0 M
T0333 G124 outside missing B0393 A0350 - - - = 0 M
T0334 G124 outside missing B0397 A0354 - - - = 0 M
T0335 G124 outside missing B0575 A0519 - - - = 0 O
T0336 G124 outside missing - A0542 - - - detached 0 -
T0337 G124 outside missing - A0543 - - - detached 0 -
T0338 G124 outside missing - A0544 - - - detached 0 -
T0339 G124 outside missing - A0545 - - - detached 0 -
T0340 G124 outside missing - A0546 - - - detached 0 -
T0341 G124 outside missing B0200 A0171 - - - missing 0 -
T0342 G124 outside missing B0418 A0366 - - - diff 0 M
T0343 G124 outside missing B0419 A0367 - - - diff 0 M
T0344 G124 outside missing B0421 A0369 - - - = 0 M
T0345 G124 outside missing B0422 A0370 - - - = 0 M
T0346 G124 outside missing B0423 A0371 - - - = 0 M
T0347 G124 outside missing B0424 A0372 - - - = 0 M
T0348 G124 outside missing B0425 A0373 - - - = 0 M
T0349 G124 outside missing B0426 A0374 - - - diff 0 M
T0350 G124 outside missing B0547 A0493 - - - missing 1 -
T0351 G124 outside missing B0593 A0531 - - - = 0 M
T0352 G124 outside missing B0437 A0385 - - - diff 0 M
T0353 G124 outside missing B0430 A0378 - - - diff 0 M
T0354 G124 outside missing B0431 A0379 - - - = 0 M
T0355 G124 outside missing B0432 A0380 - - - = 0 M
T0356 G124 outside missing B0433 A0381 - - - diff 0 M
T0357 G124 outside missing B0434 A0382 - - - missing 0 -
T0358 G124 outside missing B0435 A0383 - - - = 0 M
T0359 G124 outside missing B0436 A0384 - - - = 0 M
T0360 G124 outside missing B0438 A0386 - - - = 0 M
T0361 G124 outside missing B0439 A0387 - - - = 0 M
T0362 G124 outside missing B0441 A0389 - - - diff 0 M
T0363 G124 outside missing B0442 A0390 - - - = 0 M
T0364 G124 outside missing B0446 A0394 - - - = 0 M
T0365 G124 outside missing B0447 A0395 - - - = 0 M
T0366 G124 outside missing B0448 A0396 - - - diff 0 M
T0367 G124 outside missing B0457 A0405 - - - = 0 M
T0368 G124 outside missing B0458 A0406 - - - = 0 M
T0369 G124 outside missing B0459 A0407 - - - = 0 M
T0370 G124 outside missing B0462 A0410 - - - diff 0 M
T0371 G124 outside missing B0463 A0411 - - - = 0 M
T0372 G124 outside missing B0466 A0414 - - - = 0 M
T0373 G124 outside missing B0467 A0415 - - - diff 0 M
T0374 G124 outside missing B0468 A0416 - - - = 0 M
T0375 G124 outside missing B0548 A0494 - - - = 0 M
T0376 G124 outside missing B0472 A0420 - - - = 0 M
T0377 G124 outside missing B0203 A0174 - - - = 0 M
T0378 G124 outside missing B0477 A0425 - - - = 0 M
T0379 G124 outside missing B0478 A0426 - - - = 0 M
T0380 G124 outside missing B0479 A0427 - - - = 0 M
T0381 G124 outside missing B0480 A0428 - - - = 0 M
T0382 G124 outside missing B0481 A0429 - - - = 0 M
T0383 G124 outside missing B0482 A0430 - - - = 0 M
T0384 G124 outside missing B0213 A0184 - - - +22/-0 0 M
T0385 G124 outside missing B0484 A0432 - - - = 0 M
T0386 G124 outside missing B0263 A0224 - - - = 0 M
T0387 G124 outside missing B0486 A0434 - - - = 0 M
T0388 G124 outside missing B0487 A0435 - - - = 0 M
T0389 G124 outside missing B0488 A0436 - - - = 0 M
T0390 G124 outside missing B0489 A0437 - - - = 0 M
T0391 G124 outside missing B0490 A0438 - - - diff 0 M
T0392 G124 outside missing B0494 A0442 - - - missing 0 -
T0393 G124 outside missing - A0539 - - - detached 0 -
T0394 G124 outside missing B0595 A0533 - - - = 0 -
T0395 G124 outside missing - A0547 - - - detached 0 -
T0396 G124 outside missing - A0548 - - - detached 0 -
T0397 G124 outside missing - A0549 - - - detached 0 -
T0398 G124 outside missing B0502 A0450 - - - diff 0 M
T0399 G124 outside missing - A0550 - - - detached 0 -
T0400 G124 outside missing B0596 A0534 - - - diff 1 -
T0401 G124 outside missing B0597 A0535 - - - = 0 M
T0402 G124 outside missing B0503 A0451 - - - = 0 -
T0403 G124 outside missing - A0551 - - - detached 0 -
T0404 G124 outside missing B0505 A0382 - - - diff 0 -
T0405 G124 outside missing B0507 A0454 - - - = 0 M
T0406 G124 outside missing B0506 A0453 - - - = 0 M
T0407 G124 outside missing B0509 A0176 - - - diff 0 -
T0408 G124 outside missing B0510 A0456 - - - = 0 M
T0409 G124 outside missing B0511 A0457 - - - = 0 M
T0410 G124 outside missing B0513 A0459 - - - = 0 M
T0411 G124 outside missing B0515 A0461 - - - = 0 M
T0412 G124 outside missing B0201 A0172 - - - = 0 -
T0413 G124 outside missing B0531 A0477 - - - = 0 M
T0414 G124 outside missing B0521 A0467 - - - = 0 M
T0415 G124 outside missing B0365 A0322 - - - = 0 M
T0416 G124 outside missing B0528 A0474 - - - = 0 M
T0417 G124 outside missing B0529 A0475 - - - = 0 M
T0418 G124 outside missing B0530 A0476 - - - = 0 M
T0419 G124 outside missing B0532 A0478 - - - = 0 M
T0420 G124 outside missing B0533 A0479 - - - = 0 M
T0421 G124 outside missing B0534 A0480 - - - diff 0 M
T0422 G124 outside missing B0535 A0481 - - - = 0 M
T0423 G124 outside missing B0536 A0482 - - - missing 3 -
T0424 G124 outside missing B0537 A0483 - - - = 0 M
T0425 G124 outside missing B0538 A0484 - - - = 0 M
T0426 G124 outside missing - A0552 - - - detached 0 -
T0427 G124 outside missing - A0553 - - - detached 0 -
T0428 G124 outside missing B0550 A0496 - - - = 0 M
T0429 G124 outside missing B0552 A0498 - - - = 0 M
T0430 G124 outside missing B0553 A0499 - - - = 0 M
T0431 G124 outside missing - A0554 - - - detached 0 -
T0432 G124 outside missing B0555 A0501 - - - = 0 M
T0433 G124 outside missing B0556 A0502 - - - = 0 M
T0434 G124 outside missing B0558 A0504 - - - = 0 M
T0435 G124 outside missing B0554 A0500 - - - = 0 M
T0436 G124 outside missing B0559 A0505 - - - = 0 M
T0437 G124 outside missing B0560 A0506 - - - = 0 M
T0438 G124 outside missing B0561 A0507 - - - = 0 M
T0439 G124 outside missing B0585 A0179 - - - missing 0 O
T0440 G124 outside missing B0572 A0516 - - - = 0 C
T0441 G124 X063 collision B0319 A0280 - - - = 0 M
T0442 G124 X063 collision B0219 A0190 - - - = 0 M
T0443 G124 X063 missing B0343 A0302 - - - = 0 M
T0444 G124 X063 missing B0303 A0264 - - - = 0 M
T0445 G124 X063 collision B0304 A0265 - - - = 0 M
T0446 G124 X063 missing B0306 A0267 - - - = 0 M
T0447 G124 X063 collision B0320 A0281 - - - = 0 M
T0448 G124 X063 missing B0346 A0304 - - - = 0 M
T0449 G124 X063 missing B0351 A0308 - - - = 0 M
T0450 G124 X063 missing B0354 A0311 - - - = 0 M
T0451 G124 X063 collision B0355 A0312 - - - +31/-0 0 M
T0452 G124 X063 collision B0356 A0313 - - - +0/-35 0 -+name
T0453 G124 X063 missing B0357 A0314 - - - = 0 M
T0454 G124 X063 missing B0358 A0315 - - - missing 2 M
T0455 G124 X063 collision B0394 A0351 - - - = 0 M
T0456 G124 X063 missing B0396 A0353 - - - = 0 M
T0457 G124 X063 missing B0473 A0421 - - - = 0 M
T0458 G124 X063 missing B0476 A0424 - - - = 0 M
T0459 G124 X063 collision B0483 A0431 - - - = 0 M
T0460 G124 X063 missing B0485 A0433 - - - = 0 M
T0461 G124 X063 missing B0491 A0439 - - - = 0 M
T0462 G124 X063 missing B0492 A0440 - - - = 0 M
T0463 G124 X063 missing B0493 A0441 - - - = 0 M
T0464 G124 X063 collision B0496 A0444 - - - = 0 M
T0465 G124 X063 missing B0497 A0445 - - - = 0 M
T0466 G124 X063 collision B0498 A0446 - - - = 0 M
T0467 G124 X063 collision B0544 A0490 - - - = 0 M
T0468 G124 X063 missing B0557 A0503 - - - = 0 M
T0469 G124 X063 missing B0349 A0306 - - - = 0 M
T0470 G124 X063 collision B0428 A0376 - - - = 0 M
T0471 G124 X063 collision - A0555 - - - detached 0 -
T0472 G124 X063 collision - A0556 - - - detached 0 -
T0473 G124 X063 collision - A0557 - - - detached 0 -
T0474 G124 X063 collision - A0442 - - - detached 0 -
T0475 G124 X063 collision - A0442 - - - detached 0 -
T0476 G124 X063 collision - A0558 - - - detached 0 -
T0477 G124 X063 collision - A0559 - - - detached 0 -
T0478 G124 X063 collision - A0560 - - - detached 0 -
T0479 G124 X063 collision - A0561 - - - detached 0 -
T0480 G124 X063 collision - A0562 - - - detached 0 -
T0481 G124 X063 collision - A0563 - - - detached 0 -
T0482 G124 X063 collision - A0564 - - - detached 0 -
T0483 G124 X063 collision - A0565 - - - detached 0 -
T0484 G124 X063 collision - A0566 - - - detached 0 -
T0485 G124 X063 collision B0570 A0515 - - - = 0 M
T0486 G124 X063 missing B0469 A0417 - - - = 0 M
T0487 G124 X063 collision B0568 A0513 - - - missing 0 -
T0488 G124 X063 collision B0495 A0443 - - - = 0 M
T0489 G124 X063 missing B0499 A0447 - - - = 0 M
T0490 G124 X063 collision B0581 A0525 - - - = 0 M
T0491 G124 X063 collision B0501 A0449 - - - +1/-4 1 -+name
T0492 G124 X063 collision B0471 A0419 - - - = 0 M
T0493 G124 X063 collision - A0567 - - - detached 0 -
T0494 G124 X063 collision - A0568 - - - detached 0 -
T0495 G124 X063 collision - A0569 - - - detached 0 -
T0496 G124 X063 collision - A0570 - - - detached 0 -
T0497 G124 X063 collision B0569 A0514 - - - diff 0 -
T0498 G124 X063 collision - A0571 - - - detached 0 -
T0499 G124 X063 collision - A0572 - - - detached 0 -
T0500 G124 X063 collision B0567 A0512 - - - diff 0 -
T0501 G124 X063 collision - A0573 - - - detached 0 -
T0502 G124 X063 collision - A0574 - - - detached 0 -
T0503 G124 X063 collision - A0575 - - - detached 0 -
T0504 G124 P18 collision B0301 A0262 - - - = 0 M
T0505 G124 P19 collision B0307 A0268 - - - = 0 M
T0506 G124 P20 collision B0314 A0275 - - - = 0 M
T0507 G124 P21 collision B0318 A0279 - - - = 0 M
T0508 G124 P22 collision B0322 A0283 - - - = 0 M
T0509 G124 P25 collision B0334 A0293 - - - = 0 M
T0510 G124 P26 collision B0340 A0299 - - - = 0 M
T0511 G124 P27 collision B0311 A0272 - - - diff 0 -
T0512 G124 P28 collision B0224 A0194 - - - = 0 M
T0513 G124 P29 collision B0226 A0196 - - - = 0 M
T0514 G124 P30 collision B0253 A0216 - - - = 0 M
T0515 G124 P31 collision B0427 A0375 - - - = 0 M
T0516 G124 P32 collision B0464 A0412 - - - = 0 M
T0517 G124 P33 collision B0445 A0393 - - - = 0 C
T0518 G124 P34 collision B0512 A0458 - - - = 0 M
T0519 G124 P35 collision B0514 A0460 - - - = 0 M
T0520 G124 P36 collision B0225 A0195 - - - = 0 M
T0521 G124 P17 missing B0315 A0276 - - - = 0 M
T0522 G124 P17 missing B0316 A0277 - - - = 0 M
T0523 G124 P17 missing B0267 A0228 - - - = 0 M
T0524 G124 P17 missing B0268 A0229 - - - = 0 M
T0525 G124 P17 missing B0271 A0232 - - - = 0 M
T0526 G124 P17 missing B0276 A0237 - - - = 0 M
T0527 G124 P17 missing B0277 A0238 - - - = 0 M
T0528 G124 P17 missing B0278 A0239 - - - = 0 M
T0529 G124 P17 missing B0279 A0240 - - - = 0 M
T0530 G124 P17 missing B0280 A0241 - - - = 0 M
T0531 G124 P17 missing B0281 A0242 - - - = 0 M
T0532 G124 P17 missing B0282 A0243 - - - = 0 M
T0533 G124 P17 missing B0283 A0244 - - - = 0 M
T0534 G124 P17 missing B0302 A0263 - - - = 0 M
T0535 G124 P17 missing B0352 A0309 - - - = 0 M
T0536 G124 P17 missing B0312 A0273 - - - = 0 M
T0537 G124 P17 missing B0317 A0278 - - - = 0 M
T0538 G124 P17 missing B0326 A0285 - - - = 0 M
T0539 G124 P17 missing B0327 A0286 - - - = 0 M
T0540 G124 P17 missing B0330 A0289 - - - = 0 M
T0541 G124 P17 missing B0335 A0294 - - - = 0 M
T0542 G124 P17 missing B0336 A0295 - - - = 0 M
T0543 G124 P17 missing B0338 A0297 - - - = 0 M
T0544 G124 P17 missing B0384 A0341 - - - missing 0 -
T0545 G124 P17 missing B0385 A0342 - - - = 0 M
T0546 G124 P17 missing B0395 A0352 - - - = 0 M
T0547 G124 P17 missing B0420 A0368 - - - = 0 M
T0548 G124 P17 missing B0440 A0388 - - - = 0 M
T0549 G124 P17 missing B0443 A0391 - - - = 0 M
T0550 G124 P17 missing B0444 A0392 - - - = 0 M
T0551 G124 P17 missing B0449 A0397 - - - = 0 M
T0552 G124 P17 missing B0450 A0398 - - - = 0 M
T0553 G124 P17 missing B0451 A0399 - - - = 0 M
T0554 G124 P17 missing B0452 A0400 - - - = 0 M
T0555 G124 P17 missing B0453 A0401 - - - = 0 M
T0556 G124 P17 missing B0454 A0402 - - - = 0 M
T0557 G124 P17 missing B0455 A0403 - - - = 0 M
T0558 G124 P17 missing B0456 A0404 - - - = 0 M
T0559 G124 P17 missing B0460 A0408 - - - = 0 M
T0560 G124 P17 missing B0461 A0409 - - - = 0 M
T0561 G124 P17 missing B0465 A0413 - - - = 0 M
T0562 G124 P17 missing B0474 A0422 - - - = 0 M
T0563 G124 P17 missing B0475 A0423 - - - = 0 M
T0564 G124 P17 missing B0504 A0452 - - - = 0 M
T0565 G124 P17 missing B0516 A0462 - - - = 0 M
T0566 G124 P17 missing B0545 A0491 - - - = 0 M
T0567 G124 P17 missing B0551 A0497 - - - = 0 M
T0568 G124 P17 missing B0470 A0418 - - - = 0 M
T0569 G124 P17 missing B0205 A0176 - - - diff 0 -
T0570 G124 P17 missing B0517 A0463 - - - = 0 M
T0571 G124 P17 missing B0518 A0464 - - - diff 0 M
T0572 G124 P17 missing B0519 A0465 - - - = 0 M
T0573 G124 P17 missing B0520 A0466 - - - = 0 M
T0574 G124 P17 missing B0265 A0226 - - - missing 38 M
T0575 G124 P17 missing B0206 A0177 - - - = 0 O
T0576 G124 P17 missing B0266 A0227 - - - = 0 M
T0577 G124 P17 missing B0522 A0468 - - - = 0 C+name
T0578 G124 P17 missing B0523 A0469 - - - = 0 M
T0579 G124 P17 missing B0524 A0470 - - - = 0 M
T0580 G124 P17 missing B0525 A0471 - - - = 0 M
T0581 G124 P17 missing B0526 A0472 - - - = 0 M
T0582 G124 P17 missing B0527 A0473 - - - = 0 M
T0583 G124 P17 missing B0539 A0485 - - - = 0 M
T0584 G124 P17 missing B0540 A0486 - - - = 0 M
T0585 G124 P17 missing B0541 A0487 - - - = 0 M
T0586 G124 P17 missing B0542 A0488 - - - = 0 M
T0587 G124 P17 missing B0543 A0489 - - - = 0 M
T0588 G124 P17 missing B0549 A0495 - - - = 0 M
T0589 G124 outside missing B0293 A0254 - - - missing 0 -
T0590 G124 outside missing B0230 A0198 - - - missing 0 -
T0591 G124 outside missing B0399 A0355 - - - missing 0 -
T0592 G124 outside missing B0232 A0199 - - - missing 0 -
T0593 G124 outside missing B0233 A0200 - - - missing 1 -
T0594 G124 outside missing B0231 A0169 - - - missing 0 -
T0595 G124 outside missing B0246 A0211 - - - = 0 -
T0596 G124 outside missing B0588 A0214 - - - missing 0 -
T0597 G124 outside missing B0589 A0530 - - - = 0 -
T0598 G124 outside missing B0400 A0356 - - - missing 0 -
T0599 G124 outside missing B0234 A0201 - - - missing 0 -
T0600 G124 outside missing B0235 A0202 - - - = 0 -
T0601 G124 outside missing B0236 A0203 - - - missing 0 -
T0602 G124 outside missing B0598 A0359 - - - missing 0 -
T0603 G124 outside missing B0237 A0204 - - - missing 0 -
T0604 G124 outside missing B0238 A0205 - - - missing 0 -
T0605 G124 outside missing B0239 A0206 - - - missing 0 -
T0606 G124 outside missing B0240 A0207 - - - missing 0 -
T0607 G124 outside missing B0241 A0208 - - - missing 0 -
T0608 G124 outside missing B0401 A0357 - - - missing 0 -
T0609 G124 outside missing B0402 A0358 - - - = 0 -
T0610 G124 outside missing B0242 A0209 - - - missing 0 -
T0611 G124 outside missing B0243 A0210 - - - missing 0 -
T0612 G124 outside missing B0244 A0205 - - - missing 0 -
T0613 G124 outside missing B0245 A0198 - - - = 0 -
T0614 G124 outside missing B0247 A0199 - - - = 0 -
T0615 G124 outside missing B0407 A0362 - - - = 0 -
T0616 G124 outside missing B0248 A0212 - - - missing 1 -
T0617 G124 outside missing B0403 A0359 - - - missing 0 -
T0618 G124 outside missing B0405 A0357 - - - missing 0 -
T0619 G124 outside missing B0406 A0361 - - - missing 0 -
T0620 G124 outside missing B0249 A0213 - - - missing 0 -
T0621 G124 outside missing B0408 A0363 - - - +1/-0 1 -
T0622 G124 outside missing - A0364 - - - detached 0 -
T0623 G124 outside missing B0409 A0357 - - - missing 0 -
T0624 G124 outside missing B0591 A0357 - - - missing 0 -
T0625 G124 outside missing B0410 A0364 - - - missing 0 -
T0626 G124 outside missing B0411 A0214 - - - missing 0 -
T0627 G124 outside missing B0250 A0201 - - - missing 0 -
T0628 G124 outside missing B0413 A0206 - - - missing 0 -
T0629 G124 outside missing B0563 A0509 - - - diff 0 -+name
T0630 G124 outside missing B0198 A0169 - - - missing 0 -
T0631 G124 outside missing B0251 A0214 - - - missing 0 -
T0632 G124 outside missing B0415 A0359 - - - missing 0 -
T0633 G124 outside missing B0252 A0215 - - - diff 2 -
T0634 G124 outside missing B0592 A0214 - - - missing 0 -
T0635 G124 outside missing B0229 A0197 - - - missing 0 -
T0636 G124 outside missing B0255 A0218 - - - = 0 -
T0637 G124 outside missing B0256 A0219 - - - missing 0 -
T0638 G124 outside missing B0257 A0220 - - - missing 0 -
T0639 G124 outside missing B0258 A0221 - - - missing 1 -
T0640 G124 outside missing B0196 A0167 - - - = 0 -
T0641 G124 outside missing B0259 A0222 - - - missing 0 -
T0642 G124 outside missing B0429 A0377 - - - missing 1 -
T0643 G124 outside missing B0260 A0222 - - - missing 0 -
T0644 G124 outside missing B0261 A0219 - - - missing 0 -
T0645 G124 outside missing B0195 A0166 - - - missing 2 -
T0646 G125 P37 check B0639 A0616 23661.04 0/0/29/0/5 46/897/0 = 0 O
T0647 G126 P38 check B0684 A0661 646.98 0/0/0/0/89 0/0/0 ? ? ?
T0648 G127 P38 check B0685 A0662 18.20 0/0/2/0/0 0/0/0 = 0 ?
T0649 G128 P38 check B0686 A0663 24.20 0/0/2/0/0 0/0/0 = 0 ?
T0650 G129 P38 check B0687 A0664 0.14 0/0/2/0/0 0/0/0 = 0 ?
T0651 G130 P38 check B0688 A0665 1.31 0/0/2/0/0 0/0/0 = 0 ?
T0652 G131 P38 check B0689 A0666 0.30 0/0/2/0/0 0/0/0 = 0 ?
T0653 G132 P38 check B0690 A0667 31.35 0/0/2/0/0 0/0/0 = 0 ?
T0654 G133 P38 check B0691 A0668 4.34 0/0/2/0/0 0/0/0 = 0 ?
T0655 G134 P38 check B0692 A0669 16.10 0/0/2/0/0 0/0/0 = 0 ?
T0656 G135 P38 check B0693 A0670 1.67 0/0/2/0/0 0/0/0 = 0 ?
T0657 G136 P38 check B0694 A0671 16.79 0/0/2/0/0 0/0/0 = 0 ?
T0658 G137 P38 check B0695 A0672 8.10 0/0/2/0/0 0/0/0 = 0 ?
T0659 G138 P38 check B0696 A0673 24.79 0/0/2/0/0 0/0/0 = 0 ?
T0660 G139 P38 check B0697 A0674 2.79 0/0/2/0/0 0/0/0 = 0 ?
T0661 G140 P38 check B0698 A0675 2.97 0/0/2/0/0 0/0/0 = 0 ?
T0662 G141 P38 check B0699 A0676 1.76 0/0/2/0/0 0/0/0 = 0 ?
T0663 G142 P38 check B0700 A0677 0.19 0/0/2/0/0 0/0/0 = 0 ?
T0664 G143 P38 check B0701 A0678 25.78 0/0/2/0/0 0/0/0 = 0 ?
T0665 G144 P38 check B0702 A0679 8.29 0/0/2/0/0 0/0/0 = 0 ?
T0666 G145 P38 check B0703 A0680 15.07 0/0/2/0/0 0/0/0 = 0 ?
T0667 G146 P38 check B0704 A0681 15.80 0/0/2/0/0 0/0/0 = 0 ?
T0668 G147 P38 check B0705 A0682 1.00 0/0/2/0/0 0/0/0 = 0 ?
T0669 G148 P38 check B0706 A0683 0.54 0/0/2/0/0 0/0/0 = 0 ?
T0670 G149 P38 check B0707 A0684 11.97 0/0/2/0/0 0/0/0 = 0 ?
T0671 G150 P38 check B0708 A0685 5.05 0/0/2/0/0 0/0/0 = 0 ?
T0672 G151 P38 check B0709 A0686 1.20 0/0/2/0/0 0/0/0 = 0 ?
T0673 G152 P38 check B0710 A0687 0.60 0/0/2/0/0 0/0/0 = 0 ?
T0674 G153 P38 check B0711 A0688 7.99 0/0/2/0/0 0/0/0 = 0 ?
T0675 G154 P38 check B0712 A0689 0.14 0/0/2/0/0 0/0/0 = 0 ?
T0676 G155 P38 check B0713 A0690 0.18 0/0/2/0/0 0/0/0 = 0 ?
T0677 G156 P38 check B0714 A0691 1.10 0/0/2/0/0 0/0/0 = 0 ?
T0678 G157 P38 check B0715 A0692 2.44 0/0/2/0/0 0/0/0 = 0 ?
T0679 G158 P38 check B0716 A0693 0.83 0/0/2/0/0 0/0/0 = 0 ?
T0680 G159 P38 check B0717 A0694 98.32 0/0/4/0/0 0/0/0 = 0 ?
T0681 G160 P38 check B0718 A0695 203.45 0/0/4/0/0 0/0/0 = 0 ?
T0682 G161 P38 check B0719 A0696 0.40 0/0/2/0/0 0/0/0 = 0 ?
T0683 G162 P38 check B0720 A0697 3.01 0/0/2/0/0 0/0/0 = 0 ?
T0684 G163 P38 check B0721 A0698 0.29 0/0/2/0/0 0/0/0 = 0 ?
T0685 G164 P38 check B0722 A0699 14.08 0/0/0/0/2 0/0/0 = 0 ?
T0686 G165 P38 check B0723 A0700 6.06 0/0/2/0/0 0/0/0 = 0 ?
T0687 G166 P38 check B0724 A0701 1.64 0/0/2/0/0 0/0/0 = 0 ?
T0688 G167 X004 check B0725 A0702 0.61 0/0/1/0/2 0/0/0 ? ? ?
T0689 G168 X004 check ? - 0.25 0/0/0/0/0 0/0/0 unborn ? ?
T0690 G170 X006 check B0726 A0703 60.25 0/0/0/0/0 0/0/0 +9/-0 9 ?
T0691 G171 X007 check B0727 A0704 81.29 1/0/0/0/0 0/0/0 = 0 ?
T0692 G172 X007 check B0728 A0705 113.23 0/0/0/0/0 0/0/0 = 0 ?
T0693 G173 X007 check B0729 A0706 3.28 17/0/3/0/1 0/0/0 = 0 ?
T0694 G174 X007 check B0730 A0707 273.29 0/0/0/0/0 0/0/0 = 0 ?
T0695 G175 X007 check B0731 A0708 157.05 0/0/0/0/0 0/0/0 +56/-0 56 ?
T0696 G176 X007 check B0732 A0709 235.53 7/0/0/0/6 0/0/0 = 0 ?
T1634 G1114 X013 check - A0710 35.53 1/0/1/0/0 0/0/0 detached ? ?
T1635 G1115 X013 check B0733 A0121 1.04 0/0/1/0/0 0/0/0 = 0 -
T1636 G1116 X013 check B0734 A0711 102.26 0/0/0/0/0 0/0/0 ? ? ?
T1637 G1117 X013 check B0735 A0712 142.39 0/0/1/0/0 0/0/0 = 0 ?
T1638 G1118 X013 check B0736 A0713 4.27 0/0/1/0/0 0/0/0 = 0 ?
T1639 G1119 X013 check B0737 A0714 28.30 0/0/1/0/0 0/0/0 = 0 ?
T1640 G1120 X013 check - A0716 11.60 0/0/0/0/0 0/0/0 detached 0 ?
T1641 G1121 X013 check B0739 A0712 142.51 0/0/31/0/0 0/0/0 = 0 ?
T1642 G1122 X013 check B0740 A0717 110.31 0/0/36/0/0 0/0/0 = 0 ?
T1643 G1123 X013 check B0741 A0718 110.34 0/0/36/0/0 0/0/0 = 0 ?
T1644 G1124 X013 check B0742 A0719 4.26 0/0/1/0/0 0/0/0 = 0 ?
T1645 G1125 X013 check B0743 A0714 28.44 0/0/0/0/0 0/0/0 = 0 ?
T1646 G1126 X013 check B0744 A0720 53.15 0/0/1/0/0 0/0/0 = 0 ?
T1647 G1127 X013 check B0746 A0722 0.20 0/0/1/0/0 0/0/0 diff 2 -
T1648 G1128 X013 check B0747 A0723 23.88 0/0/1/0/0 0/0/0 = 0 ?
T1649 G1129 X013 check - A0724 198.84 0/0/0/0/0 0/0/0 detached 0 ?
T1650 G1130 X013 check - A0725 13.26 0/0/0/0/0 0/0/0 detached 0 ?
T1651 G1131 X013 check - A0727 24.55 0/0/0/0/1 0/0/0 detached 0 ?
T1652 G1132 X013 check - A0724 198.84 0/0/0/0/0 0/0/0 detached 0 ?
T1653 G1133 X013 check - A0725 13.26 0/0/0/0/0 0/0/0 detached 0 ?
T1654 G1134 X013 check - A0727 24.55 0/0/0/0/1 0/0/0 detached 0 ?
T1655 G1135 X013 check B0754 A0728 1.26 0/0/0/0/0 0/0/0 ? ? ?
T1656 G1135 X013 check+extra - A0728 0.00 0/0/0/0/0 0/0/0 detached ? ?
T1657 G1136 X013 check B0755 A0729 0.38 0/0/0/0/0 0/0/0 ? ? ?
T1658 G1137 X013 check - - 0.91 0/0/0/0/0 0/0/0 unborn ? ?
T1659 G1138 X013 check B0756 A0730 26.58 0/0/0/0/0 0/0/0 = 0 ?
T1660 G1139 X013 check - - 3.45 0/0/0/0/0 0/0/0 unborn ? ?
T1661 G1140 X013 check B0757 A0731 3.14 162/162/45/0/0 0/0/0 = 0 ?
T1662 G1141 X013 check B0758 A0717 110.31 0/0/36/0/0 0/0/0 = 0 ?
T1663 G1142 X013 check B0759 A0718 110.34 0/0/36/0/0 0/0/0 = 0 ?
T1664 G1143 P17 check B1380 A0954 22909.95 0/0/1/0/8 0/0/0 diff 0 -
T1665 G1143 outside missing B0784 A0751 - - - = 0 M
T1666 G1143 outside missing B0843 A0799 - - - diff 0 -
T1667 G1143 outside missing B0847 A0802 - - - missing 2 M
T1668 G1143 outside missing - A0915 - - - detached 0 -
T1669 G1143 outside missing B0852 A0807 - - - missing 1 M
T1670 G1143 outside missing B0853 A0808 - - - missing 0 -
T1671 G1143 outside missing B0768 A0735 - - - = 0 M
T1672 G1143 outside missing B0769 A0736 - - - = 0 M
T1673 G1143 outside missing B0770 A0737 - - - = 0 M
T1674 G1143 outside missing B0772 A0739 - - - = 0 M
T1675 G1143 outside missing B0773 A0740 - - - = 0 M
T1676 G1143 outside missing B0774 A0741 - - - = 0 M
T1677 G1143 outside missing B0776 A0743 - - - = 0 M
T1678 G1143 outside missing B0777 A0744 - - - = 0 M
T1679 G1143 outside missing B0874 A0815 - - - = 0 M
T1680 G1143 outside missing B0778 A0745 - - - = 0 M
T1681 G1143 outside missing B0868 A0810 - - - = 0 M
T1682 G1143 outside missing B0818 A0781 - - - diff 0 -
T1683 G1143 outside missing B1075 A0928 - - - = 0 M
T1684 G1143 outside missing B0870 A0812 - - - = 0 M
T1685 G1143 outside missing B1079 A0930 - - - missing 0 -
T1686 G1143 outside missing - A0928 - - - detached 0 M
T1687 G1143 outside missing - A0967 - - - detached 0 -
T1688 G1143 outside missing B0872 A0810 - - - missing 0 M
T1689 G1143 outside missing B0873 A0814 - - - diff 0 -
T1690 G1143 outside missing B0779 A0746 - - - missing 0 -
T1691 G1143 outside missing B0780 A0747 - - - = 0 M
T1692 G1143 outside missing B0781 A0748 - - - missing 0 -
T1693 G1143 outside missing B1082 A0933 - - - missing 0 -
T1694 G1143 outside missing B0782 A0749 - - - = 0 M
T1695 G1143 outside missing B1083 A0934 - - - = 0 M
T1696 G1143 outside missing B0876 A0817 - - - = 0 M
T1697 G1143 outside missing B0877 A0818 - - - missing 0 M
T1698 G1143 outside missing B0878 A0819 - - - missing 0 -
T1699 G1143 outside missing B0879 A0748 - - - missing 0 -
T1700 G1143 outside missing B0880 A0818 - - - = 0 M
T1701 G1143 outside missing B0881 A0820 - - - = 0 M
T1702 G1143 outside missing B0883 A0822 - - - = 0 M
T1703 G1143 outside missing B0884 A0823 - - - = 0 M
T1704 G1143 outside missing B0885 A0824 - - - missing 0 -
T1705 G1143 outside missing B0791 A0758 - - - = 0 M
T1706 G1143 outside missing B0895 A0831 - - - = 0 M
T1707 G1143 outside missing B0896 A0832 - - - diff 0 M
T1708 G1143 outside missing B0792 A0759 - - - = 0 M
T1709 G1143 outside missing - A0968 - - - detached 0 -
T1710 G1143 outside missing B0898 A0834 - - - missing 0 -
T1711 G1143 outside missing B0793 A0760 - - - = 0 M
T1712 G1143 outside missing B0900 A0836 - - - = 0 M
T1713 G1143 outside missing B0902 A0838 - - - diff 1 -
T1714 G1143 outside missing B0903 A0839 - - - = 0 M
T1715 G1143 outside missing B0904 A0840 - - - = 0 M
T1716 G1143 outside missing B0905 A0841 - - - diff 0 -
T1717 G1143 outside missing B0907 A0843 - - - diff 2 M
T1718 G1143 outside missing B0908 A0844 - - - = 0 M
T1719 G1143 outside missing B0909 A0845 - - - diff 0 -
T1720 G1143 outside missing B0911 A0847 - - - missing 0 -
T1721 G1143 outside missing B0910 A0846 - - - missing 0 -
T1722 G1143 outside missing B0912 A0848 - - - missing 6 M
T1723 G1143 outside missing B0913 A0849 - - - = 0 C
T1724 G1143 outside missing B0901 A0837 - - - = 0 M
T1725 G1143 outside missing B0914 A0850 - - - missing 0 -
T1726 G1143 outside missing - A0835 - - - detached 0 -
T1727 G1143 outside missing - A0746 - - - detached 0 -
T1728 G1143 outside missing - A0969 - - - detached 0 -
T1729 G1143 outside missing - A0970 - - - detached 0 -
T1730 G1143 outside missing B0798 A0765 - - - = 0 M
T1731 G1143 outside missing B0805 A0772 - - - diff 0 M
T1732 G1143 outside missing B0991 A0895 - - - = 0 M
T1733 G1143 outside missing B1235 A0957 - - - = 0 M
T1734 G1143 outside missing B0830 A0790 - - - = 0 M
T1735 G1143 outside missing B1017 A0911 - - - = 0 M
T1736 G1143 outside missing B1018 A0834 - - - diff 0 -
T1737 G1143 outside missing B1020 A0912 - - - missing 0 -
T1738 G1143 outside missing B1021 A0913 - - - missing 6 M
T1739 G1143 outside missing B1022 A0808 - - - missing 0 -
T1740 G1143 outside missing B1023 A0914 - - - missing 4 M
T1741 G1143 outside missing B1024 A0915 - - - missing 0 -
T1742 G1143 outside missing B1026 A0917 - - - = 0 M
T1743 G1143 outside missing - A0971 - - - detached 0 -
T1744 G1143 outside missing B1029 A0919 - - - = 0 M
T1745 G1143 outside missing - A0972 - - - detached 0 -
T1746 G1143 outside missing B1369 A0963 - - - diff 0 -
T1747 G1143 X013 check B0804 A0771 96.80 26/0/1/0/0 0/0/0 missing 0 -
T1748 G1143 X013 check B1119 A0946 374.98 53/53/0/0/19 0/0/0 missing 0 -
T1749 G1143 X013 check B0815 A0780 91.76 0/0/1/0/0 0/0/0 = 0 M
T1750 G1143 X013 check B0814 A0779 91.77 0/0/1/0/0 0/0/0 missing 2 M
T1751 G1143 X013 check B0997 A0900 378.62 3/0/6/0/20 0/0/0 missing 3 -
T1752 G1143 X013 check B0998 A0901 378.02 0/0/0/0/20 0/0/0 diff 0 -
T1753 G1143 X013 check B0838 A0794 371.09 0/0/6/0/19 0/0/0 missing 0 M
T1754 G1143 X013 check B1042 A0926 371.37 0/0/0/0/19 0/0/0 = 0 M
T1755 G1143 X013 check B0839 A0795 371.19 29/11/8/0/19 0/0/0 missing 0 -
T1756 G1143 X013 check B0840 A0796 371.15 0/0/0/0/19 0/0/0 = 0 M
T1757 G1143 X013 check B0841 A0797 372.02 5/0/0/0/19 0/0/0 diff 0 -
T1758 G1143 X013 check B0842 A0798 372.06 0/0/0/0/19 0/0/0 = 0 O
T1759 G1143 X013 check B0845 A0800 94.58 3/2/0/0/0 0/0/0 diff 0 -
T1760 G1143 X013 check - A0973 94.83 0/0/0/0/0 0/0/0 detached 0 -
T1761 G1143 X013 check B0848 A0803 374.85 0/0/0/0/19 0/0/0 missing 2 M
T1762 G1143 X013 check+op B0850 A0805 374.92 0/0/0/0/19 0/0/0 missing 1 M
T1763 G1143 X013 check B0851 A0806 375.31 0/0/0/0/19 0/0/0 missing 6 M
T1764 G1143 X013 check B0820 A0782 372.00 0/0/0/0/19 0/0/0 missing 1 -
T1765 G1143 X013 check B0893 A0830 375.36 0/0/0/0/20 0/0/0 = 0 M
T1766 G1143 X013 check B1084 A0935 378.42 0/0/0/0/20 0/0/0 = 0 M
T1767 G1143 X013 check B0882 A0821 379.17 0/0/0/0/19 0/0/0 = 0 M
T1768 G1143 X013 check B1085 A0936 378.48 0/0/0/0/20 0/0/0 = 0 M
T1769 G1143 X013 check B0821 A0783 370.81 0/0/0/0/19 0/0/0 = 0 M
T1770 G1143 X013 check B1096 A0792 371.51 6/0/0/0/19 0/0/0 diff 0 -
T1771 G1143 X013 check B1097 A0938 371.50 0/0/0/0/19 0/0/0 = 0 M
T1772 G1143 X013 check B1100 A0941 371.97 0/0/0/0/19 0/0/0 = 0 M
T1773 G1143 X013 check B1101 A0942 372.01 8/0/0/0/19 0/0/0 diff 0 -
T1774 G1143 X013 check B0822 A0784 370.81 0/0/0/0/19 0/0/0 diff 0 M
T1775 G1143 X013 check B1103 A0943 370.91 0/0/0/0/19 0/0/0 = 0 M
T1776 G1143 X013 check B0823 A0785 86.57 0/0/0/0/0 0/0/0 missing 0 -
T1777 G1143 X013 check B0888 A0826 371.37 0/0/0/0/19 0/0/0 = 0 M+name
T1778 G1143 X013 check B1106 A0945 372.63 0/0/0/0/19 0/0/0 = 0 M
T1779 G1143 X013 check B0786 A0753 97.04 0/0/0/0/0 0/0/0 = 0 M
T1780 G1143 X013 check B0899 A0835 88.10 3/0/0/0/0 0/0/0 missing 0 -
T1781 G1143 X013 check B0801 A0768 380.98 0/0/0/0/19 0/0/0 = 0 M
T1782 G1143 X013 check B1387 A0964 349.18 11/11/0/0/2 0/0/0 missing 0 -
T1783 G1143 X013 check B1377 A0835 372.33 4/0/0/0/19 0/0/0 missing 0 -
T1784 G1143 X013 check B0794 A0761 97.00 0/0/0/0/0 0/0/0 = 0 M
T1785 G1143 X013 check B0795 A0762 97.00 0/0/0/0/0 0/0/0 = 0 M
T1786 G1143 X013 check B0796 A0763 381.20 0/0/0/0/19 0/0/0 = 0 M
T1787 G1143 X013 check B0800 A0767 381.24 0/0/0/0/19 0/0/0 = 0 M
T1788 G1143 X013 check B0797 A0764 96.99 0/0/0/0/0 0/0/0 = 0 M
T1789 G1143 X013 check B0824 A0786 371.94 0/0/0/0/19 0/0/0 = 0 M
T1790 G1143 X013 check B0825 A0787 87.81 0/0/0/0/0 0/0/0 = 0 C
T1791 G1143 X013 check B0799 A0766 96.90 0/0/0/0/0 0/0/0 = 0 M
T1792 G1143 X013 check B0802 A0769 96.76 0/0/0/0/0 0/0/0 = 0 M
T1793 G1143 X013 check B0806 A0773 96.92 0/0/0/0/0 0/0/0 = 0 M
T1794 G1143 X013 check B0807 A0774 97.05 0/0/0/0/0 0/0/0 = 0 M
T1795 G1143 X013 check B0990 A0894 353.12 0/0/0/0/1 0/0/0 = 0 M
T1796 G1143 X013 check B0994 A0897 373.06 0/0/0/0/19 0/0/0 missing 9 -
T1797 G1143 X013 check B0995 A0898 373.20 0/0/0/0/19 0/0/0 = 0 M
T1798 G1143 X013 check B0996 A0899 373.19 0/0/0/0/19 0/0/0 missing 2 M
T1799 G1143 X013 check B1232 A0955 372.00 0/0/0/0/19 0/0/0 = 0 M
T1800 G1143 X013 check B1233 A0942 372.02 3/0/0/0/19 0/0/0 diff 0 -
T1801 G1143 X013 check B0999 A0902 379.11 0/0/0/0/21 0/0/0 = 0 M
T1802 G1143 X013 check B0811 A0777 376.30 0/0/0/0/19 0/0/0 = 0 M
T1803 G1143 X013 check B0831 A0791 371.78 0/0/0/0/19 0/0/0 = 0 C
T1804 G1143 X013 check B1014 A0909 371.61 0/0/0/0/19 0/0/0 = 0 M
T1805 G1143 X013 check+op B1299 A0959 371.07 0/0/0/0/19 0/0/0 = 0 M
T1806 G1143 X013 check B0834 A0792 371.52 0/0/1/0/19 0/0/0 diff 0 -
T1807 G1143 X013 check B0813 A0778 96.93 0/0/0/0/0 0/0/0 = 0 M
T1808 G1143 X013 check B1036 A0922 371.40 0/0/0/0/19 0/0/0 = 0 M
T1809 G1143 X013 check B0836 A0755 373.28 31/0/1/0/19 0/0/0 missing 0 -
T1810 G1143 X013 check B1198 A0952 91.40 2/0/0/0/0 0/0/0 missing 1 -
T1811 G1143 X013 check B1016 A0910 376.37 0/0/0/0/19 0/0/0 = 0 M
T1812 G1143 X013 check B1019 A0834 376.33 10/0/2/0/19 0/0/0 diff 0 -
T1813 G1143 X013 check B1376 A0794 376.73 0/0/0/0/20 0/0/0 = 0 M
T1814 G1143 X013 check B1039 A0924 370.85 13/0/8/0/19 0/0/0 missing 0 -
T1815 G1143 X013 check B1040 A0925 376.55 0/0/0/0/20 0/0/0 = 0 M
T1816 G1143 X063 check B1114 A0280 61.62 0/0/0/0/18 0/0/0 = 0 M
T1817 G1143 X063 check B1126 A0948 376.03 0/0/0/0/19 0/0/0 = 0 M
T1818 G1143 X063 check B0901 A0837 375.10 2/2/0/0/19 0/0/0 = 0 M
T1819 G1143 X063 check B1127 A0949 375.51 0/0/0/0/19 0/0/0 = 0 M
T1820 G1143 X063 check B1128 A0950 375.30 0/0/0/0/19 0/0/0 = 0 M
T1821 G1143 X063 check B0866 A0190 80.25 0/0/0/0/20 0/0/0 = 0 M
T1822 G1143 X063 check B1089 A0265 61.73 0/0/0/0/18 0/0/0 = 0 M
T1823 G1143 X063 check B1115 A0281 61.69 0/0/0/0/18 0/0/0 = 0 M
T1824 G1143 X063 check B1156 A0312 61.54 0/0/1/0/18 0/0/0 +31/-0 0 M
T1825 G1143 X063 check B1157 A0313 59.13 0/0/1/0/18 0/0/0 +0/-35 0 -+name
T1826 G1143 X063 check B1195 A0351 59.09 0/0/0/0/18 0/0/0 = 0 M
T1827 G1143 X063 check B1292 A0431 61.24 0/0/0/0/18 0/0/0 = 0 M
T1828 G1143 X063 check B1306 A0444 62.87 0/0/0/0/19 0/0/0 = 0 M
T1829 G1143 X063 check B1308 A0446 58.86 0/0/1/0/0 0/0/0 = 0 M
T1830 G1143 X063 check B1357 A0490 59.07 0/0/0/0/18 0/0/0 = 0 M
T1831 G1143 X063 check B1236 A0376 61.91 0/0/0/0/18 0/0/0 = 0 M
T1832 G1143 X063 check - A0555 61.67 0/0/1/0/0 0/0/0 detached 0 -
T1833 G1143 X063 check - A0556 61.64 0/0/1/0/0 0/0/0 detached 0 -
T1834 G1143 X063 check - A0557 61.47 0/0/1/0/0 0/0/0 detached 0 -
T1835 G1143 X063 check - A0442 61.77 0/0/1/0/0 0/0/0 detached 0 -
T1836 G1143 X063 check - A0442 61.77 0/0/1/0/0 0/0/0 detached 0 -
T1837 G1143 X063 check - A0558 61.64 0/0/1/0/0 0/0/0 detached 0 -
T1838 G1143 X063 check - A0559 61.67 0/0/1/0/0 0/0/0 detached 0 -
T1839 G1143 X063 check - A0560 61.47 0/0/1/0/0 0/0/0 detached 0 -
T1840 G1143 X063 check - A0561 61.75 0/0/1/0/0 0/0/0 detached 0 -
T1841 G1143 X063 check - A0562 61.71 0/0/1/0/0 0/0/0 detached 0 -
T1842 G1143 X063 check - A0563 61.68 0/0/1/0/0 0/0/0 detached 0 -
T1843 G1143 X063 check - A0564 61.56 0/0/1/0/0 0/0/0 detached 0 -
T1844 G1143 X063 check - A0565 61.57 0/0/1/0/0 0/0/0 detached 0 -
T1845 G1143 X063 check - A0566 61.62 0/0/1/0/0 0/0/0 detached 0 -
T1846 G1143 X063 check B1386 A0515 59.06 0/0/0/0/18 0/0/0 = 0 M
T1847 G1143 X063 check B1384 A0513 61.74 0/0/1/0/0 0/0/0 missing 0 -
T1848 G1143 X063 check B1305 A0443 61.94 0/0/0/0/18 0/0/0 = 0 M
T1849 G1143 X063 check B1401 A0525 81.52 0/0/1/0/4 0/0/0 = 0 M
T1850 G1143 X063 check B1312 A0449 61.73 0/0/0/0/0 0/0/0 +1/-4 1 -+name
T1851 G1143 X063 check B1279 A0419 61.86 0/0/0/0/18 0/0/0 = 0 M
T1852 G1143 X063 check - A0567 58.91 0/0/1/0/0 0/0/0 detached 0 -
T1853 G1143 X063 check - A0568 58.89 0/0/1/0/0 0/0/0 detached 0 -
T1854 G1143 X063 check - A0569 58.94 0/0/1/0/0 0/0/0 detached 0 -
T1855 G1143 X063 check - A0570 58.86 0/0/1/0/0 0/0/0 detached 0 -
T1856 G1143 X063 check B1385 A0514 61.88 0/0/1/0/0 0/0/0 diff 0 -
T1857 G1143 X063 check - A0571 58.88 0/0/2/0/0 0/0/0 detached 0 -
T1858 G1143 X063 check - A0572 58.91 0/0/2/0/0 0/0/0 detached 0 -
T1859 G1143 X063 check B1383 A0512 59.09 0/0/1/0/18 0/0/0 diff 0 -
T1860 G1143 X063 check - A0573 58.92 0/0/1/0/0 0/0/0 detached 0 -
T1861 G1143 X063 check - A0574 61.86 0/0/1/0/18 0/0/0 detached 0 -
T1862 G1143 X063 check - A0575 61.87 0/0/1/0/18 0/0/0 detached 0 -
T1863 G1143 P16 check+op B1025 A0916 374.89 0/0/0/0/19 0/0/0 = 0 M
T1864 G1143 P18 check B1086 A0262 55.71 0/0/0/0/19 0/0/0 = 0 M
T1865 G1143 P19 check B1092 A0268 61.55 0/0/0/0/1 0/0/0 = 0 M
T1866 G1143 P20 check B1109 A0275 56.33 0/0/0/0/1 0/0/0 = 0 M
T1867 G1143 P21 check B1113 A0279 56.31 0/0/0/0/1 0/0/0 = 0 M
T1868 G1143 P22 check B1117 A0283 55.76 0/0/0/0/24 0/0/0 = 0 M
T1869 G1143 P23 check B0788 A0755 373.22 1/0/1/0/19 0/0/0 diff 0 -
T1870 G1143 P24 check B0787 A0754 373.25 0/0/0/0/19 0/0/0 = 0 M
T1871 G1143 P25 check B1135 A0293 55.70 0/0/0/0/19 0/0/0 = 0 M
T1872 G1143 P26 check B1141 A0299 55.71 0/0/0/0/19 0/0/0 = 0 M
T1873 G1143 P27 check B1104 A0272 56.41 2/0/1/0/1 0/0/0 diff 0 -
T1874 G1143 P28 check B0920 A0194 60.97 0/0/0/0/2 0/0/0 = 0 M
T1875 G1143 P29 check B0922 A0196 55.77 0/0/0/0/1 0/0/0 = 0 M
T1876 G1143 P30 check+op B0993 A0216 56.33 0/0/0/0/19 0/0/0 = 0 M
T1877 G1143 P31 check B1231 A0375 57.27 0/0/0/0/1 0/0/0 = 0 M
T1878 G1143 P32 check B1272 A0412 55.71 0/0/0/0/19 0/0/0 = 0 M
T1879 G1143 P33 check B1253 A0393 61.55 0/0/0/0/1 0/0/0 = 0 C
T1880 G1143 P34 check B1325 A0458 55.71 0/0/0/0/19 0/0/0 = 0 M
T1881 G1143 P35 check B1327 A0460 55.71 0/0/0/0/19 0/0/0 = 0 M
T1882 G1143 P36 check B0921 A0195 56.40 0/0/0/0/1 0/0/0 = 0 M
T1883 G1143 P17 check B0844 A0799 94.46 0/0/0/0/0 0/0/0 diff 0 -
T1884 G1143 P17 check B0846 A0801 92.62 0/0/0/0/0 0/0/0 = 0 M
T1885 G1143 P17 check B0767 A0734 94.38 0/0/0/0/0 0/0/0 = 0 M
T1886 G1143 P17 check B1059 A0927 89.03 0/0/0/0/20 0/0/0 missing 0 -
T1887 G1143 P17 check+op - A0891 389.39 0/0/0/0/21 0/0/0 detached 0 -
T1888 G1143 P17 check B0869 A0811 98.62 0/0/0/0/1 0/0/0 = 0 M
T1889 G1143 P17 check B1076 A0756 373.37 31/25/1/0/19 0/0/0 diff 0 -
T1890 G1143 P17 check+op B1078 A0929 373.41 0/0/0/0/19 0/0/0 = 0 M
T1891 G1143 P17 check B1080 A0931 92.51 0/0/0/0/0 0/0/0 missing 0 -
T1892 G1143 P17 check B0871 A0813 98.63 0/0/0/0/1 0/0/0 = 0 M
T1893 G1143 P17 check B0875 A0816 98.60 0/0/0/0/1 0/0/0 = 0 M
T1894 G1143 P17 check B1095 A0937 92.56 0/0/0/0/0 0/0/0 = 0 M
T1895 G1143 P17 check B0886 A0825 369.84 6/6/0/0/19 0/0/0 diff 0 -
T1896 G1143 P17 check B0785 A0752 84.76 2/0/0/0/2 0/0/0 missing 0 -
T1897 G1143 P17 check B1105 A0944 369.28 7/0/0/0/19 0/0/0 missing 0 -
T1898 G1143 P17 check B0889 A0827 378.70 0/0/0/0/19 0/0/0 = 0 M
T1899 G1143 P17 check B0890 A0828 368.13 9/0/1/0/19 0/0/0 missing 0 -
T1900 G1143 P17 check B0891 A0732 368.53 0/0/0/0/19 0/0/0 +12/-17 12 -+name
T1901 G1143 P17 check B0892 A0829 369.83 0/0/0/0/22 0/0/0 missing 0 M
T1902 G1143 P17 check B0789 A0756 373.26 10/0/0/0/19 0/0/0 missing 0 -
T1903 G1143 P17 check B0790 A0757 373.28 0/0/0/0/19 0/0/0 diff 0 M
T1904 G1143 P17 check B0897 A0833 90.69 0/0/0/0/0 0/0/0 missing 1 M
T1905 G1143 P17 check B1009 A0904 368.26 0/0/0/0/19 0/0/0 = 0 M
T1906 G1143 P17 check B0915 A0851 90.77 0/0/0/0/0 0/0/0 = 0 M
T1907 G1143 P17 check B1099 A0940 374.70 0/0/0/0/20 0/0/0 = 0 M
T1908 G1143 P17 check B0924 A0854 96.93 23/0/0/0/0 0/0/0 missing 0 -
T1909 G1143 P17 check B0925 A0855 96.89 0/0/0/0/0 0/0/0 = 0 M
T1910 G1143 P17 check B0926 A0856 90.85 25/0/3/0/0 0/0/0 diff 0 -
T1911 G1143 P17 check - A0974 91.06 40/40/0/0/0 0/0/0 detached 0 -
T1912 G1143 P17 check B0927 A0857 91.06 0/0/0/0/0 0/0/0 = 0 M
T1913 G1143 P17 check B0928 A0858 94.58 0/0/0/0/0 0/0/0 diff 0 M
T1914 G1143 P17 check B0929 A0859 93.82 0/0/0/0/0 0/0/0 = 0 M
T1915 G1143 P17 check B0930 A0860 93.55 0/0/0/0/0 0/0/0 diff 0 M
T1916 G1143 P17 check B0931 A0861 93.66 0/0/0/0/0 0/0/0 diff 0 M
T1917 G1143 P17 check B0932 A0862 94.02 0/0/0/0/0 0/0/0 = 0 M
T1918 G1143 P17 check B0933 A0863 93.59 2/0/1/0/0 0/0/0 missing 0 -
T1919 G1143 P17 check B0934 A0864 93.67 0/0/0/0/0 0/0/0 diff 0 M
T1920 G1143 P17 check B0935 A0865 93.29 13/0/1/0/0 0/0/0 +0/-14 0 -+name
T1921 G1143 P17 check B0936 A0866 99.43 78/0/8/0/1 0/0/0 missing 0 -
T1922 G1143 P17 check B0937 A0867 93.48 0/0/0/0/0 0/0/0 diff 0 M
T1923 G1143 P17 check B0938 A0868 94.01 0/0/0/0/0 0/0/0 = 0 M
T1924 G1143 P17 check B0939 A0869 93.58 0/0/0/0/0 0/0/0 diff 0 M
T1925 G1143 P17 check B0940 A0870 93.86 0/0/0/0/0 0/0/0 = 0 M
T1926 G1143 P17 check B0941 A0871 93.94 0/0/0/0/0 0/0/0 = 0 M
T1927 G1143 P17 check B0942 A0872 93.75 0/0/0/0/0 0/0/0 = 0 M
T1928 G1143 P17 check B0943 A0873 378.53 0/0/0/0/19 0/0/0 = 0 M
T1929 G1143 P17 check B0944 A0874 384.93 0/0/0/0/20 0/0/0 = 0 M
T1930 G1143 P17 check B0945 A0875 94.24 0/0/0/0/0 0/0/0 = 0 M
T1931 G1143 P17 check B0946 A0876 377.74 0/0/0/0/19 0/0/0 diff 0 M
T1932 G1143 P17 check B0809 A0775 94.12 0/0/0/0/0 0/0/0 = 0 M
T1933 G1143 P17 check B1200 A0953 378.62 0/0/0/0/19 0/0/0 = 0 M
T1934 G1143 P17 check B0947 A0877 378.60 0/0/0/0/19 0/0/0 = 0 M
T1935 G1143 P17 check - A0975 93.27 0/0/0/0/0 0/0/0 detached 0 -
T1936 G1143 P17 check B0948 A0878 94.26 0/0/0/0/0 0/0/0 = 0 M
T1937 G1143 P17 check B0949 A0879 93.66 1/0/0/0/0 0/0/0 missing 0 -
T1938 G1143 P17 check B0950 A0880 93.70 0/0/0/0/0 0/0/0 = 0 M
T1939 G1143 P17 check B0951 A0881 93.72 0/0/0/0/0 0/0/0 diff 0 M
T1940 G1143 P17 check B0952 A0882 98.63 0/0/0/0/1 0/0/0 = 0 M
T1941 G1143 P17 check B0953 A0883 98.66 0/0/0/0/1 0/0/0 = 0 M
T1942 G1143 P17 check B0954 A0884 94.01 0/0/0/0/0 0/0/0 = 0 M
T1943 G1143 P17 check B0955 A0885 93.69 0/0/0/0/0 0/0/0 = 0 M
T1944 G1143 P17 check - A0976 93.45 0/0/0/0/0 0/0/0 detached 0 M
T1945 G1143 P17 check B0956 A0886 94.46 0/0/0/0/0 0/0/0 = 0 O
T1946 G1143 P17 check B0957 A0887 94.11 0/0/0/0/0 0/0/0 = 0 M
T1947 G1143 P17 check B0958 A0888 93.96 0/0/1/0/0 0/0/0 missing 0 -
T1948 G1143 P17 check B1204 A0954 368.25 7/0/1/0/19 0/0/0 missing 0 -
T1949 G1143 P17 check B0987 A0889 404.59 106/0/66/0/25 0/0/0 missing 0 -
T1950 G1143 P17 check B0985 A0890 391.74 0/0/0/0/22 0/0/0 diff 0 M
T1951 G1143 P17 check B0986 A0891 389.37 124/80/72/18/23 0/0/0 diff 0 -
T1952 G1143 P17 check B0988 A0892 371.01 0/0/0/0/19 0/0/0 = 0 M
T1953 G1143 P17 check B0826 A0788 350.94 2/0/0/0/1 0/0/0 diff 0 -
T1954 G1143 P17 check B0989 A0893 351.02 0/0/0/0/1 0/0/0 missing 4 -
T1955 G1143 P17 check B0827 A0789 86.79 0/0/0/0/0 0/0/0 = 0 M
T1956 G1143 P17 check - A0977 369.50 0/0/0/0/19 0/0/0 detached 0 -
T1957 G1143 P17 check B1234 A0956 369.38 0/0/0/0/20 0/0/0 missing 4 M
T1958 G1143 P17 check B1000 A0903 379.32 0/0/0/0/19 0/0/0 = 0 M
T1959 G1143 P17 check B0961 A0197 105.34 168/0/161/0/29 0/0/0 missing 0 -
T1960 G1143 P17 check B1010 A0905 368.13 0/0/0/0/20 0/0/0 = 0 M
T1961 G1143 P17 check B1012 A0907 91.57 0/0/0/0/0 0/0/0 diff 0 M
T1962 G1143 P17 check B1013 A0908 97.86 0/0/0/0/1 0/0/0 = 0 M
T1963 G1143 P17 check B1286 A0958 368.20 0/0/0/0/20 0/0/0 = 0 M
T1964 G1143 P17 check B0764 A0733 83.08 0/0/0/0/19 0/0/0 missing 0 -
T1965 G1143 P17 check B0812 A0752 84.65 3/0/1/0/0 0/0/0 missing 0 -
T1966 G1143 P17 check B1028 A0918 369.20 8/0/0/0/19 0/0/0 missing 0 -
T1967 G1143 P17 check B1388 A0510 53.10 4/0/3/0/1 0/0/0 missing 0 -
T1968 G1143 P17 check B1098 A0939 83.70 0/0/0/0/19 0/0/0 = 0 M
T1969 G1143 P17 check+op B1310 A0960 369.29 0/0/0/0/20 0/0/0 = 0 M
T1970 G1143 P17 check B1314 A0961 367.87 0/0/0/0/20 0/0/0 missing 0 M
T1971 G1143 P17 check B1315 A0962 83.96 0/0/0/0/19 0/0/0 = 0 M
T1972 G1143 P17 check B1032 A0921 94.80 0/0/0/0/0 0/0/0 diff 0 M
T1973 G1143 P17 check B1037 A0923 94.82 0/0/0/0/0 0/0/0 diff 0 M
T1974 G1144 X014 check B1420 A0978 36.45 0/0/0/0/0 0/0/0 = 0 ?
T1975 G1145 X018 admin ? - - - - unborn ? ?
T1976 G1146 X018 admin ? - - - - unborn ? ?
T1977 G1147 X032 check B1421 A0979 728.39 21/0/11/0/14 0/0/0 = 0 ?
T1978 G1148 X033 check B1422 A0980 10.05 0/0/0/0/3 0/0/0 = 0 ?
T1979 G1149 X040 check B1423 A0981 12.95 3/0/0/0/7 0/0/0 = 0 ?
T1980 G1150 X043 check B1424 A0982 140.80 0/0/0/0/0 0/0/0 = 0 ?
T1981 G1151 X063 check B1425 A0983 96.96 0/0/2/0/18 0/0/0 = 0 M
T1982 G1151 X063 check B1426 A0984 61.73 0/0/0/0/0 0/0/0 = 0 M
T1983 G1152 X063 check - A0985 98.03 0/0/2/0/0 0/0/0 detached 0 -
T1984 G1152 X063 check - A0986 62.18 0/0/2/0/0 0/0/0 detached 0 -
T1985 G1152 X063 check - A0987 61.74 0/0/1/0/0 0/0/0 detached 1 -
T1986 G1153 P17 admin - A0152 - - - detached 0 ?
T1987 G1153 X063 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T1988 G1154 P17 admin - A0142 - - - detached 0 ?
T1989 G1154 X063 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T1990 G1155 P17 admin - A0144 - - - detached 0 ?
T1991 G1155 X063 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T1992 G1156 P17 admin - A0145 - - - detached 0 ?
T1993 G1156 X063 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T1994 G1157 P17 admin - A0147 - - - detached 0 ?
T1995 G1157 X063 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
T1996 G1158 P17 admin - A0152 - - - detached 0 ?
T1997 G1158 X063 check+extra - A0152 1.31 0/0/0/0/0 0/0/0 detached 0 ?
T1998 G1159 P17 admin - A0142 - - - detached 0 ?
T1999 G1159 X063 check+extra - A0142 9.66 0/0/0/0/0 0/0/0 detached 0 ?
T2000 G1160 P17 admin - A0144 - - - detached 0 ?
T2001 G1160 X063 check+extra - A0144 0.09 0/0/0/0/0 0/0/0 detached 0 ?
T2002 G1161 P17 admin - A0145 - - - detached 0 ?
T2003 G1161 X063 check+extra - A0145 0.54 0/0/0/0/0 0/0/0 detached 0 ?
T2004 G1162 P17 admin - A0147 - - - detached 0 ?
T2005 G1162 X063 check+extra - A0147 0.08 0/0/0/0/0 0/0/0 detached 0 ?
```

</details>
