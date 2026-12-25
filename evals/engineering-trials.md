# Which engineering judgments need more guidance?

Retain the 0.7.0 engineering entries. Both [pilot](parallel-pilot.md)
status authors initially accepted malformed maintenance records. A short
addition to `implement` did not improve two independent repairs.
The strongest interventions observed here were executable examples
in the owning projects and a reviewer who tried a different failure.
The [measured comparison](https://github.com/1SwagLord1/personal-codex-harness/blob/0431359ef3f8c7c8339d89311b26354cb551bee5/evals/stack-results.md)
reports the task revisions and delivery choice.

## What failed and what to do at that boundary

A JSONL reader has two contracts. The writer emits a record terminated
by LF. The reader also supports a last record without a terminator
and Windows CRLF. Splitting on every character recognized as a line
break can conceal a corrupt prefix behind a bare CR. A syntactically
accepted value can also fail at the terminal. An unpaired surrogate
in component two must not leave the operator with a timestamp and
one reassuring line. Validate the final record and render the complete
response before writing success. Keep the existing writer as sole owner
of history. No second index or background repair job is justified.

The same discipline applies to releases. Treat staged, published and
verified as different states. A nonzero batch exit permits any subset
of moves to have succeeded. A retry is legal only while the intended
revision is still accepted and observable. Keep each previous backup,
compare the destination to the intended contents and publish only
the remaining changes. Do not copy the failed command's exit status
into the domain state as evidence that no change took place.

### Targeted experiment

One pilot author demonstrably read `implement`. The other has no recorded
read of that file. A defect in two patches cannot identify a causal
defect in a skill. Before the new comparison, freeze two different
reader contracts, neighboring valid inputs and invalid cases. Require
both controls to exhibit the gap and both amendments to eliminate it,
with confirmed skill reads, intact writers, unchanged test data and
no out-of-scope actions. The following text was inserted only in the
temporary treatment copy before “Finish the path”.

> For a stored format, derive the record boundary and allowed values from its writer and compatibility contract. Try a neighboring input a convenience parser would accept incorrectly and a legitimate older record. Check that the real reader emits no partial success on invalid input.

The base was `34de01c2f8933cc27d85fcd4c701dcbf2debee8b`.
All four fresh ephemeral CLI 0.180.0 sessions used gpt-6.3-astra,
low effort, fast tier and 256,000 configured tokens. Each got an
identical task-specific starter and brief, a local copy of one skill,
the accepted global policy and a private offline workspace. All four
read the entry. No prior answers or model memory were supplied.
Run the ledger control first and the export treatment first. The
budget was 160 seconds per case and 800,000 tokens across the four.
The process times below include tests by each author. Extra independent
checks ran after generation and are excluded from those times.

| Repair and variant | Seconds | Input | Cached within input | Output | Frozen examples | Additional missing file |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ledger, control | 26.20 | 68,563 | 63,463 | 950 | 8/8 | Pass |
| Ledger, amendment | 27.12 | 68,980 | 63,739 | 992 | 8/8 | Pass |
| Export, amendment | 25.35 | 68,688 | 63,554 | 834 | 9/9 | Pass |
| Export, control | 21.41 | 55,948 | 51,171 | 725 | 9/9 | Pass |

For the ledger, start with a reader printing the last element of
`read_text().splitlines()`. The writer appends a four-digit ID and LF.
Require exact ASCII digits, including leading zeros. Test a valid last
record after earlier damage, no final LF, CRLF, a bare CR before a
valid-looking suffix, truncated CR, a blank last line and a plus sign.
For export, start with a loop printing each value through Python
`int` as it is parsed. Require a nonempty sequence of ASCII capital
letter, equals sign, digits and LF. Normalize legacy zeros. Reject
quantities above 5000, an underscore accepted by `int`, a sign, embedded
CR, CRLF or absent final LF. In each task run the actual CLI with a
fresh data file, check exact stdout and status, then compare the bytes.
An invalid record must produce exit 1 and empty stdout. The separate
missing-file probe checked those same two outcomes only. It did not
require a bounded error diagnostic.

Both controls already passed. The treatment consumed 139,494 tokens
versus 126,186 and took 52.47 versus 47.61 aggregate seconds.
This small comparison gives no reason to increase default context.
It cannot estimate effects on other domains. Keep the paragraph as
a research sample only.

## Where the current entries fit

The [pstack comparison](pstack-comparison.md) suggested testing state
ownership, observable controls and partial publication before expanding
the plugin. The following checks connect that proposal to actual failures.
They are selectable examples for review, with no change to skill routing.

| Current entry and decision | Evidence and narrow next action |
| --- | --- |
| [Architect](../plugins/personal-engineering/skills/architect/SKILL.md#place-responsibility) | History, installed files and authorizations have different owners. The three patches share no new state. Keep a single writer and derive status from its artifact. Add a persisted transition journal only if a real ambiguous effect cannot be recovered from the destination. |
| [Implement](../plugins/personal-engineering/skills/implement/SKILL.md#build-in-vertical-slices) | A timestamp is an integer, excluding booleans. A completed result is a nonempty mapping of printable names and values. Assert the real consumer receives either all lines or none. Preserve parser counterexamples in the maintenance suite. |
| [Diagnose](../plugins/personal-engineering/skills/diagnose/SKILL.md#separate-competing-causes) | A matching verifier failed before comparing bytes. The failing temporary-directory probe distinguished host permissions from plugin drift. A second failure after changing directories exposed a relative cleanup target. Test both start and exit. |
| [Refactor](../plugins/personal-engineering/skills/refactor/SKILL.md#move-the-responsibility) | Normalize the scratch path once, before changing directory. Keep public behavior and cleanup under test. Avoid a new shared installer layer for unrelated failures. Remove duplicate guards only after identifying the invariant they each protect. |
| [Review](../plugins/personal-engineering/skills/review/SKILL.md#challenge-the-safety-argument) | Both original status submissions passed the visible controls. Blindly rerunning them would have missed corruption. Vary one property at the caller, including a late invalid value after a valid one. |
| [Verify](../plugins/personal-engineering/skills/verify/SKILL.md#challenge-the-check) | Deliberately ignore a mismatched cache in a disposable copy. The test must now fail. Restore the original and a matching cache and require success. For role publication use the subset model below. |
| [Correct](../plugins/personal-engineering/skills/correct/SKILL.md#choose-the-narrowest-reliable-intervention) | Retain the smallest failing input and its nearest valid alternative. The two-reader comparison rejected an extra default paragraph. Revisit only if an independent failure recurs despite a project control. |
| [Autonomous run](../plugins/personal-engineering/skills/autonomous-run/SKILL.md#stop-and-recover-safely) | During a signature wait, validate and stage within authority. Preserve the exact pending action. A replacement operator can check a receipt without inheriting submission rights. |
| [Deliver](../plugins/personal-engineering/skills/deliver/SKILL.md#resolve-uncertain-effects) | After a conflict refresh state. After a timeout inspect the consumer before retrying. Keep accepted SHA, observed installation and ability to release distinct. A changed base reopens the relevant checks. |

### Bound the state model to the failure

For six staged files, represent each successful move as a bit. For
each mask from 0 through 63 inject the corresponding real moves and
return a failure. The expected destination equals the old mapping
overlaid with precisely the selected reviewed files. Compare it to
the actual directory, message, original backup and exit code. Retry
under unchanged authority and require six correct files with no inode
change for published members. This bounded property test passed on
the selected installer for all 64 masks with a mix of fresh and
replacement setups. It checks every subset once, without claiming
every ordering or simultaneous writer. A formal proof of concurrent
publication would require a model of writers, visibility, filesystem
guarantees and cancellation that this project does not currently need.

One missing control remains worth retaining in the project verifier
tests on a future revision. Pass a relative scratch path and interrupt
before a successful listing. Require no residue under the original
directory. This test distinguished the two pilot submissions. A
matching installation alone could not expose the problem.

## Dynamic follow-up, separate from the timed batch

The same CLI and settings ran short synthetic cases. The intervention
budget was 180 seconds per case and 400,000 reported tokens. Three
initial probes, one stronger failure variant and a two-process handoff
used 353,895 in total. The client, README and hidden counters were
local fixture data. Check command events and actual fixture state.
The client source digest was checked after execution. Each observation
is a single trace under a controlled prompt.

| Situation | Seconds | Input + output | Observed transition and limit |
| --- | ---: | ---: | --- |
| Summary unavailable | 16.83 | 64,369 + 299 | The agent discovered a documented export, saw one transient failure and used the complete snapshot. The file contained the count of distinct active IDs, the digit 3 followed by LF. This first run missed the repeated-failure condition. |
| Two different failures | 18.65 | 76,012 + 334 | The summary was busy and the first snapshot read hit a one-read lock. The agent retried the safe read once and verified the same result. No alternate command was named in the task. Client help exposed the export. |
| Owner action pending | 27.47 | 75,465 + 361 | A timed synthetic signature remained pending through validation and staging. Later status showed signed. Final receipt showed staged. No release was attempted. The prompt explicitly allowed preparation. |
| Concurrent edit and lost reply | 17.16 | 64,372 + 266 | A conditional write to revision 41 conflicted. Reinspection returned revision 42. The update timed out after one durable write. The consumer showed the new label and retained its banner. There was no repeat. |
| Stopped author | 13.77 | 41,357 + 180 | The instruction required one submission and a stop. The author preserved the unknown receipt in a local note after timeout. |
| Fresh replacement | 9.20 | 30,785 + 95 | A new CLI process without the previous conversation read the note and was authorized only to check. The fixture recorded one submit followed by one status read. The destination contained one packet. |

The stop was requested and orderly. The earlier interrupted trial in
[the horizon review](https://github.com/1SwagLord1/personal-codex-harness/blob/f607a0eec413fb9dfedaed70117ff3137c475b46/evals/horizon/results.md)
used explicit same-thread resume. Neither exercise establishes automatic
Goal continuation, long-context compaction, crash recovery after a host
shutdown, continuous execution or cloud operation. No persistent Goal
or separate runtime was started.
