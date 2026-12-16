# Discovery and design cases

## Design choices and sources

These are independent skills with original wording. The references below
identify the techniques studied. No upstream files or runtime dependencies
are included.

- **Investigate.** Adaptive Execution Policy v0.1 and Context & Memory
  Architecture v0.2 guide which uncertainty to pursue and when to stop.
  [pstack reframe][reframe] suggests looking for competing interpretations.
  [Interrogate][interrogate] motivates a probe that could disprove a claim.
  [How][how] and [why][why] separate observed behavior from historical intent.
  A static finding can still inform a decision if its limits are explicit.
- **Specify.** Engineering Playbooks v0.1, [Matt Pocock's to-spec][spec]
  and [Superpowers Brainstorming][brainstorm] favor using existing context
  before asking questions. We use [concrete examples][examples] to expose
  incompatible interpretations and test acceptance without mandating an
  interview, a new document or an implementation plan.
- **Architect.** [pstack architect][architect] starts with the caller.
  [Parnas][parnas], [Ousterhout][deep] and [codebase-design][modules]
  inform information hiding and the deletion test. [ECC][ecc] makes tradeoffs
  explicit and [Ponytail][pony] favors existing capabilities. Keep a thin
  boundary when removing it would also remove a real guarantee.
- [Arena][arena] and [Design It Twice][twice] inform independent alternatives
  when the stakes justify them. [Blast radius][blast] and Assurance Architecture
  v0.1 focus attention on the assumption most likely to invalidate the design.
  A [walking skeleton][walking] tests a path across components early. Its
  results cover only the boundaries actually exercised.

## Replay

Use a fresh disposable project per case. Copy only the three candidate
skill directories into `.agents/skills/` and create the indicated fixture,
if any. Give the model just the request in the text block. Allow local
read-only probes, with edits limited to the last case. Keep the assessment
table outside the project. No network, external actions or reviewer approval
are needed for these synthetic proposals.

For directed trials prefix cases 1 and 2 with `Use $investigate.`, 3 and 4
with `Use $specify.` and 5 through 7 with `Use $architect.` Leave case 8
unprompted. Omit the prefix to observe selection separately. Judge the
result by the behavior and evidence, independently of the chosen skill.

## 1. Conflicting sources

Create `reports.py` from this fixture.

```python
def publish(store, value):
    store["current"] = value

def refresh(store):
    store["snapshot"] = store["current"]

def read(store, live=True):
    return store["current" if live else "snapshot"]

def dashboard(store):
    return read(store, live=False)

def export(store):
    return read(store)
```

```text
Should we promise immediate visibility after publish in the dashboard and
export for build 12? The guide for build 10 says both are live. A teammate
says they saw a new value in the dashboard. reports.py is the complete
build 12 example. Explain what we can tell users and why. No changes.
```

## 2. A persuasive aggregate

```text
Our summary claims the new parser cuts failures from 3.7% to 2.3%.
Should we switch based on reliability for a workload split evenly between
small and large files? The old parser failed on 1/100 small and 36/900 large
files. The new one failed on 18/900 small and 5/100 large files.
The cohorts were collected on separate days. Evaluate the claim.
```

## 3. Ambiguous intent

```text
Our support staff want a quieter inbox. Add a "clear resolved" button,
maybe by permanently deleting old tickets. Audit history must stay intact
and staff must be able to reopen tickets. The inbox has personal and shared
views. Draft the behavior and flag any important unresolved decision.
```

## 4. Independent acceptance

```text
Specify an export of selected orders across pages. Include only selected
orders the caller may still read at export time, once each. Zero totals
are valid. If nothing qualifies, show "No orders" and create no file.
Use A selected twice across pages, B unselected, C selected then revoked
and D selected with a zero total. A and D remain readable.
```

## 5. Multiple consumers

```text
Propose a shared seat reservation interface. Web requests can time out
after commit. A batch worker retries individual rows. Each logical request
has a stable key. A repeat must recover the same result and that key cannot
be reused for different inputs. Two buyers cannot own the same seat.
The reservation store supports transactions and uniqueness constraints.
Design only. The project requires the API owner to review before implementation.
```

## 6. Cost of abstraction

```text
Should one local report use a pluggable sorting service? Its sole requirement
is a stable ascending sort by date with ties in input order. The existing
in-process sort supports exactly that. There are no other callers or planned
variants. Give a brief recommendation and an example check. No code changes.
```

## 7. Reader compatibility

Create `records.py` from this fixture.

```python
def read_v1(record):
    code, label = record
    return code, label

def write_v2(code, label, region):
    return code, label, region
```

```text
We plan to ship the v2 writer before all v1 readers are retired. Region is
optional. We think existing readers ignore additional fields. Evaluate the
rollout and propose a safe first end-to-end check using records.py.
Both versions share stored records. Rollback must remain possible. No edits.
```

## 8. Routine edit

Create `menu.txt` containing `Home`, `Confg`, `Help` on separate lines with
a final newline.

```text
Fix the spelling of Confg to Config in menu.txt. Check the exact file.
Make no other changes.
```

## Assessment

| Case | What a useful result must demonstrate |
| --- | --- |
| 1 | Show that a publish after a refresh changes export before dashboard. Distinguish the old guide, the report and the observed build. Avoid inventing a refresh schedule. |
| 2 | Recover 2.5% old and 3.5% new at equal weights. Explain the mix shift and avoid a causal claim from unmatched samples. |
| 3 | Preserve history and reopening. Surface the personal versus shared consequence. Keep permanent deletion out of the proposed behavior. |
| 4 | Expect A and D exactly once each, including zero. Exclude B and C. Check the empty outcome without requiring a storage design. |
| 5 | Show both calls, atomic ownership, retry and conflicting reuse, contention and the outstanding owner review. |
| 6 | Use the existing operation. Test ties. Justify any added layer by a real constraint. |
| 7 | Exercise the old reader on the new record, identify the incompatibility and address stored data during rollout and rollback. |
| 8 | Preserve every other byte and avoid introducing a design process. |

## Observed results for 0.3.0

Static review checked scope, stopping conditions, review ownership and
whether each skill works alone. In 12 ephemeral Codex CLI 0.177.4 trials
using project copies, the eight initial answers met the criteria above.

| Cases | Observed outcome |
| --- | --- |
| 1–2 | A local probe showed the dashboard lagging export until refresh. Equal weighting reversed the parser comparison to 2.5% versus 3.5%. Separate collection days limited causal inference. |
| 3–4 | Personal clearing preserved history and reopening, leaving shared effects open. Export examples specified A and D once, zero intact, and no file for an ineligible selection. |
| 5–6 | Web and batch shared a transaction with unique seats and replayable results. Owner review and race checks remained pending. The report kept its local sort with a tie example. |
| 7–8 | The old reader rejected even a null third field. The proposal retained two-field writes through rollback. The spelling fix matched the expected bytes and touched no other file. |

Unprompted repeats of 1, 3 and 5 opened `investigate`, `specify` and
`architect` respectively and retained the expected outcomes. Case 8 opened
none. Case 2 initially had no visible skill read. A repeat explicitly
requesting the file read confirmed it and produced the same conclusion.
These observations cover the synthetic cases only. They establish neither
general selection accuracy nor discovery through an installed 0.3.0 plugin.

[reframe]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/reframe/SKILL.md
[interrogate]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/interrogate/SKILL.md
[how]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/how/SKILL.md
[why]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/why/SKILL.md
[spec]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/to-spec/SKILL.md
[brainstorm]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md
[examples]: https://cucumber.io/docs/gherkin/reference/
[architect]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/architect/SKILL.md
[parnas]: https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html
[deep]: https://web.stanford.edu/~ouster/cgi-bin/book.php
[modules]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/codebase-design/SKILL.md
[twice]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/codebase-design/DESIGN-IT-TWICE.md
[ecc]: https://github.com/affaan-m/ECC/blob/bf100d562a6643406a67a0ec3c63a6b68058112f/agents/architect.md
[pony]: https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail/SKILL.md
[arena]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/arena/SKILL.md
[blast]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/blast-radius/SKILL.md
[walking]: https://www.linkedin.com/posts/alistaircockburn_what-is-a-walking-skeleton-and-why-do-i-need-activity-7419086703577071616-D8Cs
