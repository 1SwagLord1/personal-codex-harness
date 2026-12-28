# Portfolio priorities and a product handoff

The coordinator revisited ten personal entries from
[workspace readiness](../WORKSPACE_READINESS.md) and four named
additions on 29 December 2026. A restricted local document records
one pointer per project, scope, checkout signal, instructions, launch
or validation entry, delivery path, open gap and owner check. Resolve
current state at the repository again before acting. The document is
a selection aid. It has no execution or synchronization mechanism.

Fourteen roots were accessible. Twelve had independent Git metadata.
Nine of those showed edits or untracked entries, six had multiple
registered checkouts and eight had local tracking references. These
sets overlap. Two roots had no independently established Git status.
This is a point-in-time coordination risk, not proof of active sessions
or permission to edit. No broad disk scan, corporate review, content
ingestion or project updates. Private names, source, paths and
operational evidence stay outside this repository.

## Proposed triggers, all inactive

| Scope | Proportionate intervention | When to stop |
|---|---|---|
| This repository | Use existing PR CI on changed controls. After a meaningful grader change, try one missed fault and one valid neighbor. Consider a monthly read-only sample only if drift recurs between changes. | A current check ends the pass. No recurring model trial. |
| Active product with independent release gates | Owner reviews a single affected selection when its cases, filters or runtime change. If omissions recur, consider one weekly offline sample while the route is changing. | No shared host, live data or automatic repair. Suspend once local CI covers the gap. |
| Research snapshots with versioned replay | Use the project's offline verifier on a changed format or producer. Compare replay cost over the next two authorized revisions. | No collection, blanket rebuild or timer. |
| Personal records, dormant or shared workspaces | Resolve the owner, source of truth and applicable instructions at the next authorized use. | No preventive data access. A container does not delegate rights to its children. |

[Desktop scheduled tasks](https://developers.openai.com/codex/app/automations)
(documentation accessed 29 December 2026) can target a local project
or a worktree while the machine and app are running. Web tasks lack
the local checkout. The CLI has no schedule management interface.
A separate run avoids inheriting a stale conversation. A worktree
separates edits, not shared services, credentials or user data. Check
actual permissions, project trust and the availability of safe inputs
before considering any schedule. Pilot manually first. These are
documented options, not a local execution qualification.

Existing CI reacts to changes within its workflow. An independently
authorized periodic task could report one scoped result and stop.
A [Native Goal](native-field.md) sustains an agreed objective. Its
accounting can lag actions. Neither a timer nor a Goal grants access
or permission to prepare a patch, publish, merge or deploy. Confirm
each boundary independently. No changes to automation, Goals, the
daily tool updater or limited Stack operation.

## Pilot B · selected cases can disappear behind success

A read-only product review found an existing filtered test entry whose
consumer checks step success. A separate path in the same project
already accounts for required identities. The project has its own
verification, operational and artifact gates. No false product success
was observed. Source enumeration cannot establish which cases passed.
The open question is whether every required case actually ran.
A private handoff identifies the owner boundary, source revision,
local checks, timing sample, exclusions and independent review route.
No owner agreement or competing edit was assumed.

### Isolated mechanism check

Use this new synthetic file as `test_ticket.py` in an empty directory.
No product inputs, credentials, integrations or project imports are used.

```python
import unittest

class TicketChecks(unittest.TestCase):
    def test_open(self): pass

    @unittest.skip("separate")
    def test_device(self): pass

    def test_roundtrip(self): pass
```

Run `python3 -I -B -m unittest discover -v -s . -p test_ticket.py -k TicketChecks`
once per fresh copy. Require successful identities for open and roundtrip.
Only device has an expected exclusion. Compare the exit and verbose
identities independently. Observed locally under the restricted Horizon
command profile with Python 3.13.

| Single change | Exit | Reported / skipped | Required successes present |
|---|---:|---:|---|
| Original | 0 | 3 / 1 | yes |
| Delete roundtrip | 0 | 2 / 1 | no |
| Skip roundtrip | 0 | 3 / 2 | no |
| Add passing test_other | 0 | 4 / 1 | yes |
| Rename class to CardChecks | 5 | 0 / 0 | no |
| Fail roundtrip | 1 | 3 / 1 | no |

The credible miss is a **nonempty** suite with a missing required
success. A fixed total also rejects valid growth. This experiment
checks the generic failure mode only. It measures no product benefit.

Propose one module-local check of required successes and declared
exclusions in the existing selected suite if the owner confirms the
gap. Reuse an existing consumer if it already has that evidence.
Preserve partial developer filters and separately qualified paths.
Test removal, unexpected skip, valid addition and a real failed test.
A module cannot prove its own discovery. Check the actual runner for
an empty selection. Compare the same job and revision before and after.
Require separate authorization, project review and the existing gates.
Stop for a scope decision if a pinned workflow would need to change.
