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
app-server startup. A running client can start a thread before the refresh
finishes. For a deterministic refresh, run these commands from the repository.

```sh
codex plugin marketplace upgrade personal-harness
bash scripts/verify-install.sh
```

The native upgrade refreshes configured plugin files when the Git snapshot
changes. The verifier uses Git, Bash, jq and tar to compare the marketplace
commit, catalog, enabled plugin version and installed files with GitHub
`refs/heads/main`. It ignores local development changes. If the snapshot is
current but the installed files differ, run
`codex plugin add personal-engineering@personal-harness` from your home
directory and verify again. Open a fresh session after the update to run
the diagnostic.

## Develop

Add skills under `plugins/personal-engineering/skills/`. Bump the root
`plugin.json` version in that plugin when its contents change. Run
`ruby scripts/validate.rb` before publishing. The validator uses Ruby's
standard JSON and YAML libraries.

`instructions/`, `agents/`, `policies/`, `config/` and `evals/` are empty
placeholders. No global instructions, settings, credentials or memory are
distributed by the plugin.
