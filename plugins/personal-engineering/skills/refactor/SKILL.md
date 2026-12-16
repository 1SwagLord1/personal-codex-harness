---
name: refactor
description: Improve an existing structure while preserving observable behavior. Use for tangled responsibilities, duplicated rules or risky legacy changes. Skip cosmetic cleanup, intentional behavior changes and unrelated redesign.
---

# Refactor around a specific difficulty

Name a change that is harder than it should be. Trace where a maintainer
has to repeat a decision, synchronize state or understand a private
protocol. Choose a bounded improvement and say how the next such change
would become easier.

## Establish what must survive

Identify affected callers and what they can observe, including errors,
ordering, side effects and any promised timing or resource limits. Check
for consumers outside direct references, such as saved data, queued work,
plugins and older clients.

Run the relevant checks on the original. Before a risky move across a gap
in coverage, exercise the current public path with representative inputs.
Capture the consequential result and effects, including a boundary or
failure that could change silently. Control incidental variation such as
clock time without hiding meaningful differences.

A characterization records what happens today. Compare surprises with
the agreed contract. Isolate suspected bugs for a separate decision.
If the proposed improvement requires a public contract change, identify
it explicitly and follow the project's ownership, review and migration
rules before proceeding with that change.

## Move the responsibility

Distinguish a shared rule from similar code that should evolve separately.
Give each fact one authoritative owner. Derive other views where practical.
Keep decisions that change together behind a boundary callers can use
without reconstructing the rule.

Try removing a layer in a small example. Where would its guarantees go?
A thin wrapper may enforce cleanup, isolation or compatibility. Remove it
only if those properties survive without spreading new obligations to
callers. Delete obsolete paths once their consumers have moved and any
required rollback window has closed.

Where risk warrants it, separate a move from a rewrite. Make one change
whose effects you can isolate, check the same examples and narrow any
difference before building on it. Keep mixed versions working during a
transition when they must coexist.

## Demonstrate the improvement

Compare the same public observations before and after, including affected
integration paths. Explain any remaining uncertainty. Revisit the original
maintenance task and show which decisions now have a single home, which
dependencies disappeared or what a caller no longer needs to know.
A smaller diff or lower complexity score alone cannot establish that gain.
