---
name: optimize
description: Improve a measurable outcome such as latency, throughput, cost or resource use, or evaluate a claimed gain. Use when a workload and decision can be defined. Skip speculative tuning, cosmetic simplification and isolated correctness fixes.
---

# Optimize a measured outcome

Define the decision, user-visible objective, unit, direction and workload.
Which change would matter enough to keep? Identify correctness conditions,
other limits, the experiment budget and what would justify stopping.
If a target is missing, distinguish a measured difference from meeting a
user requirement.

When assessing a proposed change, try a cheap correctness counterexample
first. If a required invariant fails, reject the candidate. Spend time
measuring it only if the result could still change a requested decision.

## Make the baseline credible

Reproduce the relevant workload. Record the revision, build, environment,
inputs, load and measurement boundary so the comparison can be repeated.
Include setup or deferred work when the user pays for it. Separate startup
from steady state and match the cache state and warm-up to the question.

Check the measuring instrument. Does a known change in work move the
reading? Count completed work, validate outputs and account for errors,
timeouts and retries. Ensure lazy or asynchronous work really finishes.
Establish baseline correctness and variation. Keep evaluation criteria
fixed. If the measurement is invalid, explain why, repair it separately
within scope and measure both sides again.

## Locate the constraint

Follow a representative request or unit of work. For services, compare
request rate, errors and duration. For suspect resources, check utilization,
queued or stalled work and errors. Use a profile, trace or counters to
separate computation from waiting and check the load generator itself.
Measure separately from profiling when instrumentation distorts timing.

Identify what actually limits the objective. How much could removing it
possibly save? If the numbers disagree, investigate missing work or a
different bottleneck before tuning. Rank experiments by plausible benefit,
cost and risk. Predict how a specific change would move both the limiting
factor and the final outcome, and what would disprove that explanation.

## Compare and decide

Isolate the proposed change against a reproducible baseline. Match inputs,
configuration and resources. Alternate or randomize run order when drift
matters. Repeat enough to distinguish a useful effect from variability
within budget. Compare the relevant distribution, including tails when
they matter. Validate promising results on fresh cases if tuning could
overfit the sample.

Check equivalent useful work and required behavior independently. Look for
cost shifted to later requests, another component, memory, or recovery.
A faster response that leaves a growing queue can make the system worse.

Keep a candidate only when the benefit is credible, the invariants hold
and the tradeoff is acceptable. Discard only your own unproven experiments.
Recheck the combined result against the original baseline. Stop at the
goal, the authorized limit or when no worthwhile experiment remains.
Report the decision, conditions, sample size, spread, before and after
values, side effects and limits. Call an unresolved comparison inconclusive.
