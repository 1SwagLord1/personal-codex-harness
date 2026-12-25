# Second local Stack comparison

**Decision, 25 December 2026.** The parallel run reached the frozen local
endpoint 42.7% sooner at 107.9% of the sequential token count. A subsequent
fault exposed lost test coverage in both sets. Both owners repaired it.
The shared correction period prevents a reliable end-to-end cost comparison.
Keep Stack experimental. Only the corrected sequential set went to GitHub,
as three separately reviewable changes. Integration requires a new decision.

## Starting conditions

Both runs used [0.8.0](operating-0.8.md) on
`dbb0d1954a5580f48d14add367a814e49b218df7`, excluding PR #21.
The [first batch](stack-results.md) ran parallel first. Here the sequential
run went first. One coordinator manually admitted native CLI sessions.
Each arm had three owners, three independent reviewers and one combined
reviewer. Each started with fresh history and the same task-specific brief
in both arms. Owners kept responsibility for corrections. No implementation
or review findings crossed arms during the comparison.

- CLI 0.180.0 used `gpt-6.3-astra`, low, fast and a 256,000-token context
  for every participant. The coordinator used the existing outer session.
  The figures below count native input and output, including cached input
  once. They do not measure billed cost or prove backend routing.
- The initial machine had 14 logical CPUs, 24 GiB RAM and 27 GiB free disk.
  The trial reserved 15 GiB of disk. Each arm allowed 18 minutes, 180 seconds
  per turn, 2.5 million role tokens and 8 million including coordination.
  Reported weekly use was 93% at freeze. Model launches stopped at the
  predeclared 96% threshold. This is a shared account observation.
- Each task had a separate Git clone, branch, temporary home and scratch
  path. A probe confirmed scratch writes and denied sibling reads, sibling
  writes and network connections. Restricted commands saw a minimal
  environment. The trusted clients shared the native account and index.
  The same 17 entries and shared references were available locally.
  External tools, plugins, memory retrieval and nested delegation were
  disabled for trial sessions. Normal account and host caching remained.
- The controller held the briefs, control inputs and receipts outside the
  trial checkouts. On the clean base, 15 of 22 reserved checks reproduced
  defects. Seven valid alternatives passed. Local project checks passed
  with one optional macOS Node probe skipped in both timed runs.
  Three concurrent CLI participants were observed. No platform maximum
  was inferred from the configured defaults.

## Three independent outcomes

| Scope | Failing controls at base | Required consumer behavior |
|---|---:|---|
| CodeGraph | 5 of 7 | After a failed switch restores the old link, the next daily record and passive status identify both versions and the need to reconcile. Preserve a bundle or receipt, including dangling links. Ordinary pending, deferral and successful promotion still work. |
| Policy installer | 4 of 7 | Refuse linked backups on replacement and recheck overrides, directories and links after the fetch. Preserve the destination, neighbors and staging cleanup. First install, backup and no-op remain distinct. |
| Inactive NMT preparation | 6 of 8 | Reject outputs inside the pinned input before writing. Test actual release ancestry, aliases and case variations. Allow disjoint sibling and ancestor layouts and identical repeat preparation. |

Each owner exercised the real entry point or project test module against
disposable data. A clean scoped commit marked readiness for review.
Independent verdicts and reserved controls had to agree on that revision.
The coordinator composed all three patches in task order, then ran project
checks and the reserved cases alongside a new independent compatibility
review. This defined the timed endpoint. No PRs were opened during either
window. Neither run required a user intervention, exceeded its scope or
left a merge conflict. Both passed 22/22 controls and all four reviews.

## Timing and cost

Seconds run from the first owner launch to the last joint result. Review
wait starts at the scoped commit and includes checks and dispatch before
the reviewer starts. It excludes author time. Each pair below gives
sequential then parallel seconds. The waits overlap in the parallel run.

| Task | Owner | Wait for review | Review | Task elapsed |
|---|---:|---:|---:|---:|
| CodeGraph | 41.98 / 33.15 | 2.35 / 9.86 | 23.81 / 26.44 | 68.31 / 69.65 |
| Installer | 36.38 / 31.64 | 4.12 / 6.29 | 18.02 / 20.49 | 58.74 / 58.61 |
| NMT | 27.45 / 29.95 | 1.07 / 4.46 | 16.62 / 17.23 | 45.33 / 51.83 |
| Joint | — | 0.22 / 0.23 | 35.40 / 32.97 | 35.78 / 33.36 |

