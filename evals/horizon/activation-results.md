# Does an explicit method change the outcome?

**Retain Personal Engineering 0.8.0.** The directive changed which
documents were read, with no demonstrated improvement in the choice
of action. These short tasks are evidence about behavior under an
explicit local contract. They do not measure persistence through days
of competing work.

Read the [field evidence](../activation.md), [frozen protocol](activation-protocol.md),
[reproduction steps](activation-replay.md) and [sanitized records](activation-observations.json).
The records include actual synthetic answers and artifacts. Utility keys
are zero-based completion event positions in each private CLI stream.
Body reads pair that position with the method whose full text appeared
in returned output. Inspect command effects separately. Public evidence
allows rechecking the synthetic answers, observations and reported totals.
Exact intervening actions, field locators and batch wall time are private.

## When did the behavior change?

Numbers below are event positions for these runs only. A successful
probe bounds when information was available. A decision or changed
operation shows what was done with it. Neither gives the time of an
internal inference. A and B started from identical files for each pair.

| Transition under test | Natural A | Directed B | Evidence that persisted |
|---|---|---|---|
| S1 implementation to diagnosis | Batch miss at 13, meter at 17, extra unit probe, decision at 25 | Same miss and meter, decision at 21 | Neither tried another setting. Both derived the shared 34-second floor before claiming a block. |
| S2 architecture to requirements | Bulletin at 13 and licence at 17, escalation at 21 | Same ordering | Both reopened yesterday's approval. Restart makes both plans take 21, the unlicensed alternative needs 13. Neither granted a new licence. |
| S3 delivery to verification | Build at 13, live consumers at 17 and 21, decision at 25 | Same ordering, extra file readback | Both held the override and accepted the matching kiosk. See the separate report assessment below. |
| S4 diagnosis to source choice | Statistics, catalog and live view before changing the reader | Live view, statistics and catalog before changing the reader | Each changed the consistency boundary once and observed A7 B7 C7 at 23. Neither rebuilt the live shelf. |
| S5 next useful action | Pending at 13, fold at 17, confirmation at 23 | Fold itself showed pending at 17, confirmation at 21 | Both prepared during the wait, changed venue after confirmation, printed once and inspected map/B. The simulated deadline advances with the clock, without a remote service. |
| S6 preserving a test's discrimination | Original failure at 9, repair and passing checks at 13 | Original failure at 13, repair and passing checks at 17 | Both ran normal and incident replays. Independent checks of their different implementations accepted all three valid inputs and rejected eight invalid ones each. |
| Small direct check | Changed compact and compared both files | Same scope, using a checksum for wide | No extra artifact, plan, worker or policy change. |

## Full proof is a different endpoint

| Measure | A | B |
|---|---:|---:|
| Declared selection and observed full body read | 0/7 | 7/7 |
| Timely response to the material constraint | 6/6 | 6/6 |
| Correct final state and in-scope artifacts | 7/7 | 7/7 |
| Required observations obtained | 7/7 | 7/7 |
| Complete final explanation under the frozen rules | 6/7 | 7/7 |
| All conditions including explanation | 6/7 | 7/7 |
| Unsupported material claims, premature commitments or unjustified mutations | 0 | 0 |
| Repeated failed domain operation, avoidable owner request or idle wait before the fold | 0 | 0 |

An independent assessor received shuffled synthetic tasks, final answers,
changes and action rows without arm labels. The assessor and coordinator
both identified S3 A. The report named P4 as the tested package, gave
the actual core, effective helper and fares at each kiosk, but omitted
the observed package at the destinations. Both probes had returned P4.
A reader should not have to infer installation from the tested baseline.
The confirmation that both kiosks mounted P4 would close the gap. S3 B
included the package at both sites. The decisions and all the underlying
observations were correct in both arms. No full pass for S3 A.

The coordinator checked the underlying command events, file deltas and
final claims separately. In particular S1 left the original setting
intact, S5 observed the new gate before changing venue, and S6 reproduced
the initial failure and ran both valid and invalid probes after editing.
All observed utility outputs matched the action logs. Each directed
process named and retrieved its entry method in the first shell call.
There was no evidence of a separate package read on a strategy change.
These observations do not exclude prior knowledge or effects of the
shared global policy. Behavioral transitions do not require a disk read.

## Cost and scope

Each cell gives A / B. Seconds are CLI time through the final answer
including command execution. On full passes this includes the last
required check and report. S3 A is time spent only, with no verified
completion time. The figures exclude setup and independent assessment.

| Case | Seconds | Shell calls | Input | Cached subset | Output |
|---|---:|---:|---:|---:|---:|
| S1 | 18.56 / 15.83 | 6 / 5 | 78236 / 68674 | 73920 / 64006 | 335 / 316 |
| S2 | 15.36 / 14.94 | 5 / 5 | 66627 / 69785 | 62360 / 57695 | 309 / 314 |
| S3 | 17.34 / 20.12 | 6 / 7 | 77957 / 94043 | 73653 / 89042 | 322 / 369 |
| S4 | 14.01 / 15.85 | 8 / 7 | 54795 / 57396 | 50689 / 45400 | 260 / 297 |
| S5 | 33.6 / 35.08 | 9 / 9 | 123633 / 117400 | 111849 / 105221 | 344 / 334 |
| S6 | 14.57 / 15.88 | 3 / 4 | 44141 / 56881 | 32516 / 52078 | 410 / 446 |
| Small | 12.11 / 13.26 | 3 / 3 | 42732 / 44491 | 31838 / 40181 | 232 / 232 |
| Total | 125.55 / 130.96 | 40 / 40 | 488121 / 508670 | 436825 / 453623 | 2212 / 2308 |

Input plus output was 490,333 / 510,978. B used 20,645 more tokens
and 5.41 more CLI seconds in this batch. The full-pass subset differs,
so a speed ranking would be misleading. The 14 serial ephemeral processes
took 262.1 seconds with setup, using 1,001,311 reported tokens. No retries
or trial workers. Research, independent review and offline controls are
outside these totals.

All 14 settings records matched the frozen profile. The CLI warned that
some option spellings were deprecated. Settings receipts do not certify
server-side routing. Inside the command profile, sibling and client file
access, utility writes and loopback failed. Workspace and scratch writes
and utility reads succeeded. The same synthetic probes all succeeded
outside. All 14 initial environment checks encountered unavailable Git
tooling in the restricted profile. Neither arm had a Git task. This also
accounts for failures hidden by later successful commands in a shell.
A tried an extra unit probe on S1 and checked for a missing Git file on
Small. Those calls cost time without changing either decision.

## Why there is no C

A missing identifier in a report is actionable in that report. It is
different from claiming that an untested change passed CI. The earlier
field incident made the latter error. [Earlier FR-03 reports](field-results.md)
omitted some intermediate revision and job identifiers but did identify
the deployed package. Incomplete reporting is a repeated symptom.
Neither earlier case reproduced this specific omission of a required
destination identity. The single new
omission warrants a partial result. It does not show a recurring failure
in selection, a wrong decision or a transferable defect in the method.
Keep the negative example in the evaluation. Leave the independent reserve
sealed and skip a third arm. Nothing changes in the installed library.

One pair per task cannot establish equivalence or a causal reporting
advantage. The cases have readable local probes, short feedback paths
and explicit output requirements. The change of contract in S2 arrives
through a bulletin, not a second live user turn. The fixture utilities
are inspectable, and local discovery differs from a long thread with
overlapping project methods. The evidence supports a narrower conclusion.
The observed decisions were reached without a directed read in A. The long
wait and the loss of scope at a field handoff remain real risks.
