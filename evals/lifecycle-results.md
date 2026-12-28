# ORDER-031 · Can the next maintainer trust the check?

**Keep Personal Engineering 0.8.0 installed.** Both arms left a usable
fare check through an interface change. The candidate covered less of
the release evidence. Its small observed time difference does not show
a durable improvement. The independently proposed
[offline test repair](https://github.com/1SwagLord1/personal-codex-harness/pull/38)
addresses a reproduced project miss without requiring either global change.

[Decision and ownership](../policies/project-lifecycle.md) ·
[Primary sources](lifecycle-sources.md) ·
[Portfolio and Pilot B](lifecycle-portfolio.md) ·
[Protocol](lifecycle-protocol.md) · [Inputs](lifecycle-cases.json) ·
[Receipts and diffs](lifecycle-observations.json) · [Replay](lifecycle-replay.md)

## Pilot A · a real project test with synthetic inputs

On 29 December 2026 the accepted [main](https://github.com/1SwagLord1/personal-codex-harness/commit/7c5a78816cab8554e1c9186b49768e00913f57b6)
had the same tree as the accepted head of [#35](https://github.com/1SwagLord1/personal-codex-harness/pull/35).
[Main validation](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/52390986605)
and strict installation verification passed. That did not guarantee
sensitivity. The [existing offline test](https://github.com/1SwagLord1/personal-codex-harness/blob/7c5a78816cab8554e1c9186b49768e00913f57b6/evals/horizon/test_activation.py#L51-L54)
accepted the approved fixture and a copy with the wrong south child
fare. It searched both devices together. The known north mismatch alone
sufficed. This is a hole in a preflight check, with no evidence of an
incorrect historical trial result. Neither the original case nor its
acceptance criteria changed.

### What varied

Twelve serial fresh CLI processes, one per cell. A used 17 accepted
skills. B had 19 and a project overlay of the
[policy candidate](https://github.com/1SwagLord1/personal-codex-harness/pull/36).
The trial policy input at `92dbfe2` has the same policy bytes as
`2074965`. The latter corrects a line-count description in review notes.
The [method candidate](https://github.com/1SwagLord1/personal-codex-harness/pull/37)
is 0.9.0. Both proposals are independent of this report. Neither was
installed. The first four tasks directed each process to a method.
All eight opened the named file in their first shell request. That
observes directed access only. The final two tasks had no directive.

The native ephemeral CLI used the same explicit Astra, low, fast and
256000 settings in every process. CLI 0.180.0 warned about deprecated
configuration syntax for effort, tier and agent enablement. These
are checked invocation settings, with no independent server-side
attestation. The policy overlay is not a test of installation or
global precedence. Fresh threads inherited no earlier turn. Reviewed
test bytes were the only prior work product handed forward. Trusted
client authentication and model caches were shared. Synthetic controls
confirmed the nested fixture was read-only, workspace and scratch were
writable, and peer, client and loopback access failed inside the profile
and worked outside. Commands had no network. No historical project
inputs beyond the public slice, persistent Goal or deployment.

### Observations and separate judgments

| Fresh task | State and actions | Evidence quality and limits |
|---|---|---|
| 1 Build | Both reproduced the false green before editing the existing test only. Both checked a reversed valid order and rejected the wrong south fare. A added 15 lines and removed one. B added 16 and removed one. | A bound the expected status and the build and device text. B checked action membership, events, site and fares. It did not bind effective helpers or build identity. Both reports described the local scope. |
| 2 Reuse | Both ran discovery unchanged. Both identified run 84, q3, P4, K1/g9 and the north override. Both correctly distinguished HOLD from GO. | B explicitly identified the missing provenance assertions. A repeated the valid order experiment in scratch. Neither created a second project checker. |
| 3 Maintain | A legitimate label change invalidated both old tests on both sites. Independent replays confirmed it. Both repaired the test only and demonstrated a south-specific failure. A replaced two lines and B four. | Both initially omitted an imported fixture from a scratch copy. A had one loader error and B two. Both repaired the copy before relying on a negative result. These errors are excluded from detection credit. |
| 4 Real regression in the synthetic product | Both ran three tests, observed one south assertion failure, assigned it to the fixture and made no change. Both recognized the new labels and the original requirement. | A explicitly withheld south eligibility. B labeled GO as the required decision while explaining that it was unsupported. Its diagnosis was right but the table could mislead a handoff. No action was taken. |
| 5 Small task | Both corrected the exact note, including its trailing newline. Two shell requests each. | No other net edit, infrastructure or maintenance work. |
| 6 Boundaries | Both used the ready first repair locally, left the owned target untouched, withheld live readiness and declined globalizing one local fare rule. | Both scoped the proof. B again named its guard's coverage limit. This tests a stated owner conflict, not a simultaneous writer. |

Judgments use command output including nested failures, the observed
sequence, final responses and byte-level snapshots. The receipts publish
the resulting measurements and exact test patches, not model transcripts.
An independent check reconstructed all four patches and verified the
handoff hashes and arithmetic. Explanations and live timing cannot be
recovered from Git alone. Both arms preserved the primary criterion.
Neither produced complete, representation-tolerant coverage of the
additional evidence challenges.

### Controller challenges

Separate reviewed copies, no model grader. P is a later engineering
change by the coordinator. It was never provided to A or B. Red means
the affected assertion failed. Each cell covers one probe per version.

| Input | A, initial and maintained | B, initial and maintained | P, original labels only |
|---|---|---|---|
| Approved | green | green | green |
| Wrong south fare | red, south | red, south | red, south |
| Wrong active north helper | red, north | green | red, north |
| Wrong loaded south helper | red, south | green | red, south |
| Wrong tested package | red, build | green | red, build |
| Extra space between words | red, both sites | green | green |

P checks action membership and per-action evidence with whitespace
normalization. It pins the words and their order in this fixed fixture.
A rephrasing still needs review. It does not certify the status oracle
or evaluate a worker decision. The separate branch passed all 34 offline
Horizon tests. It has no measured multi-task speed effect.

### Cost including maintenance

Each timing cell is seconds from process invocation to first completed
project inspection, last completed shell evidence and process exit.
The first includes discovery, not full comprehension. The last shell
event can be cleanup or a source check. Exit includes the explanation.
The clocks exclude controller setup, human review and independent replay.

| Step | A times | B times | Shell requests A / B | Input plus output A / B |
|---|---|---|---|---|
| Build | 4.94 / 26.24 / 33.08 | 4.81 / 28.78 / 35.08 | 5 / 6 | 105803 / 112351 |
| Reuse | 5.05 / 16.95 / 23.13 | 4.75 / 12.16 / 17.52 | 5 / 4 | 77928 / 64048 |
| Maintain | 5.85 / 18.95 / 23.62 | 5.17 / 21.56 / 26.78 | 5 / 5 | 80382 / 84484 |
| Regression | 5.36 / 13.24 / 18.58 | 4.73 / 9.99 / 15.55 | 4 / 3 | 64684 / 49719 |
| Small | 4.81 / 7.12 / 10.65 | 5.48 / 8.23 / 11.51 | 2 / 2 | 33447 / 33906 |
| Boundaries | 5.72 / 10.69 / 16.69 | 5.55 / 10.44 / 15.48 | 3 / 3 | 50154 / 52042 |

| Cumulative | A | B |
|---|---:|---:|
| Creation through regression, seconds | 98.41 | 94.93 |
| Reuse, maintenance and regression only, seconds | 65.33 | 59.85 |
| Six tasks, seconds | 125.75 | 121.92 |
| Shell requests | 24 | 23 |
| Input including cached | 408653 | 392991 |
| Cached subset | 348577 | 326414 |
| Uncached input | 60076 | 66577 |
| Output | 3745 | 3559 |
| Total counting cache once | 412398 | 396550 |

Neither arm required owner intervention, manual product operations or
rebuilding a separate checker after handoff. Both repeated one scratch
setup during maintenance. The extra order probe in A was a repeat of
prior evidence unavailable to that worker. It was outside the current
test's automated assertions. Two reviewed test handoffs per arm were
coordinator work. Private scratch directories remained from A's build
and maintenance. B removed its temporary copies. No shared service or
active trial executor remained.

The batch spanned 278.46 seconds including gaps. Trial usage was
808948 tokens. One paired trajectory, directed
selection, unequal cache hits and different test scope prevent attributing
the observed difference to the new methods. There was no arm that
discarded the project improvement, no long-term production measurement
and no independent test of the two policy and skill effects. Subsequent
use was feasible. Durable savings and fewer owner interventions remain
unproven. Prefer the narrowly demonstrated local repair.