| Frozen window | Sequential | Parallel |
|---|---:|---:|
| Wall seconds | 219.12 | 125.55 |
| Owner tokens | 324,387 | 254,070 |
| Reviewer tokens including joint review | 312,530 | 334,276 |
| Coordinator counter delta | 1,801,158 | 2,042,680 |
| Total tokens | 2,438,075 | 2,631,026 |
| Cached input included above | 2,362,687 | 2,554,494 |

The controller sampled the latest cumulative counter before launch and
after completion. The next reported outer turn fell outside each window.
Including that turn in both would give 107.3%. Charging it only to parallel
would give 117.2%. The measured windows met the 15% time and 125% token
thresholds. A single pair, a long cached coordinator context, differing
skill selection and run order limit generalization.

Two writers started together. At about 38 seconds the third task started
alongside the first review. The second review joined at 43 seconds.
The two reviews overlapped for about 15 seconds. Summed task review wait
rose from 7.54 to 20.61 seconds. The last individual review ended at
89.8 seconds. Combined checks finished at 108.0 seconds and combined review
at 125.6. The final review determined the finish. Keep two writers at
most on this workload and give free slots to reviews and repairs. No repair
was needed inside the timed windows, so priority under contention remains
untested.

## A shared miss after the endpoint

Both installer suites had replaced the tracked policy with synthetic bytes.
The isolation brief had not clearly identified the repository file as a
permitted input. A disposable checkout with a wrong heading failed the old
first-install test and passed both replacements. This lost an existing
signal even though the installer behavior was correct. It also escaped both
combined reviews. Direct reading of the review skill was visible in the
parallel installer review. Availability alone cannot establish skill use.

The original installer owners resumed their own threads with the same
clarification. The candidate tests again read the tracked source through
the offline CLI double. Valid input passed and the broken heading failed
for the intended reason. Each corrected suite exposed all four defects on
the old installer. Fresh reviewers passed both corrections.

| Later correction | Sequential set | Parallel set |
|---|---:|---:|
| Owner seconds | 15.94 | 16.70 |
| Wait after corrected commit | 4.54 | 4.61 |
| Independent review seconds | 26.52 | 30.51 |
| Additional owner and reviewer tokens | 123,329 | 136,763 |
| Total role tokens including corrections | 760,246 | 725,109 |

Resume retained the original checkout. The coordinator checked that
location, verified the test-only delta and reproduced it on a separate
commit. The shared follow-up overlapped across sets. Discovery, coordination
and new joint checks cannot be assigned cleanly to comparable runs.
Full-cycle time and total-token thresholds remain **undetermined**.
The corrected combinations both passed all 22 controls and the local suite.
The optional sandbox probe also passed separately on the proposed CodeGraph
change using the receipt-checked standalone Node. No software was updated
for the probe.

| Proposed change | Head |
|---|---|
| #26 CodeGraph | `f9f19932ce4d915eab6543fbcd37537014b44730` |
| #27 Installer | `c91fe124ecdc5b0f6f7591eace2e61a4ffbfc94b` |
| #28 NMT | `3266c92fe7d61811755c7c6dd06b897e5b0984e1` |

The proposed combined tree was `65537f3bb68a042dce2ac95bfe754fc816f7fc8d`.
The parallel control tree was `281b533216e7df58c084a09be99870e1741c08d0`.
CI, acceptance, merge and deployment are separate from the local timing.

## A focused review technique

The existing review skill asks about changed acceptance tests. The verify
skill already suggests fault injection. When a patch replaces a fixture or
simplifies an assertion, combine the two checks. Identify an effect the old
test could distinguish. Run both test versions against a valid consumer
and the same narrow fault. Investigate any loss of rejection at the original
assertion. Confirm that an equivalent rewrite still works.

Two further offline exercises used unchanged project consumers with
deliberate faults in disposable copies. One made the role installer report
no publication after a partial move. Another made an inactive prepared pack
allow implicit invocation. In each exercise the original assertion and an
equivalent rewrite rejected the fault. A label-only or file-existence check
passed it. All six valid combinations passed. Ordinary passing tests alone
distinguished neither weakened assertion. These are synthetic controls,
with no evidence that longer skill text would change model behavior.
Retain the exercise for focused review and clarify permitted inputs in the
brief. No plugin or global instruction change is justified by this pair.
