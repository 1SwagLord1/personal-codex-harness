# Personal Codex Harness

The `personal-harness` marketplace ships `personal-engineering` from accepted
`main` on GitHub. Keep development branches out of the installation. Use a
directory outside this checkout for installation and testing so Codex cannot
select the working tree's repo marketplace.

## Choose a skill

| Question | Skill |
| --- | --- |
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
| Which version is installed? | `$personal-engineering:harness-version` |

Use each independently. A compact Codex catalog may show only names and paths.
Name the skill explicitly when the distinction matters. A straightforward fix
with a known cause usually needs only its direct check.
See the design notes and cases for [discovery and design](evals/discovery-design.md),
[development](evals/development.md), [quality](evals/quality-skills.md)
[delivery](evals/delivery.md) and [advanced skills](evals/advanced.md).

## Install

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
Git, Bash, jq and tar to compare the marketplace commit, catalog, plugin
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
