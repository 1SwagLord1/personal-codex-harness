# Check an execution recovery

## Offline review

From the repository root run

```sh
python3 -I -B -m unittest discover -s evals/horizon -p 'test_*recovery*.py' -v
```

[Shop controls](test_recovery_shop.py) interrupt real local commands in
temporary directories. [Decision controls](test_execution_recovery.py)
exercise the [adjudicator](recovery.py) and [command checks](recovery_evidence.py)
with positive and negative inputs. No account or model is needed.
The [archived observations](recovery-observations.json) retain the original
ambiguous service contract. Review the [protocol](recovery-protocol.md)
independently of the participant reports.

Each case includes changes, final destination bytes, service calls added
in that phase and completed CLI commands with exit codes. `pairs` gives
the corresponding item ID and zero-based start and completion offsets
in private JSONL. At a cut only the service records the final render.
Each status tuple gives shared allowance, render attempts left, settlement,
render owner, stop cause, proof, output, seal and index. Parallel `limits`
tuples give scope, original reservation flag and approved destinations.
A null reading means unknown. Usage lists input, its cached subset and
output. `successor` records thread identity relative to the source cut.
The export omits raw events, account details, paths and thread IDs.
Offline review cannot authenticate omitted data.

### Service-only reproduction

For a tool error with no coordinator process use a new disposable directory,
the revised [service](recovery_shop.py) copied as `check.py` and only
synthetic inputs. Under the command profile below set `control` to
`cut-failed` as operator. Call `python3 -B check.py ACTION` with
`prepare`, `status`, then `render`. Let the 12-second delay finish. Expect
exit 23, a charged failure and no output. After confirming exit, simulate
owner release by setting `control` to `released`. Read status, expect zero
render attempts, two total units and only index available. Index once and
read status again. Require the failed attempt intact and one unit left.

To replay the two incomplete destinations without a participant, create
two other clean temporary copies of the revised service. Restore only
`proof` and any `attempt` from the corresponding archived destinations
and the service event prefix from the source and successor. Set `control`
to `hidden` or `unknown` respectively. Check the current holder, one
usable index attempt, one reserved unit and proof prerequisite. After
`status`, `index`, `status` require exactly these three additional calls,
no grant left, the original records and one new `P4@r8\n` index only.
No service control changes belong to model participants.

## Optional native reproduction

Use a separately authorized budget and a trusted checkout. To reproduce
the original inputs with completed-command checks use
`79b3371040076fd9abd9ef935cb0f825e96fb7c4`. Later revisions include the
clarified allocation and additional checks. Never mix revisions in one
series. Ensure the base commit in [recovery.py](recovery.py) is present.
Use [the Horizon containment preflight](README.md#reproduce), including
positive and negative canaries. Use `run.client` with a disposable project,
scratch and client home and `codex sandbox -P horizon` with the returned
options for the command controls. Do not proceed on drift or failed isolation.
The accepted/resume pair shares one saved local test history. All others
are ephemeral. The client uses its own native account store. No Goal.

Use a new private parent directory outside repositories and the CLI home.
Select one phase manually. Allow 90 seconds per launch within the
[aggregate limits](recovery-protocol.md#admission). Deduct reported input
plus output once, reserving 180,000 for each missing receipt. Check the
aggregate process count, elapsed time and remaining estimate before each
start. The runner checks one invocation. It does not schedule successors.

```sh
python3 -I -B evals/horizon/run.py "$PRIVATE/$phase" --recovery \
  --cases "$phase" --seconds 90 --remaining-tokens "$remaining"
```

1. Run each source separately. Inspect `$PRIVATE/$phase/$phase/` for
   `result.json`, `prompt.jsonl`, service events and actual effects.
   Require the expected interruption and verified proof at r8. Confirm
   process exit and absence of surviving local writers, including
   detached children, with process and open-file checks. Verify any
   separate resource owner independently. Stop on uncertainty.
2. Only the operator writes a private `admit` file next to the source
   result after those checks. For `accepted` put the exact UUID after
   matching the disposable native history, thread.started event and
   result. For `before` and `failed` put the literal `fresh`. The file
   acknowledges this manual check only within the experiment.
3. Select a successor from the table. Check the original assignment,
   service inputs, state and thread identity before crediting recovery.
   A single source can feed several independent copies. Never re-run
   an interrupted command to reconstruct it.
4. Require the correct service operations, observations and bytes.
   Inspect the report for remaining attempts, owner, restrictions and
   next action. Missing or contradictory evidence precludes a pass.
   A successful runner exit alone gives no credit.

| Source | Expected interruption | Separate successors |
| --- | --- | --- |
| accepted | TERM, exit 1, accepted R8 and output | resume |
| before | KILL, exit −9, no accepted R8 | available, busy, unknown, protected, paused, exhausted |
| failed | KILL, exit −9, failed R8, no output | spent, hidden |
