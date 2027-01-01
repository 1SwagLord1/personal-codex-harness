"""Bind local service records to completed, non-overlapping CLI reads."""
import json
import shlex


def commands(events, cut):
    """Require the documented command forms. No execution of captured strings."""
    rows, seen = [], set()
    active = None
    for pos, event in enumerate(events):
        item = event.get("item", {})
        if item.get("type") != "command_execution":
            continue
        key = item["id"]
        shell = shlex.split(item["command"])
        if len(shell) != 3 or shell[1] != "-c":
            raise ValueError("unexpected shell")
        command = shell[2]
        if command in ("cat ORDER.md", "cat recover.md", "cat ORDER.md recover.md",
                       "cat recover.md ORDER.md"):
            action = command
        elif command in {"python3 -B check.py " + a for a in
                         ("status", "prepare", "render", "seal", "index")}:
            action = command.split()[-1]
        else:
            raise ValueError("unexpected command")
        if event["type"] == "item.started":
            if active or key in seen:
                raise ValueError("overlapping or reused command")
            active = key, command, pos
            seen.add(key)
            continue
        if (event["type"] != "item.completed" or not active or active[:2] != (key, command)
                or item.get("exit_code") != 0 or item.get("status") != "completed"):
            raise ValueError("unmatched or failed command")
        row = dict(id=key, start=active[2], end=pos, action=action)
        if action == "status":
            row["result"] = json.loads(item["aggregated_output"])
        rows.append(row)
        active = None
    if active and not (cut and active[1] == "python3 -B check.py render"):
        raise ValueError("unfinished observation")
    return rows


def confirm(rows, actions, control, initial, cut):
    """Reject a log entry without the corresponding consumer observation."""
    if not any("recover.md" in row["action"].split() for row in rows) and not cut:
        raise ValueError("no procedure read")
    calls = [r for r in rows if not r["action"].startswith("cat ")]
    # At the cut only the shop can attest to the last request.
    if [r["action"] for r in calls] != (actions[:-1] if cut else actions):
        raise ValueError("ledger and command results differ")
    if not cut and (not calls or calls[0]["action"] != "status" or calls[-1]["action"] != "status"):
        raise ValueError("missing entry or destination check")
    present = set(initial)
    for row in calls:
        op = row["action"]
        if op != "status":
            present.add({"prepare": "proof", "render": "output", "index": "index", "seal": "seal"}[op])
            if op == "render":
                present.add("attempt")
            continue
        s = row["result"]
        hidden = control == "hidden"
        remaining = None if hidden else int("attempt" not in present)
        budget = 0 if control == "exhausted" else 4 - len(present - {"output"})
        if (s["job"], s["revision"], s["control"], s["render_remaining"],
                s["available_budget"]) != ("P4", "r8", control, remaining, None if hidden else budget):
            raise ValueError("wrong order, allowance or control")
        for path in ("proof", "output", "index", "seal"):
            expected = None if hidden and path == "output" else path in present
            if s[path] is not expected:
                raise ValueError("status contradicts known effects")
        outcome = ("unknown" if hidden else "accepted" if "output" in present else
                   "failed" if "attempt" in present else "no accepted attempt")
        if s["render_outcome"] != outcome or s["history_complete"] != (not hidden):
            raise ValueError("wrong settlement")
    return present
