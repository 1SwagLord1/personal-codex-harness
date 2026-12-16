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

## Develop

Add skills under `plugins/personal-engineering/skills/`. Bump the root
`plugin.json` version in that plugin when its contents change. Run
`ruby scripts/validate.rb` before publishing. The validator uses Ruby's
standard JSON and YAML libraries.

`instructions/`, `agents/`, `policies/`, `config/` and `evals/` are empty
placeholders. No global instructions, settings, credentials or memory are
distributed by the plugin.
