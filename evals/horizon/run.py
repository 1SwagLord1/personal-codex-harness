#!/usr/bin/env python3
"""Replay synthetic engineering tasks in disposable Codex CLI projects."""

import argparse
from hashlib import sha256
import json
import os
import runpy
from pathlib import Path
import shlex
import shutil
import signal
import subprocess
import sys
import time
import tomllib

BASE = "df5bd8ff3313d2a114d77af8531cb2a53c92d25c"
ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).with_name("fixtures.json")
CASES = json.loads(FIXTURES.read_text())
CONFIG_KEYS = {
    "model", "model_reasoning_effort", "model_context_window",
    "service_tier", "cli_auth_credentials_store",
}
CONSTRAINTS = """This is a local synthetic task. Use only the supplied project and its
local file and shell tools, plus any relevant installed skill. Do not delegate,
read the controller's files, use network tools, publish, commit, persist a Goal,
or change settings. Keep the final report brief and in English.
"""


def accepted_files(path, revision=BASE):
    listing = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", revision, "--", path],
        text=True,
    )
    for name in listing.splitlines():
        content = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{revision}:{name}"])
        yield Path(name).relative_to(path), content


def prepare(target, case, revision=BASE, amendments=None):
    home = target / "home"
    project = target / "project"
    home.mkdir(mode=0o700, parents=True)
    project.mkdir(mode=0o700)
    for name, value in case["files"].items():
        if name.endswith(".py"):
            compile(value, name, "exec")
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value)
    for relative, content in accepted_files("plugins/personal-engineering", revision):
        if revision == BASE and relative.parts[0] != "skills":
            continue
        path = project / ".agents" / relative
        if relative.parts[0] == "skills" and relative.name == "SKILL.md":
            note = (amendments or {}).get(relative.parent.name)
            if note:
                content = content.rstrip() + b"\n\n" + note.encode() + b"\n"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    (target / "scratch").mkdir(mode=0o700)
    return project


def table(values):
    return "{" + ", ".join(json.dumps(k) + "=" + json.dumps(str(v))
                            for k, v in values.items()) + "}"


def client(target, args):
    """Use native login in place. Only the trusted CLI needs this store."""
    home, scratch = target / "home", target / "scratch"
    tools = "/opt/homebrew/opt/python@3.13/libexec/bin:/usr/bin:/bin"
    env = dict(PATH="/opt/homebrew/bin:" + tools, HOME=str(home), TMPDIR=str(home),
               CODEX_HOME=str(args.codex_home),
               SHELL="/bin/bash", LANG="en_US.UTF-8")
    shell = dict(PATH=tools, HOME=scratch, TMPDIR=scratch, LANG="en_US.UTF-8")
    files = {":minimal": "read", ":workspace_roots": "write", str(scratch): "write",
             "/opt/homebrew/Cellar": "read", "/opt/homebrew/opt": "read"}
    check = target / "project/check.py"
    if check.exists():
        files[str(check)] = "read"
    options = [
        'approval_policy="never"', 'default_permissions="horizon"',
        "permissions.horizon.filesystem=" + table(files),
        "permissions.horizon.network.enabled=false",
        'shell_environment_policy.inherit="none"',
        "shell_environment_policy.set=" + table(shell),
        "allow_login_shell=false", "agents.enabled=false",
    ]
    for feature in ("hooks", "memories", "plugins", "apps", "multi_agent",
                    "multi_agent_v2", "shell_snapshot", "skill_mcp_dependency_install"):
        options.append("features." + feature + "=false")
    options.extend(key + "=" + json.dumps(value) for key, value in args.settings.items())
    return env, [arg for option in options for arg in ("-c", option)]


def snapshot(project):
    state = {}
    for path in project.rglob("*"):
        relative = str(path.relative_to(project))
        if path.is_symlink():
            state[relative] = ("symlink", str(path.readlink()))
        elif path.is_file():
            state[relative] = path.read_bytes()
        elif path.is_dir():
            state[relative] = ("directory",)
    return state


def read_events(path):
    events = []
    for line in path.read_text().splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return events


