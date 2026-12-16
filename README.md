# Personal Codex Harness

The `personal-harness` marketplace ships `personal-engineering` from accepted
`main` on GitHub. Keep development branches out of the installation. Use a
directory outside this checkout for installation and testing so Codex cannot
select the working tree's repo marketplace.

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

Add skills under `plugins/personal-engineering/skills/`. Bump the root
`plugin.json` version in that plugin when its contents change. Run
`ruby scripts/validate.rb` before publishing. The validator uses Ruby's
standard JSON and YAML libraries.

`instructions/`, `agents/`, `policies/`, `config/` and `evals/` are empty
placeholders. No global instructions, settings, credentials or memory are
distributed by the plugin.
