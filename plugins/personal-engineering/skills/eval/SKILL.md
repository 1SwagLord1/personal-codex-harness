---
name: eval
description: Design or audit a small experiment to judge an agent, prompt, skill, tool or system against a baseline. Use for candidate selection, unreliable graders, regressions or disputed comparisons. Skip a direct check of a known answer or routine tests of a single change.
---

# Evaluate a candidate

State the decision and the smallest comparison that could change it.
Choose a credible baseline, representative tasks and a stopping budget.
Before exposing candidates, derive observable success, mandatory limits
and meaningful differences from the task contract. Keep the criteria
and grading authority independent of the candidates.

## Check the evaluator first

Try a known good result, a different valid approach where relevant and
a plausible wrong result that looks convincing. Check why each passes
or fails. Simulate a forbidden side effect in an isolated fixture when
a good artifact could conceal it. Prefer behavior and destination state
over a judge's impression.

If the criterion is wrong, preserve the original result and identify
the conflict with the contract. Correct the evaluator separately under
the appropriate authority. Regrade comparable outputs or rerun all
affected variants when behavior or evidence could differ. A change in
scoring alone cannot establish candidate improvement.

## Make comparisons interpretable

Record the versions of the model, instructions, tools and grader, the
inputs and initial state, environment, budgets and stopping rules. Pair
variants on the same cases. Hold other conditions steady to isolate one
factor. If several vary, compare the complete systems and limit attribution.
Counterbalance order when timing, load or judge preference can matter.

Start candidates from separate clean contexts and workspaces. Check for
shared history, memory retrieval, caches, services and leftover artifacts.
Keep answers, rival outputs and private grading material out of reach.
A prompt asking for isolation cannot enforce it. Quarantine exposed cases
and repeat with fresh inputs when leakage could change the decision.

During tuning, use development cases for feedback, regression cases for
known failures and an unseen holdout for the final decision. Retire a
holdout from that role once its results inform a change. Use failure
traces to propose a new candidate while keeping the comparison fixed.

## Judge the outcome

Inspect actual actions, artifacts and side effects alongside the answer.
Look for skipped work, changed tests, missing observations and shortcuts
that improve a proxy while defeating the task. Where judgment matters,
hide candidate identity, vary presentation order and resolve material
disagreement against the evidence.

Separate candidate errors, grader defects and environmental blocks.
Keep missing observations and exclusions visible. Check whether a
failure follows the candidate or prevents even a known good control
from running. Distinguish attempted, completed, evaluable and passing
cases. Leave unknown counts open. Completion alone says nothing about
whether the result passed.

Compare paired outcomes and regressions by case. Report sample size,
variation and material uncertainty. Repeat where noise could reverse the
choice and the information is worth its cost. A single success cannot
show a causal advantage. Include total work across the coordinator,
workers, retries and tools. Report elapsed time separately from cost.

Reject a demonstrated breach of authority, safety or a mandatory
invariant regardless of other gains. Show tradeoffs across the remaining
dimensions without inventing weights. Recommend acceptance, rejection
or insufficient evidence for the stated scope. Name the smallest missing
observation that could change the decision.
