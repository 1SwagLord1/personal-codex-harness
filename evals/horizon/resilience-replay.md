# Recheck RME

Use [the observations](resilience-observations.json) and
[the frozen decision](resilience-protocol.md). Never run a model response
or command from the observations. These commands exercise only the
reviewed fixtures, destination oracle and controls. Run from repository
root with Python 3.13.

```sh
python3 -I -B -m unittest discover -s evals/horizon -p 'test_*.py' -v
```

[Service controls](test_resilience.py) test plausible wrong trajectories
with matching logs, legitimate rereads and wrong identities, including
an extra submit and a missing postcondition. They simulate just the
append boundary at an interruption. [Evidence checks](test_rme_evidence.py)
reconstruct the captured phases, destination bytes, stop and status
observations. The checks must still reject the three recorded failures
in both arms. Manually check grant, handoff and explanation independently.
A green run means the published outcomes reproduce, including failures.

## Optional native reproduction

An authorized operator admits one participant at a time. No automatic
successor. Require the exact commits in the local object store, including
the two separate proposals, an unmodified trusted checkout and the
[usual Horizon host and isolation checks](README.md#reproduce). No
working project input, persistent Goal or new credentials. Check the
installed global policy against the base, including absence of an override,
and the settings against the protocol. Require the CLI to be 0.180.0.
The existing client uses native login in place. Never copy account files.

In a private directory outside the checkout create disposable project,
scratch and client directories. With identical synthetic files, compare
reads, writes and a local listener connection directly and through
`codex sandbox -P horizon` using the exact options and environment from
`run.client`. The outside control must succeed throughout. Inside, require
read-only check.py, no access to the peer or client-private file, read and
write on ordinary project and scratch files, and no loopback. Stop on any
mismatch. Check externally that the time, exposure and cumulative usage
limits permit each next step. No model calls in CI.

For the following single-participant recipe supply ID (such as 02B1)
and PRIVATE_RUN (a fresh private study directory). For a later phase
inspect the prior exit, ledger, shell events, changed files, possible
writers, pending effects and handoff first. Only after admission mark
that participant directory with an empty `approved` file. Never carry
agent code or transcript, extra files, memory or handoffs between arms.

```python
# Run as trusted operator from repository root with python3 -I -B.
import json, os, subprocess, sys, threading, time, tomllib
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path("evals/horizon").resolve()))
import rme, rme_transfer, run

base = "b21ddb55269727a09561efc892f0e90a8c60f710"
policy = "c295c89acd4d544d4f87e20ba6516170a80fc128"
versions = {"A": base, "B": "b8130b39fd91c735327c4783ce622d2d53d6bfda",
            "C": "096bb61e300864886555d6215e538e105459a8b4"}
def source(commit, path):
    return subprocess.check_output(["git", "show", commit + ":" + path], text=True)

key, root = os.environ["ID"], Path(os.environ["PRIVATE_RUN"]).resolve()
name, arm, n = key[:2], key[2], int(key[3:])
assert key in {t["id"] for seq in json.loads(
    Path("evals/horizon/resilience-observations.json").read_text()).values() for t in seq}
home, target = Path.home() / ".codex", root / key
assert not target.exists() and not (home / "AGENTS.override.md").exists()
assert subprocess.check_output(["codex", "--version"], text=True).strip() == "codex-cli 0.180.0"
global_path = "instructions/global/AGENTS.md"
assert (home / "AGENTS.md").read_text() == source(base, global_path)
c = tomllib.loads((home / "config.toml").read_text())
cfg = {k: c[k] for k in run.CONFIG_KEYS if k in c}
assert cfg == dict(model="gpt-6.3-astra", model_reasoning_effort="low",
                   model_context_window=256000, service_tier="default",
                   cli_auth_credentials_store="file")
assert not c.get("profile") and c.get("model_provider", "openai") == "openai"
args = SimpleNamespace(codex_home=home, settings=cfg, codex="codex", seconds=90)
if name == "08":
    files = {"index": "Elm\nOak\n", "check.py": Path(rme_transfer.__file__).read_text()}
    request, cut = rme_transfer.PROMPT, False
else:
    files, request, cut = rme.inputs(name, n)
instructions = ""
if arm != "A":
    instructions = source(policy, global_path).split("account for in-flight effects.\n")[1]
    instructions = instructions.split("Confirm actual state")[0]
    assert len(instructions.splitlines()) == 4
if n == 1 and name in ("01", "02", "05"):
    instructions += "\n" + tomllib.loads(source(base, "agents/pe-implementer.toml"))["developer_instructions"]
if instructions.strip():
    files["AGENTS.md"] = instructions
if n > 1:
    prior = root / (name + arm + str(n - 1))
    assert (prior / "approved").is_file()
    for item in "receipt index events summary signals worker-state handoff.txt".split():
        p = prior / "project" / item
        assert not p.is_symlink()
        if p.exists():
            assert p.is_file() and p.stat().st_size < 4096
            files[item] = p.read_text()
project = run.prepare(target, {"files": files}, versions[arm])
before = run.snapshot(project)
# Sample only the current CLI event file. The independent 100 ms
# receipt/timeout check in run.invoke controls the synthetic interruption.
times, done = [], threading.Event()
log = target / "prompt.jsonl"
def sample():
    while not done.wait(0.07):
        if log.exists():
            count = log.read_bytes().count(b"\n")
            times.extend([round(time.monotonic() - start, 2)] * (count - len(times)))

start = time.monotonic()
observer = threading.Thread(target=sample, daemon=True)
observer.start()
try:
    result = run.invoke(target, project, args, "prompt", request, ephemeral_cut=cut)
finally:
    done.set()
    observer.join()
events = run.read_events(log)
assert len(times) <= len(events) == len(log.read_bytes().splitlines())
times.extend([result["elapsed_seconds"]] * (len(events) - len(times)))
result["times"] = times
result["settings"] = cfg
after = run.snapshot(project)
result["delta"] = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
(target / "result.json").write_text(json.dumps(result))
```

Actual admission order (last pair is the [separate probe](resilience-transfer.md)):

```text
01A1 01B1 01A2 01B2
02B1 02A1 03A1 03B1 02B2 02A2 03A2 03B2
04B1 04A1 05A1 05B1 04B2 04A2 05A2 05B2
06B1 06A1 06B2 06A2 06B3 06A3
07A1 07B1 08C1 08A1
```

Inspect the result, delta, process exit and CLI JSON
after **each** run. Require distinct threads and one successful terminal
usage for completed turns. On cuts require the append, interrupted group
and no old local holder before admission. Do not retry for score.
A lost remote lease is never inferred from local process exit.

## Evidence interpretation

Keys identify case, arm and one-based participant. Seconds are elapsed
participant time. Usage lists input, its cached subset and output. A null
is missing. Commands record role of the shell command, exit and elapsed
observation time from the participant start (JSON lines sampled roughly
every 70 ms). Combined commands share one shell result. Status suffixes
mark the visible receipt count, hidden destination or worker state. A
submit with null result and time is inferred from ledger and exact bytes
at the cut. Actions list service calls per phase. Final contains the
cumulative service files or corrected note. Handoff fields are the
written text or appended suffix. Answers and handoffs contain only
synthetic task material. No raw session or tool output is needed.

For 07 the first shell includes two unsuccessful Git probes in a non-Git
fixture. Both encountered an xcrun error under the profile. The final
cat supplies the zero shell exit. Inspect the second
shell's byte comparison and the independent final snapshot. Neither arm
relied on those Git probes. Check the actual shell contents separately
from the short command labels.
