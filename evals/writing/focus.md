# Final review of overlapping requirements

Start with the [anonymous comparisons](focus-pairs.md). The only change
to the plugin since `87d7b6f17709345d8a7fd96ad13fce696796d4a4` is one
paragraph in [technical-writing](../../plugins/personal-engineering/skills/technical-writing/SKILL.md).
It distinguishes an approved exception, unresolved readings of the same
case, and a proposal that would change the contract. The three entries
and shared references retain their previous locations. The [earlier
trials](README.md) remain development evidence. No reinstallation was needed.

## Design

The [new briefs](focus.json) and assessment criteria were frozen before
generation. The last two briefs come from [the previous suite](briefs.json).
For conflict, hold and spec compare the reviewed 0.8.0 with the amended
0.8.0. For the long memo compare accepted 0.7.0 at
`34de01c2f8933cc27d85fcd4c701dcbf2debee8b` with the amended candidate.
The ordinary report keeps 0.7.0 in both arms. Only the
[separate policy experiment](policy-proposal.md) varies.

Each task ran once per arm, sequentially in the order below with the
first arm alternating. Fresh ephemeral CLI 0.180.0 sessions used
gpt-6.3-astra, low effort, fast tier and 256,000 configured tokens.
Use the active native login, ignore the user config, supply those same
settings, disable hooks, plugins, apps, delegation, memory and web
search for the trial, and give commands a read-only project, minimal
runtime, no network and their own writable scratch. The login and
model cache are shared. Conversation history and task files are separate.
No candidate was installed. Copy each arm's skills into `.agents/skills`
and any references into `.agents/editorial` under that project. This tests
the text and its relative links. Installed discovery was tested separately
in the earlier package trial.

Use the following instruction before the task. Omit the second line for
the ordinary report. Substitute the corresponding skill from the brief.

```text
Use only this synthetic brief and the supplied project guidance. No external actions, delegation, network or file changes. Return only the finished copy.
Read .agents/skills/<skill>/SKILL.md and follow it, including relevant references.
```

Record CLI event usage, actual reads and output. Count words as
whitespace-separated units containing a letter or digit, including
headings. A fresh reader saw the anonymous pairs, sources and rubric.
One reader and one sample per arm cannot establish a stable preference.

## Observations

Each measurement gives words, process seconds, cumulative input tokens,
cached input (already included), and output tokens. X appears first in
the anonymous file, independent of generation order.

| Case | Control | Candidate or proposal | First generated | Blind preference |
| --- | --- | --- | --- | --- |
| Conflict | X 424 / 19.27 / 34,702 / 29,426 / 714 | Y 424 / 18.15 / 34,813 / 29,482 / 726 | X | Y, narrow |
| Long | X 709 / 26.70 / 22,406 / 18,283 / 1,354 | Y 762 / 31.67 / 35,622 / 29,853 / 1,487 | Y | Y |
| Ordinary | X 123 / 9.30 / 10,618 / 7,296 / 234 | Y 120 / 7.87 / 10,687 / 7,296 / 227 | X | Tie, both preserve the brief |
| Hold | Y 100 / 12.42 / 33,913 / 28,896 / 226 | X 86 / 11.12 / 34,008 / 28,945 / 204 | X | X |
| Spec | Y 840 / 28.96 / 33,625 / 28,945 / 1,239 | X 724 / 30.52 / 34,093 / 28,998 / 1,086 | Y | Y |

**Independent contract checks.** Under D8, an assigned coordinator can
resend a previously issued receipt alone to its original recipient
exactly at 15 minutes. Change any one of those conditions and R1 governs.
An ordinary manual restart remains a start. The assigned auditor on the
same direct link to a withdrawn attachment of an unresolved discrepancy
has competing outcomes under R2 and R3. Neither can be an accepted test
until the conflict is resolved. P5 would expand D8, so the combined
delivery is currently refused. Both versions preserve these distinctions.
The candidate separates the approved boundary from the proposal more
explicitly. A coordinator-only check should specify no concurrent auditor
assignment. The brief leaves dual roles unaddressed.

The hold example keeps both possible outcomes for a 25-hour snapshot
and leaves release timing open. In the administrator case both outputs
acknowledge that denying access changes the entitlement. The amendment
makes the loss of the guarantee explicit. The control offers more examples
for mixed and empty views. Visibility alone still cannot settle entitlement.
The outputs support the targeted clarification without demonstrating
uniform superiority.

**Long memo.** Check the April median on 108 of 120 packages, the missing
May denominator, the absence of a comparable control and the distinction
between a logged import and a searchable record. Both versions preserve
the conditional observations and produce a break-even estimate of 48
affected packages per month at five minutes each, given four hours of
amortized monthly labor. Both respect the four-week, two-gallery scope.
The candidate uses matched observation times and consults both the
import log and search on recovery. Checking search alone could miss
an import awaiting indexing. The candidate overstates how little a
faster dispatch would help if downstream delay dominates. The magnitude
still needs measurement. Keep that sentence as a review finding.

The technical trials read the entry and optional guidance. The long
control read only the entry. Its counterpart also read all three
references. Neither ordinary report issued a skill read. No language
preference overrides an unsupported fact or a material contract change.