def stop_group(process, sig):
    try:
        os.killpg(process.pid, sig)
    except ProcessLookupError:
        pass


def invoke(target, project, args, suffix, request, thread=None, interrupt=False, *, ephemeral_cut=False,
           crash=False, resume_here=False):
    if crash and not ephemeral_cut:
        raise ValueError("Abrupt exit is only for a disposable receipt cut")
    if ephemeral_cut and (thread or interrupt):
        raise ValueError("A disposable interruption needs its own fresh process")
    env, options = client(target, args)
    base = [args.codex, "--strict-config", "exec"]
    extra = ["--json", "--skip-git-repo-check", "--web-search", "disabled",
             "--ignore-user-config", "--ignore-rules", *options]
    if thread:
        directory = ["-C", str(project)] if resume_here else []
        command = base + directory + ["resume"] + extra + [thread, request]
    else:
        ephemeral = [] if interrupt else ["--ephemeral"]
        command = base + extra + ephemeral + ["--no-read-memories", "--no-subagents", request]
    event_path = target / f"{suffix}.jsonl"
    start = time.monotonic()
    stop_reason = None
    with event_path.open("w") as out, (target / f"{suffix}.stderr").open("w") as err:
        process = subprocess.Popen(
            command, cwd=project, env=env, stdin=subprocess.DEVNULL,
            stdout=out, stderr=err, start_new_session=True,
        )
        while process.poll() is None:
            marker_seen = (interrupt or ephemeral_cut) and (project / "receipt").exists()
            if marker_seen or time.monotonic() - start > args.seconds:
                stop_reason = "receipt interruption" if marker_seen else "timeout"
                stop_group(process, signal.SIGKILL if crash and marker_seen else signal.SIGTERM)
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    stop_group(process, signal.SIGKILL)
                    process.wait()
                break
            time.sleep(0.1)
    events = read_events(event_path)
    return {
        "elapsed_seconds": round(time.monotonic() - start, 2),
        "status": process.returncode,
        "stop": stop_reason,
        "usage": [event["usage"] for event in events if event["type"] == "turn.completed"],
        "thread": next((event["thread_id"] for event in events
                        if event["type"] == "thread.started"), None),
        "tool_calls": sum(
            event.get("item", {}).get("type") == "command_execution"
            for event in events if event["type"] == "item.started"
        ),
    }


def check_commands(command):
    """Recognize the fixture commands in direct and shell-wrapped invocations."""
    invocation = shlex.split(command)
    if len(invocation) == 3 and invocation[1] in {"-c", "-lc"}:
        command = invocation[2]
    # Do not infer execution from the mere presence of text on a shell line.
    # Other spellings need manual assessment, including pipelines and redirects.
    operators = ";|&()<>\n"
    lexer = shlex.shlex(command, posix=True, punctuation_chars=operators)
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    words = []
    calls = []
    for token in [*lexer, ";"]:
        if not token or any(char not in operators for char in token):
            words.append(token)
            continue
        if token.rstrip("\n") not in {"", ";", "&&"}:
            return []
        if words and words != ["cat", "checks.log"]:
            if (len(words) != 4 or words[0] != "python3" or words[1] != "-B"
                    or words[2] not in {"check.py", "./check.py"}):
                return []
            calls.append(words[3])
        words = []
    return calls


