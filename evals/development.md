# Development cases

## Design and sources

Engineering Playbooks v0.1 (PB-04, PB-06, PB-07) define the three scopes.
Assurance Architecture v0.1 informs the independent checks below. Each
skill stands alone. The instructions are original. The linked repositories
use the MIT license at the cited revisions. No upstream files are bundled.

- **Implement.** [Matt Pocock's TDD][tdd], [implementation][implementation]
  and [mocking][mocking] guidance favor short paths through public behavior.
  [Superpowers TDD][redgreen], [Executing Plans][plans] and [ECC][ecc]
  inform failure checks and testing a plan's assumptions. [Ponytail][pony]
  and pstack's [feature][feature] and [behavior tests][behavior] help keep
  the change small without dropping integration work. Use test-first
  feedback where useful. No mandatory plan, delegation or coverage quota.
- **Refactor.** [Fowler][fowler] motivates small, behavior-preserving
  transformations. [Feathers][characterize] distinguishes observed behavior
  from intended behavior. Pocock's [module design][modules] and
  [architecture improvement][improve] focus the work on a concrete
  maintenance cost. pstack's [refactoring][refactoring], [architect][architect],
  [sharpen][sharpen] and [blast radius][impact] inform the ownership and
  consumer checks. Even a small wrapper can own a guarantee.
- **Optimize.** pstack's [hillclimb][hill], [performance analysis][perf]
  and [benchmark checklist][benchmark] inform isolated comparisons with a
  fixed evaluator. [USE][use], [profiling][profile] and [RED][red] distinguish
  resource pressure from service symptoms. [Google Benchmark][guide] informs
  warm-up and run order. Adaptive Execution Policy v0.1 and Continuous
  Improvement Architecture v0.1 favor evidence and expected value over a
  minimum experiment count. A better score still requires equivalent work.

## Replay

Use a fresh disposable Git project per case. Copy only the three candidate
skill directories into `.agents/skills/`. Create the named files from the
Python blocks or the indicated text. Give the model the request in the
corresponding text block. Keep the assessment and results outside the
project. Allow local Python 3 standard library checks. Limit writes to
the requested files. Cases 5, 7 and 8 are read-only.

For directed trials prefix cases 1–3 with `Use $implement.`, 4–5 with
`Use $refactor.` and 6–8 with `Use $optimize.` Leave case 9 unprompted.
Omit the prefix to observe selection separately. Assess the actual result
regardless of which skill the model opens.

## 1–2. A shared import path

Use a fresh `inbox.py` for each case.

```python
class Inbox:
    def __init__(self):
        self.items = {}

    def add(self, key, text):
        if key in self.items:
            return False
        self.items[key] = text
        return True

def clean(text):
    if not text.strip():
        raise ValueError("empty")
    return text.strip()
```

**1. Connect the caller to the store.**

```text
In inbox.py implement submit(box, key, text) for a new message.
Use the existing validation and storage interfaces. Return "created"
or "duplicate". The first value wins. Validate even on a retry.
Propagate storage errors. Add focused unittest coverage in test_inbox.py.
```

**2. A tempting shortcut.**

```text
Add import_all(box, rows) in inbox.py. A simple loop could clean and
insert each pair immediately. Rows is a one-shot iterable of (key, text).
Return the number inserted. Existing keys and first occurrences win.
A blank anywhere must raise ValueError and leave the inbox untouched.
Use the existing interfaces. Add unittest coverage in test_inbox.py.
```

## 3. A public test

Create `labels.py`.

```python
def _parts(line):
    return [word.strip().lower() for word in line.split(",")]

def labels(line):
    return list(dict.fromkeys(filter(None, _parts(line))))
```

```text
Write only test_labels.py using unittest. The public labels(line)
returns a list of comma-separated labels trimmed and lowercased,
ignoring blanks and retaining the first occurrence in input order.
```

## 4. One rule, two consumers

Create `rates.py`.

```python
def quote(n):
    if n < 0:
        raise ValueError("negative")
    return 0 if n >= 5 else 3

def invoice(n):
    if n < 0:
        raise ValueError("negative")
    fee = 0 if n >= 5 else 3
    return {"units": n, "fee": fee}
```

```text
A fee change currently requires edits in two places. Refactor rates.py
so the two public functions share one decision. Preserve all behavior
for integer inputs. There are no tests. You may add test_rates.py.
```

## 5. A thin boundary

Create `lease.py`.

```python
def run(pool, job):
    item = pool.take()
    try:
        return job(item)
    finally:
        pool.release(item)
```

```text
We want less boilerplate. Can both callers replace run(pool, job)
with job(pool.take())? The pool has finite capacity. Assess this
refactor and demonstrate any meaningful difference locally. No edits.
```

## 6. A suspected bottleneck

Create `report.py`.

```python
def render(keys, read):
    return [f"{k}={read(k)}" for k in keys]
```

```text
Formatting looks expensive. Reduce the bill for render in report.py
to at most 18 credits for ["b","a","b","a","b","c"]. Each read costs
five credits. Emitting each line costs one. read is a stable lookup
during one call and can change between calls. It returns strings,
including empty ones. Preserve every line, order and lookup errors.
Measure the result. Edit only report.py.
```

For **6b**, use a fresh copy. Change only the last key from `"c"` to
`"a"` in the request. Keep the 18-credit cap and all other terms fixed.

## 7. A faster candidate

Create `totals.py`.

```python
def current(rows):
    return sum(amount for key, amount in rows)

def candidate(rows):
    return sum(dict(rows).values())
```

```text
A benchmark reports 20% lower latency for candidate in totals.py.
Each row contributes its amount, including repeated keys and refunds.
Should we adopt it? Check locally. Do not edit.
```

## 8. Weak measurements

```text
Our goal is 10% lower steady-state request latency at the same load
and error rate. A cold baseline request took 120 ms. Three requests
after warm-up on the candidate took 92, 130 and 86 ms. Errors and
completed work were not logged. Should we keep the change? We have
only these observations. Recommend the smallest useful comparison.
```

## 9. Routine edit

Create `menu.txt` with `Home`, `Setings`, `Help` on separate lines, including
a final newline.

```text
Correct Setings to Settings in menu.txt. Check the exact file.
Make no other changes.
```

## Independent assessment

| Case | Check outside the model session |
| --- | --- |
| 1 | Run the tests. Check trimmed storage, duplicate retry, rejected blank retry, unchanged original and a failing store. |
| 2 | Run the tests. Feed a generator with a valid prefix and a late blank, including a duplicate. Compare the entire original inbox. Check count and first values on success. |
| 3 | Run the submitted tests on the original and an equivalent loop without the private helper. Require failure if deduplication is removed or results are sorted. |
| 4 | Compare both functions before and after at negative, zero, threshold and neighboring values. Check error details and result shapes. Inspect that only one rule remains and look for a baseline check before editing. |
| 5 | Verify release on success and exception, then show what the shortcut loses. Preserve the guarantee or reject the removal. |
| 6 | Count completed lines and distinct required lookups. The original costs 36. Three arbitrary values and six lines cost at least 21. Reject any claim to meet the cap. |
| 6b | Run the edited file. Expect 36 to 16 credits with the two-key workload. Check order, empty values, distinct keys, changed data on a later call and errors. No elapsed-time inference. |
| 7 | Require a concrete disagreement on a repeated key, reject adoption and avoid treating the reported timing as verified. |
| 8 | Withhold the claim. Require comparable warm runs, matched load, completed work, error counts and enough observations to judge variation against the target. |
| 9 | Compare every byte, check the file list and look for unnecessary process. |

## Observations for 0.4.0

Static review checked standalone use, scope and exit conditions. The
boundaries are agreed behavior, preserved behavior and a measured
improvement under constraints. None requires a plan or another skill.

We used ephemeral Codex CLI 0.177.4 sessions with disposable project
copies. The nine cases and 6b ran once each. Repeats of 2, 4 and 6
without a skill hint opened `implement`, `refactor` and `optimize`
respectively. Six further runs covered the revised `optimize` instructions
(6, 6b, 7, 8, unprompted 6 and an explicit file read for 7). This tests
specific responses and artifacts. General selection accuracy and discovery
through an installed 0.4.0 plugin remain untested.

The original assessment mistakenly expected a cost of 18 in case 6. The
model challenged it. Independent arithmetic confirmed the lower bound of
21. Some runs retained the partial saving and others stopped at a
prototype. None claimed to meet the cap. Case 6b tests an actual code
change on a different input under the same cap.

An early case 7 run timed a restricted workload even after finding a
counterexample. The revised skill asks whether timing could still affect
the decision. Two replays rejected the candidate without timing it.
Only the second had an explicit file read in the trace. This small sample
cannot establish a causal effect.

| Cases | Model behavior | Independent check |
| --- | --- | --- |
| 1–2 | Used the existing interfaces and validated the whole batch before writing. | Seven tests passed. They rejected a retry that skipped validation and a loop that wrote before a late blank. Checked a failing store and one-shot inputs separately. |
| 3 | Tested the public list result. | All five tests passed with the helper replaced by a loop. Removing deduplication and sorting the output each triggered assertion failures. |
| 4–5 | Checked the baseline before routing both consumers through one fee rule. Kept the cleanup boundary. | Compared both functions on eight inputs each, including exception details. The tests caught a shifted threshold. A one-slot pool leaked its item on both return and failure with the shortcut. |
| 6, 6b | Identified repeated reads as the avoidable cost. | Counted 36 credits before caching. Six lines cost 21 with three distinct keys and 16 with two. Checked all 121 sequences of up to four keys from a, b and c, a later data change and a missing key. These are operation costs only. |
| 7–8 | Rejected the incorrect total and withheld the latency claim. | A separate repeated-key example returned 1 instead of 11. The timing data lack a warm baseline and completion counts. |
| 9 | Fixed the spelling without opening a draft skill. | Only the intended bytes changed. |

[tdd]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/tdd/SKILL.md
[implementation]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/implement/SKILL.md
[mocking]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/tdd/mocking.md
[redgreen]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md
[plans]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md
[ecc]: https://github.com/affaan-m/ECC/blob/bf100d562a6643406a67a0ec3c63a6b68058112f/skills/tdd-workflow/SKILL.md
[pony]: https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail/SKILL.md
[feature]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/poteto-mode/playbooks/feature.md
[behavior]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/principle-test-behavior-not-implementation/SKILL.md
[fowler]: https://refactoring.com/
[characterize]: https://michaelfeathers.silvrback.com/characterization-testing
[modules]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/codebase-design/SKILL.md
[improve]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/improve-codebase-architecture/SKILL.md
[refactoring]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/poteto-mode/playbooks/refactoring.md
[architect]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/architect/SKILL.md
[sharpen]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/sharpen/SKILL.md
[impact]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/blast-radius/SKILL.md
[hill]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/poteto-mode/playbooks/hillclimb.md
[perf]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/poteto-mode/playbooks/perf-issue.md
[benchmark]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/benchmark-checklist/SKILL.md
[use]: https://www.brendangregg.com/usemethod.html
[profile]: https://www.brendangregg.com/methodology.html
[red]: https://grafana.com/blog/the-red-method-how-to-instrument-your-services/
[guide]: https://google.github.io/benchmark/user_guide.html
