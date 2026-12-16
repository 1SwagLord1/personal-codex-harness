---
name: review
description: Assess a proposed change, pull request or working diff and give a technical verdict. Use for code review or focused re-review. Skip routine self-checks, standalone validation of a claim and requests only to implement a fix.
---

# Review a change

Identify the decision this review informs. Resolve the intended base and
candidate to exact revisions. For local work, identify the snapshot and
include relevant untracked changes. Check that the comparison covers the
requested work. Explain any missing baseline or inaccessible scope.

Keep review-only work read-only. Preserve the candidate for independent
judgment. Give the verdict separately even if fixes are also requested.
A favorable assessment grants no permission to publish, merge or change
a status.

## Compare the behavior

Read the originating request, agreed examples and applicable project rules.
Use the patch and its description to locate claims to challenge. Consider
three questions together.

- **Specification.** Which outcomes did the user require? Compare both
  versions on a discriminating input. Look for an omitted case, a newly
  allowed effect or a change to the acceptance test itself.
- **Applicable engineering standards.** Which concrete rule or guarantee
  applies here? Check the surrounding implementation and the reason for
  the convention before treating a departure as a violation.
- **Material risks.** Trace the changed decision to its consumers. Follow
  data across boundaries that a caller search can miss, such as stored
  records, queued events, configuration and older clients.

## Challenge the safety argument

Name the invariant most exposed by the change. Find the assumption keeping
it true and try to break it. Where relevant, trace untrusted input through
access checks, interleave competing writes, or interrupt a transition
between a visible effect and its acknowledgement. Can recovery restore
the promised state? Check for guards that would rule out your example.

Check whether the tests would reject the specific wrong outcome at the
affected boundary. Look for missing failure cases or substitutes that
hide the interaction. A complete static path from reachable conditions to
a violation can prove a defect. Use an isolated probe when it would settle
a disputed fact. Identify which kind of evidence you have.

For a consequential uncertainty, seek an independent check against the
owning source or a focused specialist assessment. Test incoming findings
against the candidate yourself. Distinguish a regression from an existing
issue newly exposed by this change or one unrelated to it.

## Give a bounded verdict

Lead with findings that change the decision. For each, connect a precise
location to the triggering conditions, affected consumer, consequence
and evidence. Rank impact by reach, likelihood and recoverability. Group
symptoms with the same cause. Suggest a focused correction or decisive check.

Call a demonstrated violation a defect. For a credible risk, state what
supports it and which condition remains uncertain. Keep untested hypotheses
as questions when material. Omit personal preferences or mark them optional.

Give a verdict for the reviewed scope, including important checks or paths
left open. Say when there are no material findings. Absence of findings
cannot certify correctness. On re-review, check the fix and any newly
affected paths against the updated revision.
