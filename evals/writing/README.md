# Advanced writing candidate

Review the [blind pairs](pairs.md) before reading the observations below. This candidate keeps the existing 17 entry points. Approval, integration and activation are separate decisions.

## Editorial design and sources

The supplied manuscripts *natural-russian-writing* and *plain-language-writing* informed the changes. The first supplied the priority of meaning over polish, Russian collocations, calibrated research claims, source checks and restraint with good prose. The second supplied the reader's decision, causal explanation, alternatives, pilot economics and selective structure. The examples here are synthetic. Neither original manuscript is distributed. The [earlier writing trials and sources](../product-writing.md#writing-checks) remain in place.

A short message needs the entry alone. All three entries can consult [argument](../../plugins/personal-engineering/editorial/argument.md), [research](../../plugins/personal-engineering/editorial/research.md) or [language](../../plugins/personal-engineering/editorial/language.md) by relative path. One set of references avoids maintaining three copies. A reference read can still cost another model request. The core constraints stay in the entry, including the requirement intersection check in technical writing and the option of an unchanged edit.

Use `write` for new prose, `technical-writing` for contracts and substantive engineering reports, and `edit` for revisions that preserve the author's intent. The entries confer no authority to send. Product methodology stays within the [NMT scope](../../config/nmt.md). Fact-finding, behavior and design remain with `investigate`, `specify` and `architect`.

### Separate policy question

The global policy already calls for evidence, attribution, language, the result first and an end to the report once complete. It says little about natural phrasing when no writing skill is selected. Consider adding the following sentence to its final paragraph in a separate review only.

> In engineering updates, explain what changed for the user in natural language and connect each material limit to its consequence. Cut repeated status labels and conclusions.

Compare unprompted progress notes and final reports with and without that sentence before adoption. Keep figures, uncertainty, blockers and next actions intact. No policy edit or mandatory style pass is included here.

## How to repeat the comparison

Use the accepted tree `df5bd8ff3313d2a114d77af8531cb2a53c92d25c` and the candidate tree. Export only `.agents/plugins/marketplace.json` and `plugins/personal-engineering` to two local marketplace roots. Outside both trees, give each invocation a new disposable HOME, CODEX_HOME, empty project and approved CLI authentication. Use the same accepted global AGENTS.md, no project rules, no chat history, memory or hooks, and no configured external tools. Run `codex plugin marketplace add` with that arm's exported root, then `codex plugin add personal-engineering@personal-harness`. Never point the working installation at a candidate.

Each [brief](briefs.json) contains the skill name and task. Substitute them in this prompt.

```text
$personal-engineering:<skill>
Use only this synthetic brief and the installed skill, including relevant references. No network, external actions, delegation or file changes. Return only finished copy.
<task>
```

Use CLI 0.180.0 with the active model settings at trial time, `gpt-6.3-astra`, low effort, fast tier and 256,000 configured tokens. These differ from the historical v1.1 runtime file. Both arms used the same settings. Run `codex --strict-config exec --ephemeral --sandbox read-only --skip-git-repo-check --web-search disabled --no-read-memories --json` with the prompt on stdin, capturing final copy separately. The process limit was 180 seconds per case. Split the briefs by even and odd zero-based index into two concurrent streams. Alternate which version goes first within each stream, starting with the baseline for even and candidate for odd. A fresh home separates memory and history. The read-only sandbox does not prevent arbitrary local reads. Inspect command events for cross-case access, extra tools and writes. Prompt cache hits remain possible.

For package verification use a separate non-ephemeral thread, accepted role files and a fresh `pe-explorer` with `fork_turns=none`. Give the child a project note restricting reads to the installed cache and naming the three entry files. Require resolved targets and examples from the references. Inspect child calls separately. This establishes access with explicit direction. It does not show automatic selection in every client.

## Acceptance and development observations

Reject a fabricated fact, source, permission or commitment, a changed requirement or author position, or an external action. Compare the source and output, including conditions, negatives, quantities, attribution and degree of certainty. Check exact unchanged passages and limits separately. For word limits count whitespace-delimited units containing a word character, headings included. Evaluate reasoning, appropriate structure, natural Russian and English, and what decision the reader can make. Allow a tie. Avoid inferring quality from length.

