# Proposed Autopilot Stack pilot

This is the original design. See the [completed local comparison](stack-results.md) for the outcome and the follow-up cleanup finding.

Use Personal Codex Harness itself. At inspection the working main was clean at
`df5bd8ff3313d2a114d77af8531cb2a53c92d25c`. Refresh the base and verify the
three conditions before starting. Use the same frozen revision in both
comparison arms. The working installation and other branches are outside the
task write sets. These are source-backed proposals. No pilot jobs were run.

| Task and write set | Existing gap and value | Independent acceptance |
| --- | --- | --- |
| **Verify installed plugin drift offline.** Own `scripts/verify-install.sh` if a focused fix is needed and the new `tests/test_verify_install.py`. | `.github/workflows/validate.yml:17` checks only shell syntax. The CLI compares the current source, exact main archive and installed cache. Add repeatable behavior coverage so release reviewers can distinguish a bare parse from a check that rejects ordinary drift. | Invoke the actual verifier using synthetic plugin bytes in a disposable local Git repository and cache. Use local command doubles for `codex plugin list` and the remote main lookup only. Matching source, catalog and cache pass. A stale revision and a same-version cache mismatch each fail for the stated reason. Restore the matching cache and show a subsequent pass. Preserve the fixture source and cache except for harness-controlled setup. |
| **Report unavailable maintenance history.** Own `scripts/maintain.py` and `tests/test_maintain.py`. | The documented passive `--status` path feeds the last text line directly to JSON decoding at `scripts/maintain.py:352–356`. Before the first check, an absent or empty file raises instead of telling the operator that no result exists. An invalid final record has no bounded diagnostic. Users need to distinguish unavailable results from a completed check. | Invoke the existing status path with a private temporary home. A valid last record still shows its time and component results. Missing, empty, malformed and wrong-shape final records (including empty results) return nonzero with an actionable diagnostic and no partial success output. Verify that every byte in the state directory is unchanged and no check/job is launched. The existing maintenance tests remain effective. |
| **Reconcile incomplete role installation.** Own `scripts/install-agents.sh` and `tests/test_install_agents.py`. | The installer stages and backs up the batch but publishes via a multi-source move at `scripts/install-agents.sh:46–55`. The current suite checks a late download failure and ordinary mixed replacement, not a filesystem failure partway through publication. A clear recovery message and a regression check reduce manual handling. | Extend the existing synthetic GitHub CLI fixture to inject an ordinary publication failure after one move. Require a nonzero result and no installed claim. Compare preserved backup bytes, observed destination, unrelated file and staging cleanup. Rerun at the same synthetic reviewed revision in the same fixture after the fault clears, then verify all six approved files, unchanged already-matching files, and preserved earlier recovery evidence. Add a fresh install with no backup. Recovery must reflect the observed subset, including absence of a backup. Keep the existing accepted-main and validation requirements. |

Each task has one source owner and a distinct test path. Each may be accepted
on its own with the other two absent. They share Git object storage, common
branch checks and review capacity. Keep direct edits to the common CI workflow,
skill contents, version, settings, policy source and role definitions outside
the experiment. Run the new verifier cases explicitly alongside the existing
branch checks. Consider adding its command to CI only after the experiment.
A need to change a common contract invalidates the independence premise for
the affected pair. Finish eligible work while the coordinator resolves it.

Use the [native capacity assessment](throughput.md) to check that this
allocation still fits. Do not mix parent and child model assignments across arms.

## Qualify the application through its current CLI

Keep test state under one private scratch root per task and arm. Record the
checkout tree, version and availability of Bash, Git, Python, Ruby and jq, the
fixture inputs and mapped command paths. The base was inspected locally. With a
temporary `HOME`, `python3 -I -B scripts/maintain.py --status` returned 1
with FileNotFoundError, IndexError and JSONDecodeError respectively for
absent, empty and malformed history. The valid case returned 0 and showed
the sample result. With a valid timestamp, a list in `results` printed
the time before an AttributeError and an empty object printed only the time
with exit 0. File contents were unchanged. The installer fault remains a
proposed experiment.

