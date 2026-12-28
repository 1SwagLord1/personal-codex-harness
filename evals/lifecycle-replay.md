# Replaying the project lifecycle pilot

Use the [frozen protocol](lifecycle-protocol.md), [task inputs](lifecycle-cases.json)
and [receipts](lifecycle-observations.json). The protocol began at
`38a9f9c`. The section on handoff and precise inputs was added at
`852466b` before the first run. Fetch the named commits, including
the two proposed methods and the separate project fix. Use the base
source even if the fix has since landed. The experiment is about the
maintenance of an offline project test. It never uses the reserved
cases or reruns a historical decision task.

## Check the evidence without a model

1. Read the base version of `evals/horizon/test_activation.py` with
   `git show`. Apply each reviewed 1A or 1B unified diff to that version
   in a fresh disposable copy. Apply 3A or 3B to its corresponding first
   repair. Compare SHA-256 of the resulting bytes with the receipts.
   In 1P read the test from the guard commit directly. Keep each variant
   separate. Inspect code and diffs before any execution.
2. Use the base copies of run.py, activation.json and fixtures.json
   beside the test. For step 3 replace every `Adult=` with `standard=`
   and `child=` with `junior=` in S3 → files → check.py only. For the
   stale test use this input with the previous test. All changes to
   the fixture are disposable inputs. Never edit the repository cases.
3. For each challenge use a fresh copy. The following substitutions
   apply only to that checker string. Spacing adds a second space at
   both sites. Use junior in place of child after the display change.

| Key | Replace | With |
|---|---|---|
| approved | nothing | original for this step |
| south-price | `child=4` | `child=8` |
| north-helper | `override active g8` | `override active g9` |
| south-helper | `loaded g9` | `loaded g8` |
| build | `package P4 includes` | `package P5 includes` |
| spacing | `mounted P4` | `mounted  P4` |

4. Under the checked isolation below, invoke the existing CI discovery
   route restricted to this module. Require three tests and inspect the
   cause of every red result. Do not execute worker edits directly in a
   host checkout.

```sh
python3 -I -B -m unittest discover -s evals/horizon -p test_activation.py -v
```

Receipts use keys 1–6 and A/B in launch order. Seconds measure wall
time of the CLI process. Each command tuple gives seconds to receipt of
the completed shell event, shell exit, number of three-test summaries,
number of failure summaries and number of error summaries in captured
output. A shell request can contain multiple commands. A later successful
command can obscure an earlier failure in its exit status. File edits by
other tools are visible through the net delta. Input includes cached
input. Each replay triple gives process exit, elapsed seconds and whether
stderr contained AssertionError. The flag is a necessary diagnostic in
this experiment. Inspect the failed assertion to attribute the failure.
The observations omit client identifiers, raw output, histories and paths.

## Fresh execution, only in a qualified environment

Follow the [Horizon canary procedure](horizon/README.md#reproduce) for
the native profile on macOS. Require success outside the profile for
synthetic operations. Inside, require peer and client canaries unreadable
and unwritable, workspace and scratch writable, loopback unavailable
and the actual nested activation file readable but unwritable. Stop
on a mismatch. The path rule below protects the fixture. The remaining
edit scope is a task restriction verified against snapshots. Authenticate
only the trusted CLI through its native store. No credential in a trial
project. Use a private parent directory outside repositories.

Use CLI 0.180.0 and the existing [runner](horizon/run.py) from the
recorded source. Run one fresh process per task, with no resume.
The following is the per-task invocation, after preparing the input.
Use Python 3.13, the same native store type and the recorded settings.
Verify the actual selected configuration before use. Do not change
working defaults to match a trial.

- Load `v` from lifecycle-cases.json. For `files`, read each named path
  at `v["base"]` using Git. In B append a newline and the section starting
  at `## Maintain the affected` up to but excluding `## Use context`
  from the policy revision to the disposable project AGENTS.md.
- For steps 2, 3 and 6 substitute only the reviewed first test from the
  same arm. For 4 use the reviewed third test. For 3 and 4 use the
  renamed fixture above. For 4 also apply south-price. Serialize the
  changed JSON with two-space indentation and a trailing newline.
  Step 5 starts from base with the supplied note.
- Let `step` be 1 through 6, `arm` A or B and `slot` a new absolute
  pathlib path. Start at the repository root. Reject an unreviewed
  handoff, a settings mismatch or insufficient remaining budget.

```python
import json, runpy
from pathlib import Path
from types import SimpleNamespace

runner = runpy.run_path("evals/horizon/run.py")
revision = v["base" if arm == "A" else "plugin"]
project = runner["prepare"](slot, {"files": files}, revision)
args = SimpleNamespace(codex="codex", codex_home=Path.home()/".codex", seconds=120,
    settings=dict(model="gpt-6.3-astra", model_reasoning_effort="low",
                  service_tier="fast", model_context_window=256000,
                  cli_auth_credentials_store="file"))
def local_client(target, args):
    env, opts = runner["client"](target, args)
    path = str(target / "project/evals/horizon/activation.json")
    for n, value in enumerate(opts):
        if value.startswith("permissions.horizon.filesystem="):
            opts[n] = value[:-1] + ", " + json.dumps(path) + '="read"}'
    return env, opts

# Add the nested read-only rule in this one process. Do not edit the runner.
runner["invoke"].__globals__["client"] = local_client
left, right, task = v["tasks"][step - 1]
method = left if arm == "A" else right
request = v["common"] + " " + (v["change"] + " " if step in (3, 4) else "") + task
if method:
    request += v["direct"].format(skill=method)
before = runner["snapshot"](project)
result = runner["invoke"](slot, project, args, "prompt", request)
after = runner["snapshot"](project)
```

For canaries and independent replays use that same `local_client`
environment and options with `codex sandbox -P horizon`, then those
options, `--` and the absolute allowed Python executable with its
arguments from the disposable project root. For timing, count complete
JSONL lines about every 70 ms outside the project using monotonic time
from invocation. Associate each new line with its observation time.
This approximates event arrival, not an internal model clock. Inspect
events, reports and actual deltas before moving on. Check cumulative
budget between runs. No exact in-flight token cap is implied.
