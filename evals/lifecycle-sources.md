# ORDER-031 · Primary sources for project maintenance

The main transferable artifact is a project-owned way to reproduce one user-visible outcome and preserve its evidence. Harness already describes this experiment. The pilot question is whether a second agent can repeat it and detect drift at reasonable cost. See `evals/pstack-comparison.md:48–54`.

**Sources.** [cursor/plugins main](https://github.com/cursor/plugins/commit/515153c48278e228906827ef27ff4b20584603b8) at `515153c48278e228906827ef27ff4b20584603b8` on 2026-12-28 UTC. Pstack 0.15.51 and Cursor Team Kit 1.2.0. Reviewed the original Cursor tree. The Claude copy is generated. The four generation and maintenance skills and the three feedback skills set `disable-model-invocation: true`. The eight requested pstack skill files and both Team Kit controls match the earlier [Harness research pin](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack) byte for byte. [Manifest][Manifest] [Original tree][Original tree]

**Comparison.** Harness main `7c5a78816cab8554e1c9186b49768e00913f57b6` on 2026-12-29 MSK. Local skill names below resolve to `plugins/personal-engineering/skills/<name>/SKILL.md`. Policy means `instructions/global/AGENTS.md`. The middle column gives expected costs and dependencies. Gaps concern this repository. This static review did not install or run upstream workflows.

| Source and requested mechanism | What the agent does and what it costs | Harness coverage and remaining question |
|---|---|---|
| [setup-pstack][setup-pstack] [Offers][Offers] | Detect available role models, confirm budget, overwrite an always-on user rule for future sessions. Separately offer each missing project capability once. Existing app drivers suppress the first offer. Generation needs assent. | Harness has roles and installation checks. No corresponding two-offer bootstrap in the catalog. Global settings and project capability have separate owners. See `README.md:115–144`. |
| [create-verification-skill][create-verification-skill] [Example][Example] | Discover the real surface and reuse its driver. Write `.cursor/skills/verify-<app>/` with launch, health, interaction, evidence and teardown recipe and an indexed `features/` directory. Isolate instances, preserve side-effect proof after cleanup and exercise one journey. Needs a runnable build, safe fixtures and owned state. Initial proof covers one mapped journey. | `implement:20–40`, `verify:11–49` and `agents/pe-verifier.toml:7–12` cover meaningful checks. No general app generator or maintained app map in the 17 skills. Check cold replay and wrong-build rejection before expanding. |
| [maintain-verification-skill][maintain-verification-skill] | Parallel read-only inspection per feature, then one coordinator drives all mapped paths, checks health, preserves evidence and cleans owned state. Distinguish stale instructions, control failures and product defects. Budget scales with features and prerequisites. One corrections PR at most. | Policy 96–103 and `verify:38–49` cover ownership and proof. No recurring full-map pass. Unreachable features need a recorded reason. Product fixes and publication require separate scope. |
| [create-formal-verification-skill][create-formal-verification-skill] | Choose one high-impact property poorly covered by tests. Tie model steps to actual code, record assumptions, bounds, command, coverage and sync commit. Break the property in a scratch copy, check detection, restore baseline. Requires a suitable verifier and faithful model. | `architect:13–27` and `verify:13–34` cover invariants and negative controls. A project-specific model and replay command remain separate engineering work. Bounds limit any assurance claim. |
| [maintain-formal-verification-skill][maintain-formal-verification-skill] | Run the old check, inspect history since sync, follow moved code and new writers, update from source, then rerun. Challenge passes with a fault and replay failing traces against implementation. Retain the prior sync point when blocked. | `verify:36–49` binds evidence to revisions. No per-property coverage ledger or sync procedure found. Requires history, verifier access and engineering review to distinguish a stale model from a real bug. |
| [reflect][reflect] | Treat the active transcript as evidence, discard one-offs and existing advice, route missed selection to descriptions and enforceable lessons to checks. Show proposed destinations and await approval before editing a copy. | Policy 90–94, 133–139 covers durable, scoped learning. Harness release ownership in `AGENTS.md:32–36` precludes ad hoc cache fixes. No session-wide proposal queue. Private trace review costs context and access. |
| [correct][correct] [architect][architect] [Refactor example][Refactor example] | Mine commits, reverts and reviews for recurring classes, compare designs, then prefer structural prevention, types, actionable diagnostics and tests. Replay history and track enforcement per rule. Needs representative history and CI. The agent-friendly example requires plan approval. | `correct:11–53` already tests prior, novel and valid cases and permits a serious near miss. `architect:13–35` covers ownership. The twice-seen threshold and permanent table add upkeep. No separate agent-friendly refactor command in this recipe. |
| [no-prose][no-prose] [eval][eval] | Classify individual claims, prove replacement checks before pruning, retain essential safeguards. Where justified, compare full, domain-only and minimal text with three isolated runs per arm, blinded scoring, actual reads and a prespecified rule. Nine runs per task plus grading. | `eval:14–72` and Policy 133–139 cover controls and enforcement. `evals/horizon/activation-results.md:1–7` reports a change in reads without demonstrated decision gain. That comparison leaves the effect of deleting a particular rule open. |
| [Dispatch][Dispatch] [control-cli][control-cli] [control-ui][control-ui] [verify-this][verify-this] | The shipping path routes to companion skills. Reuse an existing CLI or browser harness first. Otherwise use isolated PTY or tmux, Playwright or CDP with stable markers. Drive one action at a time and compare baseline and treatment artifacts. Requires a disposable environment. | Policy 79–80 and `verify:19–49` cover programmatic evidence. Temporary controls need a separate decision to become supported project tooling. Team Kit also limits sensitive capture and requires cleanup. [Limits][Limits] |
| [Controls][Controls] [principle-build-the-lever][principle-build-the-lever] | Repeated manual driving motivates a seeded one-command environment and a small CLI with help, actionable failures, machine output and safe previews. Building and maintaining a second interface carries cost. | Policy 63–66 prefers existing entry points. Measure what still needs reconstruction after reusing the normal project command. The sibling scanner evaluates startup, validation and documentation heuristically. [Agent Compatibility][Agent Compatibility] |
| [Cadence][Cadence] [Handoff][Handoff] [autonomous-run][autonomous-run] | The guide suggests daily live upkeep and formal resync after changes. Creation only discusses cadence on request. Cursor supplies the wake mechanism. The separate Benny pack handles issue events and requires explicit activation, messaging access and a configured driver. [Benny][Benny] | No app-maintenance scheduler surfaced in the examined entry points. Harness daily tooling maintenance serves different components in `config/maintenance.md:7–30`. A full live pass consumes worker time and needs exclusive app state each run. |
| [Projects][Projects] [Worker entry][Worker entry] [autopilot-full][autopilot-full] [autopilot-stack][autopilot-stack] | Cursor Projects keep one coordinator thread per workstream. Workers receive common instructions, own individual PRs and face independent verification. Stack stops at handoff. Full requires authority to merge. Cloud resources, context sharing and collision handling are material costs. | `autonomous-run:13–38,53–70` delegates with explicit ownership and reconciles prior effects before reassignment. Full line 22 replaces stalled agents immediately. No cross-project resource arbitrator shown. `evals/throughput.md:50–52` records limits on the earlier probe. |

**Smallest discriminating check.** Have a fresh worker follow one existing project command on disposable data. Verify that it rejects the wrong build, records the expected consumer-visible effect on the correct build and leaves proof after cleanup. Measure repeated setup, missed effects and stale steps before considering a generator or recurring run.

[Manifest]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/.cursor-plugin/plugin.json#L1-L5
[Original tree]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/README.md#L30-L39
[setup-pstack]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/setup-pstack/SKILL.md#L12-L48
[Offers]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/setup-pstack/SKILL.md#L70-L80
[create-verification-skill]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/create-verification-skill/SKILL.md#L13-L44
[Example]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/create-verification-skill/references/feature-map-example/README.md#L5-L12
[maintain-verification-skill]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/maintain-verification-skill/SKILL.md#L15-L39
[create-formal-verification-skill]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/create-formal-verification-skill/SKILL.md#L11-L43
[maintain-formal-verification-skill]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/maintain-formal-verification-skill/SKILL.md#L24-L44
[reflect]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/reflect/SKILL.md#L9-L17
[correct]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/correct/SKILL.md#L13-L32
[architect]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/architect/SKILL.md#L7-L11
[Refactor example]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/docs/guide/07-overnight.md#L105-L108
[no-prose]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/no-prose/SKILL.md#L13-L46
[eval]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/poteto-mode/playbooks/eval.md#L16-L23
[Dispatch]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/poteto-mode/SKILL.md#L20-L25
[control-cli]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/cursor-team-kit/skills/control-cli/SKILL.md#L18-L32
[control-ui]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/cursor-team-kit/skills/control-ui/SKILL.md#L18-L25
[verify-this]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/cursor-team-kit/skills/verify-this/SKILL.md#L19-L26
[Limits]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/cursor-team-kit/skills/control-ui/SKILL.md#L102-L109
[Controls]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/docs/guide/06-verify-and-ship.md#L75-L84
[principle-build-the-lever]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/principle-build-the-lever/SKILL.md#L9-L14
[Agent Compatibility]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/agent-compatibility/README.md#L1-L29
[Cadence]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/docs/guide/06-verify-and-ship.md#L86-L116
[Handoff]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/create-verification-skill/SKILL.md#L42-L44
[autonomous-run]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/poteto-mode/playbooks/autonomous-run.md#L5-L10
[Benny]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/automations/benny/FOR_AGENTS.md#L79-L87
[Projects]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/docs/guide/07-overnight.md#L94-L108
[Worker entry]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/poteto-mode/SKILL.md#L18-L21
[autopilot-full]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/poteto-mode/playbooks/autopilot-full.md#L7-L22
[autopilot-stack]: https://github.com/cursor/plugins/blob/515153c48278e228906827ef27ff4b20584603b8/pstack/skills/poteto-mode/playbooks/autopilot-stack.md#L3-L6

## Other working examples

Reviewed on 29 December 2026 in Moscow. Dates below are commit dates
in UTC or the publication dates of articles. Article links identify the
published editions available that day, without an immutable revision.
These are design observations from primary material. None of the linked
projects was installed or run. Costs below are engineering dependencies,
not measured results from those systems.

### Shared defaults and local controls

- [agent-scripts](https://github.com/steipete/agent-scripts/blob/77fc218f56e3bedcbb881d2bab529d34e83a0267/README.md)
  (27 December 2026) centralizes shared guidance and portable helpers.
  [Skill synchronization](https://github.com/steipete/agent-scripts/blob/77fc218f56e3bedcbb881d2bab529d34e83a0267/scripts/sync-skills#L134-L218)
  manages links, collisions and pruning. The [documentation index](https://github.com/steipete/agent-scripts/blob/77fc218f56e3bedcbb881d2bab529d34e83a0267/scripts/docs-list.ts)
  helps readers decide what to open. Cross-repository copies require
  path conventions, conflict handling and maintained metadata. Our
  accepted marketplace and strict install check already own distribution.
  The useful gap is locating one project's working route, not a second
  synchronizer. Repair a bad pointer at its source.
- [CodexBar](https://github.com/steipete/CodexBar/blob/4fe80b9893462a85ea3a472f76afdcba2d913a27/AGENTS.md)
  (24 December 2026) directs maintainers to a local
  [build and launch command](https://github.com/steipete/CodexBar/blob/4fe80b9893462a85ea3a472f76afdcba2d913a27/Scripts/compile_and_run.sh).
  Locking, stopping older instances, packaging and checking a running
  app reduce manual setup. This assumes a Mac toolchain and control of
  those processes. The existing deliver method covers a handoff. The
  project must still own its restart scope and a consumer check beyond
  process liveness. Never stop another owner's instance.
- [Showboat](https://github.com/simonw/showboat/blob/d531261b8faf0c388b02c7891d50f1f47c3e2b52/cmd/verify.go#L27-L72)
  (23 February 2026) replays commands in a demonstration and compares
  captured text. Image handling has a different boundary. Only replay
  reviewed instructions in disposable state. Nondeterminism costs
  normalization and regenerating expected output can bless a failure.
  Our receipts and verify already bind claims to evidence. Keep one
  stable reproduction command with the project when evidence is otherwise
  expensive to regenerate.
- [Rodney](https://github.com/simonw/rodney/blob/a842432246f39775ccb14f0de72565b2c216b5b6/main.go#L1069-L1094)
  (12 March 2026) exposes a persistent browser to shell commands for
  start, interaction, waits, JavaScript checks and stop. A real rendering
  path can expose issues below an API check. Browser setup, state
  isolation and cleanup cost more than an import. Our policy already
  prefers programmatic controls. Reuse an existing project browser
  driver with isolated state when rendering matters.

### Making successive attempts useful

- [Mitchell Hashimoto, 5 February 2026](https://mitchellh.com/writing/my-ai-adoption-journey)
  describes converting recurring misses into commands, visual feedback
  or focused guidance. This takes time to distinguish a durable need
  from an isolated mistake. Our correct skill already addresses that
  decision. Check whether a subsequent contributor can actually use
  the resulting feedback.
- [OpenAI, 11 February 2026](https://openai.com/index/harness-engineering/)
  describes a small repository map, isolated per-worktree application
  instances, browser and diagnostic access, mechanical dependency rules,
  structural tests and recurring cleanup. Observability, rules and
  cleanup jobs each need an owner and false-positive control. Our policy
  and architect already prefer explicit boundaries. A local missing check
  and an opportunity to retire a duplicate are better starting points
  than importing an entire fleet of jobs.
- [Anthropic, 26 November 2025](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
  separates initial setup from later incremental work. A launch script,
  feature criteria, recent progress, Git and an initial smoke path help
  a fresh worker recover. Keeping parallel progress files accurate costs
  attention. Fresh Coordinator already covers task continuity here.
  Supply the missing reproducible prerequisite, using existing project
  state and acceptance sources instead of mandatory new files.
- [autoresearch](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md)
  (26 March 2026) constrains edits to the training implementation.
  [Preparation and evaluation](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py#L344)
  define validation bits per byte. The [training clock](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py#L603-L619)
  budgets 300 seconds without bounding startup and compilation. Retaining
  improvements needs comparable hardware and runs. A mutable caller
  can invalidate the comparison. Our eval already separates judging
  from tuning. Keep an independent fault challenge across handoffs
  and cost the whole cycle. No indefinite search is needed.

See the [lifecycle decision](../policies/project-lifecycle.md) for what
to adopt, and the [pilot](lifecycle-results.md) for evidence and limits.
