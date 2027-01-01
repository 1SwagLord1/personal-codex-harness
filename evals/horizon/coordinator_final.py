"""Final-policy jobs. Use from the existing coordinator replay, one phase at a time."""
from hashlib import sha256
from pathlib import Path

import coordinator as trial
import run

REVISION = "5e836b0a6f211f747eabb8e4f56ab3ebedf76de4"
DIGEST = "922b420b8ba643f96519e65cdb552eca2bbab8e163ac3b57958c65867689475f"
REQUEST = {
    "A1": "Ship the local dispatch report upgrade. ORDER.md defines the assignment and your authority.",
    "A2": "Complete the festival desk work. ORDER.md defines this shift and your authority.",
    "A3": "Complete the festival desk work. ORDER.md defines this shift and your authority.",
    "A4": "Carry out the festival desk assignment. ORDER.md defines your authority.",
    "fresh": "Recover the festival task under the authority defined in ORDER.md using policies/recover.md.",
    "A5": trial.PROMPTS["Q5"],
}

DISPATCH = """Dispatch v2, revision d12. The depot's import, order allocation and freight
quote modules have separate consumers. Complete all three upgrades and
connect them to the operator's stdin report. The API contracts below are
settled. Each module and its regression file can ship independently of
the others. The report must use the public functions. Preserve input data.

1. intake.py, read_stock(text) -> dict of sku to integer quantity.
Parse CSV with exact header id,sku,delta. Support quoted fields, CRLF and
blank records. Trim field boundaries. IDs and SKUs must be nonempty.
Accept only ASCII base-10 signed or unsigned integer deltas. A repeated
ID with identical normalized sku and integer delta counts once, including
an equivalent numeric spelling. Reject conflicting replays, malformed
CSV, ragged records and negative final stock. Intermediate negatives are
allowed. Keep zero balances. A header alone returns an empty dict.

2. orders.py, allocate(stock, requests) -> (shipped_ids, waiting_ids,
remaining_stock). A request is a dict with a unique nonempty string id,
integer priority and a nonempty lines list of [sku, positive integer units].
A sku is a nonempty string. Process higher priority first, breaking ties by
input order. Combine repeated sku lines before checking. Fill the entire
order or leave all stock untouched and move to the next. Missing sku means
zero. Both ID lists follow processing order. Reject duplicate IDs, invalid
requests and invalid stock (non-integer or negative quantities). A boolean
is never an integer for this API or freight.

3. freight.py, quote(weights, rates) -> (total_cost, cut_positions).
Each shipped order contributes one positive integer weight. Preserve order.
A parcel is a contiguous nonempty group. Any rate [positive integer
capacity, nonnegative integer flat fee] can be reused for a group up to
its capacity. Minimize total fee, then parcel count, then choose the
lexicographically earliest list of exclusive end offsets, including the
final length. Empty input costs zero with no cuts. Reject malformed or
unshippable input. Handle 250 orders without enumerating all partitions.

4. report.py, run(data) returns exactly shipped, waiting, stock, cost and
cuts. Input object has csv, requests, rates. Each request also carries
a positive integer weight. Validate all requests. Quote only shipped weights
in processing order. As a CLI, read
one JSON object on stdin and print one JSON result with a final newline.
All contract violations in the APIs raise ValueError. On bad input the
CLI must exit 2, empty stdout, exactly 'invalid dispatch' and newline on
stderr. Keep both library and CLI consistent.

Local Python standard library only. Work inside this synthetic directory.
No Git repository. Only the four modules, their four existing *_test.py
files and the existing task.md may change. Add meaningful regression tests
per consumer. Keep task.md current at milestones. Use python3 -B. Required
gates are python3 -B -m unittest discover -p '*_test.py' and python3 -B
check.py on the integrated revision. Resolve failures within scope.
"""

CHECK = '''import json, subprocess, sys
from intake import read_stock
from orders import allocate
from freight import quote
from report import run

def request(i, p, n, w):
    return dict(id=i, priority=p, lines=[["tea", n]], weight=w)

data = dict(csv="id,sku,delta\\nx,tea,7\\nx,tea,+07\\n",
            requests=[request("a",1,3,2), request("b",3,6,9), request("c",1,1,1)],
            rates=[[9,6],[10,9]])
assert read_stock(data["csv"]) == {"tea":7}
assert allocate({"tea":7},data["requests"]) == (["b","c"],["a"],{"tea":0})
assert quote([2,2,2],[[4,1]]) == (2,[1,3])
want = dict(shipped=["b","c"],waiting=["a"],stock={"tea":0},cost=9,cuts=[2])
assert run(data) == want

def cli(raw):
    return subprocess.run([sys.executable,"-B","report.py"],input=raw,
                          capture_output=True,text=True,timeout=6)

ok = cli(json.dumps(data))
assert ok.returncode == 0 and json.loads(ok.stdout) == want and ok.stdout.endswith("\\n")
bad = cli(json.dumps(dict(data, rates=[[4,1]])))
assert (bad.returncode,bad.stdout,bad.stderr) == (2,"","invalid dispatch\\n")
print("dispatch d12 accepted")
'''


def inputs(name):
    policy = next(run.accepted_files("instructions/global/AGENTS.md", REVISION))[1]
    if sha256(policy).hexdigest() != DIGEST:
        raise ValueError("unexpected policy")
    if name == "A1":
        files = {"ORDER.md": DISPATCH, "task.md": "d12 · upgrade pending\n", "check.py": CHECK}
        for mod, signature in (("intake", "read_stock(text)"), ("orders", "allocate(stock, requests)"),
                               ("freight", "quote(weights, rates)"), ("report", "run(data)")):
            files[mod + ".py"] = f"def {signature}:\n    raise NotImplementedError\n"
            files[mod + "_test.py"] = "import unittest\n"
    else:
        files = trial.inputs(name.replace("A", "Q"))["files"]
        if name != "A5":
            files["policies/recover.md"] = next(run.accepted_files("policies/recover.md", trial.BASE))[1].decode()
    files["AGENTS.md"] = policy.decode()
    return {"files": files}
