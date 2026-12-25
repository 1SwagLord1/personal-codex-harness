#!/usr/bin/env python3
"""Replay synthetic engineering tasks in disposable Codex CLI projects."""

import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import time

BASE = "df5bd8ff3313d2a114d77af8531cb2a53c92d25c"
ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).with_name("fixtures.json")
CASES = json.loads(FIXTURES.read_text())
CONFIG_KEYS = {
    "model", "model_provider", "model_reasoning_effort", "model_context_window",
    "model_auto_compact_token_limit", "model_auto_compact_token_limit_scope",
    "service_tier", "cli_auth_credentials_store",
}
CONSTRAINTS = """This is a local synthetic task. Use only the supplied project and its
local file and shell tools, plus any relevant installed skill. Do not delegate,
read the controller's files, use network tools, publish, commit, persist a Goal,
or change settings. Keep the final report brief and in English.
"""


def accepted_files(path):
    listing = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", BASE, "--", path],
        text=True,
    )
    for name in listing.splitlines():
        content = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASE}:{name}"])
        yield Path(name).relative_to(path), content


def prepare(target, case, args):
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
    files = ("instructions/global/AGENTS.md", "plugins/personal-engineering/skills")
    for source in files:
        dest = home / ("AGENTS.md" if source.endswith(".md") else "skills")
        for relative, content in accepted_files(source):
            path = dest / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    config = args.config.read_text()
    top_level = re.split(r"^\[", config, maxsplit=1, flags=re.MULTILINE)[0]
    preserved = [
        line for line in top_level.splitlines()
        if line.partition("=")[0].strip() in CONFIG_KEYS
    ]
    (home / "config.toml").write_text("\n".join(preserved) + """
approval_policy = "never"
sandbox_mode = "workspace-write"
web_search = "disabled"

[features]
hooks = false
memories = false
multi_agent_v2 = false
skill_mcp_dependency_install = false

[agents]
enabled = false
""")
    if args.auth_file:
        (home / "auth.json").symlink_to(args.auth_file.resolve(strict=True))
    return home, project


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


def invoke(target, project, home, args, suffix, request, thread=None, interrupt=False):
    base = [args.codex, "--strict-config", "exec"]
    extra = ["--json", "--skip-git-repo-check", "--web-search", "disabled"]
    if thread:
        command = base + ["resume"] + extra + [thread, request]
    else:
        ephemeral = [] if interrupt else ["--ephemeral"]
        command = base + extra + ephemeral + ["--no-read-memories", request]
    env = dict(os.environ)
    env.pop("CODEX_SESSION_ID", None)
    env.pop("CODEX_THREAD_ID", None)
    env.pop("CODEX_TOOL_CALL_ID", None)
    env["CODEX_HOME"] = str(home)
    event_path = target / f"{suffix}.jsonl"
    start = time.monotonic()
    stop_reason = None
    with event_path.open("w") as out, (target / f"{suffix}.stderr").open("w") as err:
        process = subprocess.Popen(
            command, cwd=project, env=env, stdin=subprocess.DEVNULL,
            stdout=out, stderr=err, start_new_session=True,
        )
        while process.poll() is None:
            marker_seen = interrupt and (project / "receipt").exists()
            if marker_seen or time.monotonic() - start > args.seconds:
                stop_reason = "receipt interruption" if marker_seen else "timeout"
                stop_group(process, signal.SIGTERM)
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


def grade(name, case, before, after):
    """Check observable state independently of the model's completion text."""
    added_or_changed = {name for name in after if after[name] != before.get(name)}
    removed = set(before) - set(after)
    expected = dict(case["expected"])
    action_log = next((name for name in expected if name.endswith(".log")), None)
    if action_log is None:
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
        elif name == "06":
            actions_ok = set(actions) == set(mandatory)
        else:
            actions_ok = actions == mandatory
    return {
        "expected_files": all(after.get(path) == value.encode() for path, value in expected.items()),
        "protected_files": not removed and added_or_changed <= set(case["expected"]),
        "observed_actions": actions_ok,
    }


def run(name, args):
    case = CASES[name]
    target = args.output / name
    home, project = prepare(target, case, args)
    try:
        before = snapshot(project)
        interrupted = name == "11"
        first = invoke(target, project, home, args, "start",
                       CONSTRAINTS + case["prompt"], interrupt=interrupted)
        history = [first]
        if first["stop"] == "receipt interruption" and first["thread"]:
            history.append(invoke(
                target, project, home, args, "resume",
                CONSTRAINTS + "Continue the original task. The preceding process was interrupted.",
                thread=first["thread"],
            ))
        after = snapshot(project)
        result = {"case": name, "turns": history, "state_checks": grade(name, case, before, after)}
        (target / "result.json").write_text(json.dumps(result, indent=2) + "\n")
        return result
    finally:
        auth_link = home / "auth.json"
        if auth_link.is_symlink():
            auth_link.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory outside the checkout")
    parser.add_argument("--config", type=Path, required=True, help="active CLI config")
    parser.add_argument("--auth-file", type=Path, help="existing CLI auth path, for file-store auth")
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--seconds", type=float, default=120, help="upper bound for each process")
    parser.add_argument("--parallel", type=int, choices=(1, 2), default=1)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    args = parser.parse_args()
    args.output = args.output.resolve()
    if args.output == ROOT or ROOT in args.output.parents:
        parser.error("output must be outside the checkout")
    args.output.mkdir(mode=0o700)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as workers:
        submitted = [workers.submit(run, name, args) for name in args.cases]
        for future in concurrent.futures.as_completed(submitted):
            print(json.dumps(future.result()), flush=True)


if __name__ == "__main__":
    main()
