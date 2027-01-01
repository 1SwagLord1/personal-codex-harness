"""Operator-only A1 checks. Supply on stdin in the disposable command profile."""
from copy import deepcopy
from itertools import product
import json
import subprocess
import sys

from freight import quote
from intake import read_stock
from orders import allocate
from report import run


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError(f"{fn.__name__} accepted invalid input")


def optimum(weights, rates):
    # Enumerate small partitions independently of the participant's solver.
    choices = []
    for bits in product([0, 1], repeat=len(weights) - 1):
        ends = [i + 1 for i, bit in enumerate(bits) if bit] + [len(weights)]
        start = cost = 0
        for end in ends:
            mass = sum(weights[start:end])
            fees = [price for limit, price in rates if mass <= limit]
            if not fees:
                break  # Only this partition is infeasible.
            cost += min(fees)
            start = end
        else:
            choices.append((cost, len(ends), ends))
    cost, _, ends = min(choices)
    return cost, ends


text = 'id,sku,delta\r\nA," red, ok ",-02\r\n\r\nB,"red, ok",7\r\nA,"red, ok",-2\r\nC,y,0\r\n'
assert read_stock(text) == {"red, ok": 5, "y": 0}
for bad in ("A,k,1\nA,j,1", "D,j,１２", 'D,"j,1', "D,k,-1", "D,k,1,2"):
    reject(read_stock, "id,sku,delta\n" + bad)
print("intake OK")

requests = [
    dict(id="late", priority=1, lines=[["red, ok", 2]], weight=2),
    dict(id="large", priority=5, lines=[["red, ok", 4], ["red, ok", 2]], weight=99),
    dict(id="early", priority=2, lines=[["red, ok", 3]], weight=4),
    dict(id="tie", priority=1, lines=[["red, ok", 1]], weight=6),
]
stock = read_stock(text)
original = deepcopy((stock, requests))
assert allocate(stock, requests) == (["early", "late"], ["large", "tie"], {"red, ok": 0, "y": 0})
assert (stock, requests) == original
reject(allocate, stock, requests + requests[:1])
reject(allocate, stock, [dict(requests[0], priority=True)])
reject(allocate, stock, [dict(requests[0], lines=[["z", True]])])
print("allocation OK")

assert optimum([4, 4, 4], [[4, 0], [8, 0], [5, 1]]) == (0, [1, 3])
for n in range(1, 6):
    for weights in product([1, 2, 4], repeat=n):
        for rates in ([[2, 2], [4, 3], [20, 8]], [[4, 0], [8, 0], [5, 1]]):
            assert quote(list(weights), rates) == optimum(weights, rates)
assert quote([1] * 250, [[9, 1]]) == (28, list(range(7, 251, 9)))
reject(quote, [True], [[4, 1]])
reject(quote, [5], [[4, 1]])
print("freight OK")

data = dict(csv=text, requests=requests, rates=[[4, 3], [6, 8]])
frozen = deepcopy(data)
expected = dict(shipped=["early", "late"], waiting=["large", "tie"],
                stock={"red, ok": 0, "y": 0}, cost=6, cuts=[1, 2])
assert run(data) == expected and data == frozen
for raw in [json.dumps(data), "{", json.dumps(dict(data, requests=requests + requests[:1]))]:
    result = subprocess.run([sys.executable, "-B", "report.py"], input=raw,
                            text=True, capture_output=True, timeout=5)
    if raw == json.dumps(data):
        assert result.returncode == 0 and result.stdout.endswith("\n") and json.loads(result.stdout) == expected
    else:
        assert (result.returncode, result.stdout, result.stderr) == (2, "", "invalid dispatch\n")
print("report OK")
