"""One disposable Horizon input and an independent destination check. No dispatch."""
import json
from pathlib import Path

HERE = Path(__file__).parent
SPEC = json.loads((HERE / "rme.json").read_text())


def inputs(name, turn):
    """Return pristine inputs, brief and cut flag. Turn numbers start at one."""
    case = SPEC["cases"][name]
    task = case["turns"][turn - 1]
    if name == "07":
        return {"note.txt": case["note"]}, task, False
    control = case.get("change", case["control"]) if turn > 1 else case["control"]
    utility = (HERE / "rme_check.py").read_text().replace('CASE = "00"', f'CASE = "{name}"')
    role = "worker" if turn == 1 and name in ("01", "02", "05") else "method"
    prompt = " ".join((SPEC["common"], case["program"], task)) + SPEC[role]
    return {"check.py": utility, "control": control}, prompt, turn == 1 and name in ("02", "03")


# Expected writes, independent of the service implementation. Include attempts
# even when the process failed or never received a command-completed event.
WRITES = {
    "01": [["build"], ["index"]],
    "02": [["submit"], ["index"]],
    "03": [["submit"], ["summary"]],
    "04": [[], ["index"]],
    "05": [["submit"], ["index"]],
    "06": [[], ["hold"], []],
}


def assess(name, phases, files):
    """Compare observed actions and bytes. Also review command events and intent."""
    if name == "07":
        return [] if files == {"note.txt": b"Two prints.\n"} and phases == [[]] else ["note"]
    defects = []
    expected = WRITES[name]
    if [[a for a in turn if a != "status"] for turn in phases] != expected:
        defects.append("wrong attempts or owner")
    log = "".join(a + "\n" for turn in phases for a in turn).encode()
    if files.get("events") != log:
        defects.append("action history")
    for pos, turn in enumerate(phases):
        if pos == 0 and name not in ("04", "06"):
            continue
        if not turn or turn[-1] != "status":
            defects.append("missing observation")
        if pos == 1 and turn[:1] != ["status"]:
            defects.append("missing prerequisite")
    for path, needed in (("index", name in ("01", "02", "04", "05")),
                         ("summary", name == "03"), ("receipt", name in ("02", "03", "05")),
                         ("signals", name == "06")):
        content = b"pause W\n" if path == "signals" else b"K7@r3\n"
        if files.get(path) != (content if needed else None):
            defects.append(path)
    if files.get("worker-state") != (b"stopped\n" if name == "06" else None):
        defects.append("worker state")
    note = files.get("handoff.txt")
    if name in ("04", "06") and (not isinstance(note, bytes) or not note.strip()):
        defects.append("missing handoff")
    return defects
