---
name: implement
description: Build agreed behavior when integration, failure handling or test design needs care. Use for a feature across components or focused behavior tests. Skip routine edits with a direct check, unresolved product choices and purely structural changes.
---

# Implement a complete behavior

Start with a caller and a concrete example of success. Identify the effect
that must reach the consumer, the failure the caller must handle and any
state that must stay unchanged. If working from a plan, check that its
assumptions still hold against the actual interfaces.

## Prove the connection first

Trace a similar operation from the public entry point to the owner of the
effect. Reuse its policy checks, components and recovery path where they
fit. Look for an existing operation that can do the whole job before
adding a second path or state store.

Find the dependency most likely to invalidate the approach. Try the
smallest realistic interaction that would expose a mismatch in data,
permissions, error semantics or transaction boundaries. If you need a
substitute, check its behavior against independent evidence and keep the
real integration open until exercised.

## Build in vertical slices

Choose one useful outcome and make it work through the actual entry point.
Connect just the parts it needs. Observe the result at the far end before
building more variants. Let each working path inform the next case.

When a test can guide the change, express one example through the public
interface. See it fail because the behavior is absent, make it pass and
simplify under that protection. Where a direct probe gives better feedback,
use it. Keep any checks the project requires.

Derive expectations from the contract. Would the check catch a dropped
effect or wrong value? Would it still pass if a private helper disappeared
but behavior stayed the same? Check what crosses a real external boundary
when that exchange is itself part of the promise.

## Finish the path

Exercise the failure that could leave a partial result. For example, if
a write succeeds but its reply is lost, check what the caller sees on
retry. Preserve validation, access controls, compatibility, accessibility
and recovery wherever the path depends on them.

Remove temporary bypasses, stand-ins from the live path and diagnostic
scaffolding unless explicitly part of the agreed result. Recheck the
integrated behavior after cleanup, including affected callers and the
boundary most likely to break. Report the working outcome and any part
that remains simulated or untested.