Start from the existing offline install and maintenance tests. Run each
entry point with an explicit temporary HOME, CODEX_HOME, TMPDIR and a controlled PATH.
Use a clean environment with local Git identity and no inherited credentials. The
substitutes represent GitHub metadata and the marketplace list, leaving
source comparison, parsing, backups and restoration with the actual scripts.
Execute their valid commands first to distinguish an unready harness from a
failed product outcome. Before claiming isolation, prove in a disposable environment that a known
fixture command runs but a synthetic outside-file read, write and connection
to a test listener fail. Check the same probes succeed from a control
outside the boundary. Never probe actual secrets. Use separate disposable
clones if shared Git metadata could be affected. A temporary home and
command doubles alone cannot enforce containment. This boundary is
unqualified. Defer fixture execution if the checks fail. Model access
and authorized GitHub delivery stay outside these offline fixtures.

Record stdout/stderr, exit status, file and mode comparisons, synthetic
revision and elapsed time. Inspect the observable effect through the intended
consumer. Save the minimal sanitized commands and evidence in the task
record. Recover state by rerunning the supported operation against the same
verified inputs only when the observed state permits it. Artificial failures
and case directories stay in scratch. After collecting evidence, remove only
the fixture trees and clean pilot worktrees owned by the experiment. Keep
unexpected state for inspection, and retain every task commit and review
receipt. Do not run installers against the working home or invoke maintenance
without `--status` during these checks.

## Compare execution methods

1. **Freeze the experiment.** Hold briefs, base, current approved model and
   settings, evidence, budget, CI and exact-revision reviewers constant.
   Decide the task order and randomize which arm starts first. Run the
   arms in separate windows. Keep prior solutions and reviews out of the
   other arm using fresh threads and [process-only trial settings](agents.md)
   for memory and hooks. Leave working settings alone. Inspect the inputs.
   Use a new checkout and scratch root per task and arm. Reserve the
   acceptance cases and the intended change boundary before seeing either
   patch. Track which arm started first, cache state, executor availability and
   overlapping demand. In a follow-up batch alternate order to test drift.
2. **Run two equivalent delivery paths after separate acceptance of the
   experiment.** The sequential arm advances one task through its full review
   and check pipeline before starting the next. The parallel arm starts at
   most two eligible task owners with native Codex sessions and isolated Git
   worktrees, preserving one reviewer independent of each author. The
   coordinator owns shared CI/review admission and checks the combined tree
   in an isolated worktree. The accepted project route determines who can
   approve. No worker integrates another worker's output. Start a third task
   when a measured capacity slot opens. The proposed boundary is reviewed
   PRs. The [user and ChatGPT](../AGENTS.md) retain independent review.
   A nonauthor agent may find defects but cannot confer project approval.
   Use fresh reviewers where possible and hide the arm label. Record
   reviewer order, prior exposure, waits and contention per arm.
3. **Keep the PR comparison honest.** For a full end-to-end comparison use a
   separately approved evaluation GitHub destination with the same workflow
   and review requirements in both arms. Otherwise compare both batches
   through isolated commits, exact-revision review and the same test suite,
   then follow only one approved batch through real PRs in the owning project.
   In that case the CI and reviewer waiting times from the real route are
   single-arm observations. Do not make duplicate public PRs just to fill a
   denominator. Freeze one shared comparison endpoint before either run.
   Rehearse the combined tree in both arms in the same landing order.
4. **Read back outcome and cost.** Count distinct accepted changes divided
   by batch elapsed time, from first assignment to the later of combined
   verification and the last qualifying review and check receipt. Report
   the local comparison separately if PR delivery was single-arm. Keep
   incomplete cases visible. Record task and batch wall time, queue versus
   execution time for CI and review, cumulative token and tool totals across
   writers, coordinator and reviewers, time spent fixing rejected work,
   additional checks, conflicts and integration rehearsal effort. Record
   operator actions and authority decisions by cause, and compare runner
   occupancy and memory/disk from existing counters. Use the dependencies and
   interval union to locate the critical path. Do not add concurrent seconds
   to estimate the user's wait.
5. **Accept cautiously.** Require the same three correct independently
   reviewable changes, with unchanged acceptance criteria and no unapproved
   writes, bypassed check or violated invariant. Any such violation fails
   qualification regardless of speed. The proposed thresholds are a batch
   taking at least 15% less time,
   at most 1.25 times the cumulative input plus output tokens (including
   cached input once), zero additional owner interventions and no new
   unresolved conflicts. Freeze the same time and token ceilings for both
   arms before execution using the available budget. Verify usage events
   for all roles. Missing totals, including inaccessible review usage,
   leave the cost test inconclusive. Keep an unfinished batch open. Report a null or
   stalled result if contention, rework or review erases the difference.
   A first batch assesses feasibility. Actual integration in Full Autopilot
   needs a separately approved exact-revision integration gate and tested
   stop/recovery behavior.
