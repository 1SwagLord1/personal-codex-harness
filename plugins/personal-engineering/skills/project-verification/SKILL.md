---
name: project-verification
description: Create, repair or qualify a reusable way to drive a project and observe a consumer outcome. Use when a launch path, fixture, model or test can silently stop exercising its contract. Skip a single claim already covered by a trustworthy check.
---

# Give the consumer a repeatable check

Choose the smallest observation that distinguishes success from a
convincing failure. Derive it from a consumer or agreed requirement
independent of the code being tested. Identify which check future work
will actually run. Improve that route before adding a second one.

## Exercise just the relevant boundary

Check prerequisites and ownership before allocating resources. Prefer
a disposable state, synthetic input and the existing launch command.
Choose readiness by a useful response. A process, exit code or successful
request alone may say nothing about the consumer. Bound waits and make
an unavailable dependency distinguishable from a failed assertion.

Use the least costly interface that still exercises the disputed property.

- For a library, CLI or TUI, call the public entry and compare returned
  values, output, exit status or persisted state as appropriate.
- For a service, browser or desktop flow, give the instance distinct
  state. Drive the real interaction when rendering, concurrency or
  permissions matter. Read back through the affected consumer.
- For experiments or simulations, control inputs and variation. For
  property checks or formal models, map states and transitions to a
  concrete trace. Challenge an invalid transition and a valid neighbor.
  State bounds and assumptions. A model proof does not cover an unmapped
  implementation or an omitted failure mode.

## Make failure informative

Exercise the ordinary route on good data and a plausible fault. Change
one thing in an isolated copy. Require failure at the intended assertion.
Try a different valid instance to catch overfitting. Check that the normal
entry still selects and executes the required cases. A skipped case,
empty selection or broken setup cannot demonstrate rejection.

Bind each observation to its input, effective configuration and consumer.
For multiple targets, check each result against its own expectation.
Preserve only the safe evidence needed to distinguish causes before a
reset. Reconcile partial effects before retry. Recover and release only
resources owned by this run, including on failure. Confirm cleanup or
identify what remains in flight.

## Keep the proof when the interface changes

Separate representation from the invariant. Compare the old and new
paths on equivalent examples. Update an adapter or fixture only against
an authoritative change. Replay the fault through the maintained entry.
If it now passes, retain the earlier evidence and investigate lost
sensitivity. Never regenerate expected results from the failing product.

Finish when another contributor can invoke the existing command, locate
the decisive output and distinguish a regression from an unavailable
check. State exactly what was exercised and any missing target evidence.