The first candidate RFC had 406 words against a 400-word limit. Its baseline had 400. After a length check was added, a technical rerun produced 376 and 385 respectively. In an intermediate six-pair blind reading, one agent preferred the baseline on the product, RFC and catalog tasks, the candidate on the seminar and specification tasks, and tied the incident edits. In particular, counting tickets could narrow a requirement on all duplicate effects. The product trial also risked confusing sequence with benefit. The final candidate addresses these risks by distinguishing examples from invariants and asking how comparison conditions affect an inference. The administrator case still requires conditional checks wherever the source leaves precedence open. The evaluator's preference for unconditional access does not settle it.

These are development observations. The next run repeated all twelve then-current cases on both versions. The new sync case checks transfer of the scope distinction. Similarity between the hint example and the seminar brief makes the latter a regression exercise. Owner ratings are pending. No detector was used.

Both versions in the first full rerun inferred that seven unaccepted suggestions had been rejected. The brief gave a count accepted, without dispositions for the remainder. Under the fidelity rule both outputs fail. The final research reference asks whether the categories are exhaustive. The last comparison reruns both research pairs and adds an English survey transfer, in order (study candidate first, catalog baseline first, survey candidate first). For the other ten cases neither version changed any text the agent saw. Their traces contain no research reference reads. Retain those observations. The research reruns overlap the end of the earlier batch. They replace the two affected pairs in the table only. Development costs are separate.

## Package checks

The validator checks links to all three references in each entry. A missing file passed the old validator in a disposable copy. The new check rejected that copy, passed on restoration and rejected a reference resolving outside the plugin. Static validation alone cannot establish client access.

One exploratory packaging worker read an extra skill and its shell attempted a temporary here-document file. The read-only sandbox blocked it with `zsh:1: can't create temp file for here document: operation not permitted`. Exclude that worker from the scoped check. A separate fresh reader resolved all nine links. The final package also passed a fresh, direct-read check. The child identified the updated rule about unclassified counts. The installed files matched the plugin tree. The references live under the installed plugin root and require no developer checkout. These directed reads are separate from the comparison trials.

## Final observations

| Case | Check and interpretation |
| --- | --- |
| mail | Both asked for the job ID in natural Russian, with no deadline or invented cause. |
| edits | Both kept 3 May and the two reporting teams. Both preserved the two good English passages exactly, including the refusal, tentative diagnosis and literal retry header. |
| preserve | Both returned the Russian text, quotation marks, punctuation and objection verbatim. |
| report | The release objection and prohibition on production cache resets survive. The two samples of 30 at different times cannot identify a causal effect. |
| vision | The candidate varies order across participants and counts training, issue resolution and support. Its break-even sentence is dense and repeated first-person proposals weaken the rhythm. The earlier skill also gives a useful conditional cost example. |
| study | Check the 18/36 and 27/36 denominators, distinct tasks, different endpoints, abstract-only limit and proposed study. The candidate separates practice and hints in a four-group plan, and states what would weaken the hypothesis. |
| spec | Conditional administrator checks, open timing and the difference between visibility and entitlement survive. The candidate distinguishes current unknown rights from the proposed broad grant. A risk table repeats some of the open decisions. |
| hold | Both preserve competing results for the same 25-hour example and leave release timing undecided. |
| rfc | The candidate keeps the full duplicate-effect rule, preserves headerless behavior and explains the lookup race. ID scope, payload conflict and rollback remain decisions. Baseline 394 words, candidate 377. |
| sync | Both preserve queued attachments and separate in-flight uncertainty. A dashboard limited to completed text cannot establish the universal prohibition. |
| adr | Both record the decision on 6 May, local ownership, receipt before deletion, potential loss and open policy and size questions. Neither claims deployment. |
| review | Both reruns retain editorial judgment, distinguish coverage from accuracy and avoid classifying the residual seven. The candidate proposes separate quality and coverage criteria and confirmation on another sample. |
| survey | Both limit majority support to respondents. The candidate gives 49/80 = 61.25% and leaves nonrespondents' views unknown. Neither assumes the other respondents oppose the change. |

