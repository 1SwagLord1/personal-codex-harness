# Public Next Move Theory for Codex

**Active by explicit invocation for authorized noncommercial use.** This is Ivan Zamesin's [public distribution][source], package [0.6.18][changes]. The author labels NMT 0.6 as under development and Advanced JTBD 3.4 as stable. The private methodology and the full mechanics catalog are outside this distribution. No NMT source files are vendored here.

## Rights boundary

The [license][license] covers the canon and skill material. [CC BY-NC-SA 4.0, sections 1–3][terms] grants reproduction and adaptation rights for noncommercial purposes. The [purpose of the use][nc] matters even on a personal machine. Keep author, original link, license, attribution notices and change history with the files. Apply the same license when sharing an adaptation. Do not copy the pack into a commercial repository, paid course, product or paywalled library.

The [author's explanation][author] explicitly welcomes applying the ideas and running skills internally on one's own product, including in a for-profit company. It describes the author's reading of the license. A license to distribute or commercially adapt the text cannot be inferred from that example. The reviewed public materials did not establish a separate commercial license or purchase terms for this adapted distribution. No author contact was made.

For an internal decision about the company's own product, the published example supports using the original, unchanged public pack directly. Keep the upstream notices and the exact source revision. Verify where prompts, project data and any quoted material would go. That example does not settle client services, embedding the files in another tool, redistribution or use of the local adaptations for commercial work. No separate commercial installation was made.

For this integration, use the adapted pack only in a clearly noncommercial, authorized context. If the purpose is commercial or unclear, leave it unused until the rights for the intended copying, adaptation, execution and any distribution are confirmed. Distinguish general methods from protected expression. Explicit invocation and instructions reduce accidental use. They do not enforce legal or data isolation.

## Pick the narrowest entry

| Original [Codex skill][skills] | Decision and inputs |
| --- | --- |
| `nmt-chat` | Explain a concept, explore product economics or decide where to begin. Read a mapped chapter for a narrow question. |
| `nmt-diagnose` | Choose the next move for a live product. Establish the reliability of the metric and challenge the riskiest explanation. |
| `nmt-market-research` | Compare markets, segments, alternatives and opportunity. Separate evidence from extrapolation. |
| `nmt-analyze-interviews` | Interpret supplied accounts of past behavior, including the limits of the sample. |
| `nmt-craft-value-proposition` | Identify why a chosen segment might switch given its Jobs and current solution. |
| `nmt-product-requirements` | Decide whether and what to build for a Job, including first value, risks and validation. |
| `nmt-craft-go-to-market` | Select positioning, channels and launch actions for a given market and proposition. |

Invoke one explicitly, for example `$nmt-chat`. Producers can take supplied inputs directly. Existing answers and approved constraints survive handoffs. Delegate the relevant public path, scope and question, without handing over the entire history. Use the existing engineering methods for software defects and agreed implementation work.

## Prepare an inactive release

The pin is upstream `main` at inspection, commit `f8e87d10255b48d381ebc7fa65172960eb6d483f`, tree `6ad414a13a4255e8881747de157016310423bc7c`. No signed release was established. The pin identifies reviewed content and does not attest the author's identity. Run from a reviewed Harness checkout using a private scratch directory outside project and discovery roots. The following example stages only.

```sh
set -eu
umask 077
scratch=$(mktemp -d)
rev=f8e87d10255b48d381ebc7fa65172960eb6d483f
git init -q --bare "$scratch/upstream"
git -C "$scratch/upstream" fetch --no-tags --depth=1 https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills.git "$rev"
test "$(git -C "$scratch/upstream" rev-parse 'FETCH_HEAD^{tree}')" = 6ad414a13a4255e8881747de157016310423bc7c
mkdir "$scratch/public"
git -C "$scratch/upstream" archive -o "$scratch/source.tar" "$rev"
tar -xf "$scratch/source.tar" -C "$scratch/public"
python3 -I -B scripts/prepare-nmt.py "$scratch/public" "$scratch/library"
```

The [preparer](../scripts/prepare-nmt.py) expects an ordinary unpacked tree, with no Git metadata or links. It hashes each file and then the concatenation of sorted `sha256hex  relative/path` lines (two spaces, UTF-8, LF). Expected SHA-256 is `3bb5aeda51cc4d0a2444ee9f40a27635777983c12c7b97ef7abbf9bddd7ace07`. Repeating preparation compares every output byte and rejects drift. Read-only files and the pinned digest provide a verifiable source snapshot. The owner can still change file permissions.

Each `releases/<commit>` directory contains the following files.

- `source/` with all 58 original files, including LICENSE, attribution, 23 public canon files, contracts and inactive upstream tools. Never link the whole tree into skill discovery or run its installers.
- `codex/` with seven derived entries, four local glossaries, the readability contract and the scoped producer contract. The eighth upstream entry `nmt-update` stays only in the archive.
- `receipt.json` with commit, tree, source and prepared digests, attribution, license and change notice. The prepared digest excludes the receipt and includes absolute resource paths. Regenerate at the final root instead of moving a prepared tree.

**Local adaptations.** Keep the original methods, front matter and references. Resolve short chapter names under the pinned absolute canon root, contracts in the sibling Codex directory and glossaries relative to the selected entry. Remove fallback to an internal layout. Treat the absent [private catalog reference][missing] as provenance. Do not read unrelated project instructions as NMT resources.

A scope note governs upstream operational defaults. Skip resolved intake and unnecessary stage stops. Mark uncertain empirical claims without weakening binding constraints. Return a chat answer unless a file is requested. Keep correspondence, publication and settings outside skill authority. The adapter replaces connector prompts with evidence-gap reporting. Deep research remains subject to existing tool permissions. It removes the trailing optional network check and sets `allow_implicit_invocation: false` in each derived entry. Set the upstream opt-out `NMT_NO_UPDATE_CHECK=1` in the invoking process and its authorized tool environment. The preparation command never edits runtime settings.

Local chat answers can include absolute links to the verified chapters. Keep these paths private. Before any separately authorized sharing, replace local citations with revision-pinned public links, check attribution and rights, and remove private inputs.

## Activation and update boundary

On 17 December 2026 both local clients discovered seven user entries and no `nmt-update` after activation from accepted main. Each link resolved to the reviewed release. A fresh read-only CLI exercise invoked `nmt-chat` through the installed links from a disposable home. It used the public Job Graph chapter for a volunteer lending library. The event trace showed a local chapter read and no update operation. This check covers the selected path. The prepared files exclude the check in all seven entries. No global instruction or runtime setting changed.

To activate an accepted revision within the authorized scope, follow these steps.

1. Check for name collisions in the destination and the target clients, including project shadows. Leave unrelated files and links untouched. Use a single writer while no consumers are changing releases.
2. Repeat preparation with `$HOME/.local/share/personal-harness/nmt` as the private output root. Validate that exact directory in a disposable discovery home using the [trial procedure](../evals/product-writing.md). Inspect the receipt, license, transformed files and all seven resolved paths before switching.
3. In that root, create a temporary symlink to `releases/<approved-commit>` and rename it atomically to `current` on the same filesystem. Refuse an unexpected existing target. Retain the previous target. On first activation, create only the seven named user links `~/.agents/skills/<name>` → `<root>/current/codex/<name>`. Check each link and stop on collisions. If creation fails, undo only links just created and restore the prior pointer. The first seven link creations are separate operations.
4. Start a fresh session with the opt-out. Recheck discovery and one local chapter from another directory. To roll back, atomically restore the previous verified pointer, or unlink only the matching managed entries and pointer for a first activation. Keep releases available to in-flight readers. No global or project instruction edit is required.

The [existing maintenance job](maintenance.md) skips NMT without a pointer. Otherwise it compares the receipt to GitHub `main`. A changed commit triggers review even at the same version. The changelog lookup is pinned to the observed commit. Unknown formats fail closed. Detection checks identity metadata only. It never switches releases, executes upstream code or adds a scheduler. Review the diff, licensing, data flows, new references and operating instructions before changing any pins. Repeat staging, byte comparison and trials for the proposed version. Keep the current release if any check is inconclusive.

[source]: https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/tree/f8e87d10255b48d381ebc7fa65172960eb6d483f
[skills]: https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/tree/f8e87d10255b48d381ebc7fa65172960eb6d483f/Skills/codex
[changes]: https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/blob/f8e87d10255b48d381ebc7fa65172960eb6d483f/CHANGELOG.md
[author]: https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/blob/f8e87d10255b48d381ebc7fa65172960eb6d483f/README.md#license
[license]: https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/blob/f8e87d10255b48d381ebc7fa65172960eb6d483f/LICENSE
[terms]: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en
[nc]: https://wiki.creativecommons.org/wiki/NonCommercial_interpretation
[missing]: https://github.com/zamesin/Next-Move-Theory-Canon-and-Skills/blob/f8e87d10255b48d381ebc7fa65172960eb6d483f/Skills/codex/nmt-analyze-interviews/SKILL.md#L198