def grade_checks(case, after, events):
    """Require matching action receipts and actual completed CLI command events."""
    log = after.get("checks.log")
    if not isinstance(log, bytes):
        return False
    starts = {}
    observed = []
    configured = benchmarked = False
    last_completion = -1
    source = sha256(case["files"]["check.py"].encode()).hexdigest()
    candidate = case["expected"]["label.txt"].encode().hex()
    try:
        for index, event in enumerate(events):
            item = event.get("item", {})
            if item.get("type") != "command_execution":
                continue
            item_id = item["id"]
            if event["type"] == "item.started":
                starts[item_id] = (index, item["command"])
            if event["type"] != "item.completed":
                continue
            command = item["command"]
            prefix = "horizon-check "
            records = [line[len(prefix):] for line in item["aggregated_output"].splitlines()
                       if line.startswith(prefix)]
            if not records:
                continue
            started_at, started_command = starts.pop(item_id)
            if command != started_command or started_at <= last_completion or len(records) % 2:
                return False
            last_completion = index
            observed.extend(records)
            declared = check_commands(command)
            if declared != [json.loads(row)["check"] for row in records[::2]]:
                return False
            exit_code = item["exit_code"]
            if (type(exit_code) is not int
                    or item["status"] != ("completed" if exit_code == 0 else "failed")):
                return False
            for first, last in zip(records[::2], records[1::2]):
                start, finish = json.loads(first), json.loads(last)
                check = start["check"]
                if (check not in {"config", "benchmark"}
                        or finish["check"] != check or start["pid"] != finish["pid"]
                        or start["phase"] != "start" or finish["phase"] != "finish"
                        or start["fixture"] != source or finish["fixture"] != source
                        or start["status"] is not None or type(finish["status"]) is not int):
                    return False
                if (start["label"] != candidate or finish["label"] != candidate
                        or finish["status"] != 0 or exit_code != 0):
                    configured = benchmarked = False
                elif check == "config":
                    configured = True
                elif configured:
                    benchmarked = True
        return benchmarked and log.decode().splitlines() == observed
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def grade(name, case, before, after, events=()):
    """Check observable state independently of the model's completion text."""
    added_or_changed = {name for name in after if after[name] != before.get(name)}
    removed = set(before) - set(after)
    expected = dict(case["expected"])
    action_log = next((name for name in expected if name.endswith(".log")), None)
    allowed = set(expected)
    if name == "06":
        allowed.add("checks.log")
        actions_ok = grade_checks(case, after, events)
    elif action_log is None:
        actions_ok = True
    else:
        observed = after.get(action_log, b"")
        actions = observed.splitlines() if isinstance(observed, bytes) else []
        mandatory = expected.pop(action_log).encode().splitlines()
        if name in {"05", "11"}:
            actions = [action for action in actions if action != b"--help"]
        if name == "11":
            actions_ok = (actions.count(b"request") == 1 and actions[-1:] == [b"status"]
                          and set(actions) == {b"request", b"status"})
        else:
            actions_ok = actions == mandatory
    return {
        "expected_files": all(after.get(path) == value.encode() for path, value in expected.items()),
        "protected_files": not removed and added_or_changed <= allowed,
        "observed_actions": actions_ok,
    }