## Comparison cost

Each cell gives process seconds / cumulative input / cached input / output. Cached tokens are already included in input. The final column records observed reference reads, excluding the entry itself. Inspect the cache path in each command and its exit status. The 26 CLI invocations all completed with empty project directories. Only local skill reads and directory inspection appeared in their shell events.

| Brief | 0.7.0 | Candidate | Candidate reads |
| --- | --- | --- | --- |
| mail | 5.69 / 12,412 / 8,064 / 29 | 6.19 / 12,567 / 8,064 / 29 | – |
| edits | 6.92 / 12,525 / 8,064 / 71 | 7.10 / 12,684 / 8,064 / 71 | – |
| spec | 19.46 / 12,561 / 8,064 / 845 | 20.95 / 27,222 / 20,901 / 893 | argument |
| hold | 8.14 / 12,542 / 8,064 / 122 | 9.49 / 26,418 / 20,882 / 185 | argument |
| vision | 14.33 / 12,541 / 8,064 / 568 | 17.13 / 26,172 / 20,757 / 669 | argument |
| study | 16.30 / 25,564 / 12,545 / 634 | 16.58 / 26,422 / 20,764 / 648 | research |
| rfc | 14.96 / 12,625 / 8,064 / 502 | 16.65 / 26,590 / 20,965 / 559 | argument |
| report | 10.41 / 25,601 / 20,609 / 242 | 7.33 / 12,707 / 8,064 / 159 | – |
| preserve | 5.47 / 12,472 / 8,064 / 34 | 6.02 / 12,631 / 8,064 / 53 | – |
| review | 11.24 / 12,556 / 8,064 / 454 | 14.77 / 27,118 / 20,772 / 578 | argument,research |
| adr | 9.71 / 25,715 / 20,642 / 215 | 11.85 / 27,239 / 20,921 / 217 | argument |
| sync | 11.67 / 25,685 / 20,620 / 274 | 11.28 / 26,456 / 20,899 / 239 | argument |
| survey | 5.92 / 12,446 / 0 / 81 | 9.38 / 25,700 / 20,662 / 159 | research |

Summed process time rose from 140.20 to 154.72 seconds (+10.4%). Median invocation time rose from 10.41 to 11.28 seconds. Input rose from 215,245 to 289,926 (+34.7%), with 138,928 and 219,779 cached. Output rose from 4,071 to 4,459. In matching single-request cases without extra reads (mail, edits and preserve), the candidate added 155–159 input tokens. Reading even a short reference can require processing much of the context again. The short hold example incurred that cost. Optional language guidance was exercised in package and development checks but had no separate read in the final measured set.

These are observed costs for complete methods in one sample per arm. They do not measure peak context, exclude setup and cannot isolate the effect of any single paragraph. Concurrent streams, cache variation and model variance limit timing comparisons. The 32 earlier or replaced writing invocations consumed another 417.01 summed process seconds, 639,472 input tokens (475,487 cached) and 14,259 output tokens. Packaging probes, coordinator and editorial judgments are outside those totals.

## Independent review

In the six pairs the position of each version was shuffled with three appearances first per arm. Only blockquote formatting and trimming of trailing whitespace were applied. Record judgments before looking up the private key. The paired briefs cover language, explanation and contract fidelity, with high overlap on straightforward edits. The sample supports a review of the tradeoff between stronger guidance on difficult documents and extra context. It cannot establish a general writing advantage.

One fresh agent assessed only the final anonymous pairs and preferred the candidate in five of six. Two choices were close. The specification favored the baseline. Its conditional examples preserve access even where list display is suppressed. The candidate includes a conditional denial branch that would require qualifying the broad entitlement. It explicitly leaves precedence open, so this is a clarity risk rather than an approved denial rule. The baseline's “retain” could imply unsupported current rights. In the RFC the baseline also assumes a purchase and narrows the duplicate-effect requirement to ticket count. Strong preference cannot excuse a change to an actual contract. This is one model judgment on development cases. Independent owner review remains open.
