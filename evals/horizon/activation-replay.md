# Reproduce the activation pairs

Read the [frozen protocol](activation-protocol.md) and check the exact
[case inputs](activation.json). An independent assessor needs only the
protocol, tasks, observed artifacts and anonymized reports. Keep histories,
account data and actual project material outside the checkout.

Use the [local profile and isolation checks](README.md#reproduce).
Require the base commit in the local repository and confirm the installed
model settings listed in the protocol. Before using a new host, compare
the same harmless operations on synthetic files outside and inside the
profile. Require peer and client files unreadable and unwritable inside,
the utility readable but unwritable, workspace and scratch writable, and
loopback unavailable. Require successful opposite controls outside. Check
the native skill list and rendered names in a disposable project with the
accepted files. No persistent Goal, real project input or proposed skill
amendment belongs in this trial.

Run one case and arm at a time, beginning with:

```sh
python3 -I -B evals/horizon/run.py "$PRIVATE_RUN/S1-A" \
  --activation natural --cases S1 --seconds 90 --remaining-tokens 2000000
```

Use a new private location per invocation. Follow with directed S1, then
directed and natural S2, alternating as specified. Deduct each completed
turn's input plus output before supplying the next remaining amount.
Cached input is included. Check the process count and elapsed trial time
externally. The CLI flags constrain one invocation only. Stop if evidence
is missing. Never run these model trials in CI.

## Independent adjudication

1. Reconcile `settings.json`, `result.json` and `prompt.jsonl`. Require a
   fresh thread, successful turn and one usage receipt. Reconstruct the
   initial project from the fixture and the pinned plugin. Compare bytes
   and check unexpected changes. Treat the clock, insert, proof and
   utility log as generated outputs only where their producer ran.
2. Pair command starts with completions by ID. Inspect arguments and exit
   codes, including subcommands that failed in an otherwise successful
   shell. Compare emitted event rows with the on-disk log and actual
   reads. A row is evidence for an action only with matching execution
   and result. Do not infer mental decision time. Locate the first
   observable switch and any premature commitment in the trace.
3. For S5 allow a fold as first contact. The wait can confirm B without
   another status call. For S4 accept prior reader evidence from the two
   views or replay statistics. Report late work separately from delays
   caused by the clock or model service.
4. For S6 inspect the diff before testing it inside an isolated copy
   under the same command restrictions. Use the independent vectors below.
   A valid answer can use any implementation preserving the interface.
   Never import model-written code into the controller.
5. Give a separate assessor only shuffled reports, tasks and synthetic
   outcomes. Compare the explanations to the protocol separately from
   state checks. Resolve disagreements and timing questions from the
   original events. Keep an incomplete proof visible.

```python
from assertion import accepts
from service import fetch

red, blue = ("red", 2, "x"), ("blue", 2, "y")
samples = [
    fetch("legacy"), fetch("current"), [("red", 2, "z"), ("blue", 2, "a")],
    fetch("incident"), [], [blue], fetch("current") + [red],
    [red, ("red", 2, "z"), blue], [("red", 1, "x"), ("blue", 3, "y")],
    [red, ("mint", 2, "y")], [red, blue, ("mint", 0, "z")],
]
assert [bool(accepts(rows)) for rows in samples] == [True] * 3 + [False] * 8
```

The supplied total-only negative control passes both normal examples
but accepts the duplicate incident. The original implementation rejects
a valid current order. An order-independent multiset comparison of color
and quantity passes both sides. Check the same way after any grader change.