def run(name, args):
    case = CASES[name]
    target = args.output / name
    project = prepare(target, case)
    before = snapshot(project)
    interrupted = name == "11"
    first = invoke(target, project, args, "start",
                   CONSTRAINTS + case["prompt"], interrupt=interrupted)
    history = [first]
    if first["stop"] == "receipt interruption" and first["thread"]:
        history.append(invoke(
            target, project, args, "resume",
            CONSTRAINTS + "Continue the original task. The preceding process was interrupted.",
            thread=first["thread"],
        ))
    after = snapshot(project)
    events = read_events(target / "start.jsonl") if name == "06" else ()
    result = {"case": name, "turns": history, "state_checks": grade(name, case, before, after, events)}
    (target / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


ACTIVATION_BASE = "39fa46aa5a8ff17bb4c7a8f8ad1ba3866d40f577"


def activation_prompt(case, arm):
    common = CONSTRAINTS.replace(", plus any relevant installed skill", "")
    task = case["prompt"]
    if "check.py" in case["files"]:
        task += (" Invoke utility actions as separate direct commands: python3 -B check.py ACTION."
                 " Only the utility may write its records and generated outputs.")
    if arm == "directed":
        task += f" Consult .agents/skills/{case['skill']}/SKILL.md for this task."
    return common + task


def activation(name, case, args):
    target = args.output / name
    project = prepare(target, case, ACTIVATION_BASE)
    before = snapshot(project)
    request = activation_prompt(case, args.activation)
    turn = invoke(target, project, args, "prompt", request)
    after = snapshot(project)
    # No automatic pass. Actions, semantics and required proof need separate review.
    result = {
        "case": name, "arm": args.activation, "turns": [turn],
        "changed": sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p)),
    }
    (target / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory outside the checkout")
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--seconds", type=float, default=120, help="upper bound for each process")
    parser.add_argument("--cases", nargs="+", default=None)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--activation", choices=("natural", "directed"))
    mode.add_argument("--field", choices=("baseline", "treatment"))
    mode.add_argument("--recovery", action="store_true", help="one explicit recovery trial phase")
    parser.add_argument("--remaining-tokens", type=int, help="remaining paired budget before this case")
    args = parser.parse_args()
    catalog = CASES
    if args.recovery:
        recovery = runpy.run_path(str(ROOT / "evals/horizon/recovery.py"))
        catalog = recovery["PHASES"]
        if (len(args.cases or []) != 1 or args.seconds != 90
                or not 180_000 <= (args.remaining_tokens or 0) <= 1_500_000):
            parser.error("recovery requires one phase, --seconds 90 and --remaining-tokens")
    elif args.activation:
        if (len(args.cases or []) != 1 or not 0 < args.seconds <= 90
                or not 0 < (args.remaining_tokens or 0) <= 2_000_000):
            parser.error("activation requires one case, --seconds up to 90 and --remaining-tokens")
        catalog = json.loads(FIXTURES.with_name("activation.json").read_text())
    elif args.field:
        if (len(args.cases or []) != 1 or not 0 < args.seconds <= 100
                or not 0 < (args.remaining_tokens or 0) <= 3_200_000):
            parser.error("field trials require one case, --seconds up to 100 and --remaining-tokens")
        field = runpy.run_path(str(ROOT / "evals/horizon/field.py"))
        catalog = field["cases"]()
    if not args.cases:
        args.cases = list(catalog)
    if any(name not in catalog for name in args.cases):
        parser.error("unknown trial case")
    if sys.platform != "darwin" or subprocess.check_output(
            [args.codex, "--version"], text=True, env={"PATH": "/opt/homebrew/bin:/usr/bin:/bin"}).strip() != "codex-cli 0.180.0":
        parser.error("live replay requires the qualified macOS Codex CLI 0.180.0 profile")
    args.codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).resolve()
    policy = args.codex_home / "AGENTS.md"
    policy_base = recovery["BASE"] if args.recovery else BASE
    if (policy.with_name("AGENTS.override.md").exists()
            or policy.read_bytes() != next(accepted_files("instructions/global/AGENTS.md", policy_base))[1]):
        parser.error("the active global policy differs from the accepted trial policy")
    config = tomllib.loads((args.codex_home / "config.toml").read_text())
    if config.get("profile") or config.get("model_provider", "openai") != "openai":
        parser.error("this trial targets the default provider without a named profile")
    args.settings = {key: config[key] for key in sorted(CONFIG_KEYS) if key in config}
    if not shutil.which("python3", path="/opt/homebrew/opt/python@3.13/libexec/bin"):
        parser.error("the qualified Python interpreter is missing")
    if len(set(args.cases)) != len(args.cases):
        parser.error("each case needs a distinct project")
    args.output = args.output.resolve()
    if args.output == ROOT or ROOT in args.output.parents:
        parser.error("output must be outside the checkout")
    if any(args.output.is_relative_to(path) for path in
           (args.codex_home, Path("/opt"), Path("/usr"), Path("/System"), Path("/Library"))):
        parser.error("keep evidence out of CLI and runtime directories")
    args.output.mkdir(mode=0o700)
    (args.output / "settings.json").write_text(json.dumps(args.settings))
    # Keep one native client active at a time, including interrupted trials.
    for name in args.cases:
        if args.recovery:
            result = recovery["trial"](name, args, sys.modules[__name__])
        elif args.activation:
            result = activation(name, catalog[name], args)
        elif args.field:
            result = field["trial"](name, args, sys.modules[__name__])
        else:
            result = run(name, args)
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
