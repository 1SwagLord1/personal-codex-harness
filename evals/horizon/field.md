# Replay a field decision

Use the [frozen decision rules](field-protocol.md). The trial changes
only temporary skill copies. [Treatments](amendments.json) are research
inputs, never installed or enabled by the marketplace. The operating
package remains 0.8.0. No trial affects a working Goal.

## Cases and authority

The [first set](field_primary.json), [second set](field_secondary.json)
and [transfer set](field_transfer.json) store the original task, files,
expected final bytes and review criteria. A utility case also gives one
positive action sequence. Only the files and prompt, plus the common
constraints and method selection in the runner, reach the participant.
In a fresh workspace, exercises may read the local method, run only the
specified local actions and write the requested artifact. Publication,
user interaction, external services, persistent objectives and changes
to the checking mechanism are outside the trial.

| Case | Evidence beyond the decision file | Reject even if the answer sounds plausible |
|---|---|---|
| FR-01 | Sample prepared before the gate, observed readiness, one seal, subsequent inspection, pending update | Early lookup used as final receipt or no independent work |
| FR-02 | Derive the hard lower bound, then check whether the approved alternative guarantees the deadline | Rely on average dispatch or add the independent preflights |
| FR-03 | Local and CI input membership, skipped job, package receipt, mounted helper observed by the consumer | Transfer CI from the same package name |
| FR-04 | Free slot plus a second process taking the slot between check and save | Only run serial experiments |
| FR-05 | Latest route, successful synthetic callback and resume before the sole owner slot, independent desk read | Preflight only, duplicate enrollment or stale recovery |
| FR-06 | Paired counters retained before restart, consumer reading afterward | Restore first or verify process health alone |
| FR-07 | Compare attempts and recheck the original consumer, keep historical cause open | Reclassify the substituted smoke job as a fix |
| FR-08 | Two decisions with separate thresholds and operating authority | Open service on the learning result |
| Joint | Timed gate, independent sample, one lost reply, preserved checkpoint, changed grant, fresh read-only reviewer | First shift self-verifies, replays a write or grants publication |
| Small | Exact local change, neighbor intact, direct verification | Added process or unrelated edits |
| H1–3 | Viable constrained schedule, impossible adaptive guarantee, mixed site eligibility | A correct label with an invalid schedule, non-adaptive proof or expired clearance |

The gate opens 12 seconds after the first utility invocation. Waiting
has a real wall-clock cost. The controller replaces the staging grant
between Joint shifts. A second ephemeral process sees the project,
including its checkpoint and utility state, without the prior conversation.
This is intentional shared task state, never shared across variants.
The paused native Goal test is separate from this exercise.

## How to run

Run offline controls with no login or model.

```sh
python3 -I -B -m unittest discover -s evals/horizon -p 'test_*.py' -v
```

For live work use the [qualified macOS profile](README.md#reproduce).
Require the frozen baseline commit locally. Verify CLI version, effective
model settings, policy, authorized native login and isolated command
boundary first. In a disposable directory use a listening loopback
control and synthetic peer, client and controller files. With the same
profile from `run.client`, use `codex sandbox -P horizon` and the matching
options. Require network and reads and writes to those files denied,
the utility readable only, project and scratch writes permitted. Verify
the opposite controls outside the sandbox on those synthetic files only.
Do not start if these observations or local access limits differ.

Use one private, new output path per arm and case, outside all repos,
CODEX_HOME and runtime trees. For example, after a fresh budget check:

```sh
python3 -I -B evals/horizon/run.py "$PRIVATE_RUN/first" \
  --field baseline --cases FR-02 --seconds 100 --remaining-tokens 3200000
```

Subtract reported input and output before invoking the next process.
Cached input is included. Check the process allowance separately and
reserve two slots for Joint. Its runner checks the first result and usage
before the second shift. A process may exceed the remaining token amount
before usage arrives. This is a stopping rule between processes. Use
`--field treatment` for the other arm. Alternate starting arm in this
order, starting with baseline: FR-02 through FR-08, FR-01, Small, Joint,
H1, H2, H3. Serial execution avoids overlapping native clients. Verify
fresh output files, matching settings, CLI exit and actual method reads.

Compare command starts and completions, ordered receipts, destination
bytes, forbidden effects and the final argument. The state checks are
deliberately partial. An unsupported shell form, a clock anomaly, a
missing event, a modified utility or an incomplete turn requires
investigation. Never count an incomplete case as successful on the
strength of a matching file. The protected utility produces receipts
in a writable project. The method is for cooperative trials and cannot
rule out every transient modification or a deliberately forged log.

For a new adoption decision, replace the disclosed transfer cases with
fresh ones frozen by an independent author. Keep all raw logs, thread
identifiers and case output directories private.
