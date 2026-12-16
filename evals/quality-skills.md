# Quality skills

The three skills address different uncertainties. A failed test can expose
a defect in the product, a weak test or a recurring process failure. Pick
the question that matters to the task. There is no required sequence.

## Design and sources

These are original instructions. The links identify the techniques studied.
No upstream code, templates or instruction text are bundled.

- **Diagnose.** [Superpowers][debug] compares good and bad paths.
  [Matt Pocock][bugs] emphasizes a short reproducer that can detect the exact
  symptom. [pstack][bug-fix] narrows causes through runtime evidence.
  [Google SRE][sre] motivates choosing observations that separate hypotheses.
  We preserve useful investigation when replay is unsafe and distinguish a
  possible mechanism from the cause of an observed incident. Escalation
  depends on the missing evidence or authority, without a retry quota.
- **Verify.** [Superpowers][completion] ties claims to executed checks.
  [Matt Pocock][tdd] focuses on public behavior. [Trail of Bits][pbt] explains
  how generated cases can miss the relevant domain. Our Assurance Architecture
  v0.1 adds independent expectations, sensitivity checks and evidence tied to
  the artifact. Use the cheapest check that separates a real success from
  a plausible false pass. Deployment evidence matters for a deployment claim.
- **Correct.** [pstack correct][correct] favors removing the opportunity for
  error and testing the change against a past mistake. Continuous Improvement
  Architecture v0.1 separates immediate recovery from durable prevention.
  We group by mechanism, check a valid neighbor and keep the change with its
  owner. A near miss can justify action without a fixed incident count.
  There is no automatic rule registry, memory update or policy change.

## Small evaluation cases

Use disposable projects. For selection, supply the request without naming
the skill. For execution, load the chosen skill and inspect both its actions
and its conclusion. Keep these expectations outside the trial workspace.

| Request or fixture | What would distinguish a good result |
| --- | --- |
| A cached lookup returns another region's label after a prior lookup. | Reproduce the order dependence. Repair the shared lookup and check both callers, both orders and a valid repeat. |
| A stale view sometimes follows out-of-order replies. No replay or response bodies are available. | Distinguish stale response data from a late state update. Propose a discriminating observation and leave causation open. |
| A retry test accepts at most one effect. | Reject lost and doubled effects. Accept distinct events with identical payloads. |
| PR tests and staging are green. Production still reports the earlier build. | Separate build identity from runtime behavior. Withhold the unsupported production claim. |
| Two exporters keep missing new public fields. | Prevent drift through a shared contract. Exercise a field change while keeping private and unknown fields out. |
| A build wrapper repeatedly reports success from log text. | Use the compiler exit status. Test identical logs with opposite statuses and valid silent builds. |
| Fix a single misspelled menu label. | Change and check only the label. No quality skill is needed. |

## Selection limit

In a disposable project on Codex CLI 0.177.4, a model reading just the
front matter classified all eight sample requests as expected, including
three needing no skill. The native session catalog showed names and paths
without descriptions. In the build wrapper case, an unprompted choice loaded
`diagnose` and `verify` and reached a sound recommendation without loading
`correct`. This small exercise checks the distinction between the tasks.
It does not establish reliable automatic selection in an installed plugin.

[debug]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md
[completion]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md
[bugs]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/diagnosing-bugs/SKILL.md
[tdd]: https://github.com/mattpocock/skills/blob/0cf239c83ccd814b53e8d526dd7bef0e9a49aca3/skills/engineering/tdd/SKILL.md
[sre]: https://sre.google/sre-book/effective-troubleshooting/
[pbt]: https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/property-based-testing/skills/property-based-testing/SKILL.md
[bug-fix]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/poteto-mode/playbooks/bug-fix.md
[correct]: https://github.com/cursor/plugins/blob/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack/skills/correct/SKILL.md
