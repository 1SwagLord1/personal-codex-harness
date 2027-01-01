# Personal Codex Harness

The `personal-harness` marketplace ships `personal-engineering` from accepted
`main` on GitHub. Keep development branches out of the installation. Use a
directory outside this checkout for installation and testing so Codex cannot
select the working tree's repo marketplace.

See the [tool catalog](config/tooling.md) for the managed configuration,
verified installation and limits of code intelligence and documentation tools.
See [memory and retrieval](config/memory.md) for the boundary between the two
memory systems, the [read-only census](evals/memory-baseline.md) for capacity
and quality, and the [isolated trials](evals/memory.md) for evidence and limits.
See [maintenance](config/maintenance.md) for stable updates, recovery gates and
the [restore drill](evals/recovery.md) for measured coverage and remaining work.
See the [installed inventory](INVENTORY.md) ([JSON](INVENTORY.json)),
[capability gaps](CAPABILITY_GAPS.md) and [public NMT integration](config/nmt.md).
The separately licensed product pack stays outside the plugin.
Harness v1.1 qualification covers [local security tools and restricted execution](config/security.md),
[observed results](evals/security.md#activation-checks) and [Claude-Mem discovery](config/claude-mem-skills.md).
Codex Security remains disconnected. The v1.1 inventory records Personal Engineering 0.7.0.
The [0.8.0 installation record](evals/operating-0.8.md) covers the same 17 skills
and the three shared [writing references](evals/writing/README.md).
The [second Stack comparison](evals/stack-second.md) used this release.

## Project environments

The 0.9.0 source adds two independent methods to the 17 in 0.8.0.
Use `project-harness` when the next contributor's path is missing or stale.
Use `project-verification` to build or maintain the reusable check itself.
Each includes its own upkeep. No separate maintenance workflow is needed.
Both work with project-specific commands and local rules. Neither changes
installation or authority.

The existing methods still own design (`architect`), feature changes
(`implement`), fault isolation (`diagnose`), recurrence (`correct`),
claim assessment (`verify`), independent critique (`review`), delivery
(`deliver`) and comparative trials (`eval`). A working check needs no
new harness procedure. These methods do not require one another.

## Choose a skill

| Question | Skill |
| --- | --- |
| How can a fresh contributor use or maintain the affected project path? | `$personal-engineering:project-harness` |
| How can the project exercise its consumer and reject a plausible fault? | `$personal-engineering:project-verification` |
| Which facts would change the decision? | `$personal-engineering:investigate` |
| What outcome should users observe and how can we tell? | `$personal-engineering:specify` |
| What contract should callers depend on and who owns the state? | `$personal-engineering:architect` |
| How can I build and test an agreed behavior across components? | `$personal-engineering:implement` |
| How can I simplify this structure while preserving its contract? | `$personal-engineering:refactor` |
| What limits this workload and does a change measurably help? | `$personal-engineering:optimize` |
| What causes this unexplained or intermittent failure? | `$personal-engineering:diagnose` |
| Do the checks actually establish the claimed outcome? | `$personal-engineering:verify` |
| What would prevent this class of mistakes from recurring? | `$personal-engineering:correct` |
| Does this change meet its requirements and what could break? | `$personal-engineering:review` |
| What remains to reach the authorized delivery target? | `$personal-engineering:deliver` |
| How should work continue as dependencies, evidence and available resources change? | `$personal-engineering:autonomous-run` |
| Does an experiment justify adopting a candidate over the baseline? | `$personal-engineering:eval` |
| How do I draft a message or article for this reader and channel? | `$personal-engineering:write` |
| How should I document this requirement, decision, procedure or result? | `$personal-engineering:technical-writing` |
| What would make this draft clearer without changing the author's meaning? | `$personal-engineering:edit` |
| Which version is installed? | `$personal-engineering:harness-version` |

Use each independently. A compact Codex catalog may show only names and paths.
Name the skill explicitly when the distinction matters. A straightforward fix
with a known cause usually needs only its direct check.
See the design notes and cases for [discovery and design](evals/discovery-design.md),
[development](evals/development.md), [quality](evals/quality-skills.md),
[delivery](evals/delivery.md), [advanced skills](evals/advanced.md)
and [product and writing](evals/product-writing.md).

## Delegate a bounded task

The six [native custom agents](https://developers.openai.com/codex/subagents/)
are optional. A role assigns responsibility. Skills supply methods as needed.
Simple local work can stay with the main agent.

| Role | Useful return |
| --- | --- |
| [pe-explorer](agents/pe-explorer.toml) | Execution path, dependencies and the sources that establish them |
| [pe-architect](agents/pe-architect.toml) | Contract, state owner, tradeoffs and the assumption most likely to fail |
| [pe-implementer](agents/pe-implementer.toml) | Bounded changes, checks and remaining effects |
| [pe-diagnostician](agents/pe-diagnostician.toml) | Discriminating evidence for a cause and the limits of the diagnosis |
| [pe-reviewer](agents/pe-reviewer.toml) | Material counterexamples and their consequences at this revision |
| [pe-verifier](agents/pe-verifier.toml) | Which acceptance claims the evidence establishes, refutes or leaves open |

The main agent stays responsible for user interaction, the critical path and
integration. Give a worker the outcome, scope, revision, allowed actions,
exclusive resources, acceptance criteria and stopping condition. For independent
judgment, start with fresh context and supply the contract and primary evidence.
Workers follow the project rules and return their own contribution, revision,
evidence, limits and pending effects to the parent. A relay grants no authority.
Check the result before advancing or reassigning work. If contact or ownership
is uncertain, reconcile the destination and the previous writer's ability to
act before assigning a replacement. Continue independent work where useful.

The definitions inherit runtime settings. Role instructions express behavior.
Use actual permission controls and separate resources when isolation matters.
See [native trials and limitations](evals/agents.md).

### Install accepted roles

The plugin updater leaves roles alone. From a reviewed checkout matching the
accepted GitHub `main`, use Bash, authenticated `gh` and Python 3.11 or newer.
Set `ACCEPTED_MAIN_SHA` to the exact accepted main commit after approval.

```sh
bash scripts/install-agents.sh "$ACCEPTED_MAIN_SHA"
```

The script checks live `main`, downloads the six files by commit and validates
them before replacing anything under `$CODEX_HOME/agents` (default
`~/.codex/agents`). It skips identical files, backs up replacements under
`$CODEX_HOME/backups/agents.*` and leaves other filenames alone. Check for
duplicate role names in other definitions. Start a new session after changes.
Moves are per file. After an interruption inspect the directory and rerun
against the same accepted head if still current. To roll back, restore the
saved files and move only newly added roles out of the discovery directory.

## Install the plugin

With authenticated Git access and Codex CLI 0.177.4, run once from your home directory.

```sh
codex plugin marketplace add https://github.com/1SwagLord1/personal-codex-harness.git --ref main
codex plugin add personal-engineering@personal-harness
```

In a new session, invoke `$personal-engineering:harness-version`. Check that
the reported manifest lives in the Codex plugin cache.

## Update and verify

Codex CLI 0.177.4 checks configured Git marketplaces in the background on
app-server startup. The Git snapshot can advance before the installed skill
changes. A new thread can still see the previous version during this window.
To update on demand, run the following from the repository.

```sh
(cd "$HOME" && codex plugin marketplace upgrade personal-harness &&
  codex plugin add personal-engineering@personal-harness) &&
  bash scripts/verify-install.sh
```

The upgrade refreshes configured plugins when the Git snapshot changes.
Repeating `add` repairs a stale cache even when an interrupted update already
advanced the snapshot. Open a fresh session after verification and run the
diagnostic.

Run `bash scripts/verify-install.sh` alone for a read-only check. It uses
Git, Bash, Python 3 and tar to compare the marketplace commit, catalog, plugin
source, enabled version and installed files with GitHub `refs/heads/main`.
It ignores development changes in this checkout.

## Develop

See [Native Codex runtime](config/README.md) to apply the optional runtime settings.
See [AGENTS.md](AGENTS.md) for instruction scope and development rules.
The [global policy](instructions/global/AGENTS.md) has a separate
[decision map and manual installation procedure](instructions/README.md).
The plugin does not install global instructions or settings.

Run `ruby scripts/validate.rb` to validate the checkout. To compare committed
changes with the branch point, run
`PLUGIN_BASE=$(git merge-base HEAD origin/main) ruby scripts/validate.rb`.
Changes under `plugins/personal-engineering/` require a higher `major.minor.patch`
version in that plugin's `plugin.json`. Changes elsewhere can keep the current version.
On a topic branch, Validate compares the candidate with the branch point.
An unreleased candidate can keep its version during review. A pull request
is checked against the exact target revision, and a push to main against
the preceding revision. Recheck a candidate if another release lands first.
Run `python3 -I scripts/validate-agents.py agents` for the standalone roles and
`python3 -I tests/test_install_agents.py` for offline installation checks.
