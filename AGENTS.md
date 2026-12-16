# Personal Codex Harness

These rules govern development of this repository. The user and ChatGPT own
architecture and independent review. Codex implements, tests and delivers
changes through pull requests against GitHub `main`. Keep repository materials
in English.

## Instruction scope

Use [native Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md/).
Codex reads the active global instructions from its home directory, then
project instructions from the repository root down to the working directory.
More specific instructions apply within their subtree.

- This file covers the harness project. Each other repository owns its own
  project rules in its root `AGENTS.md`.
- `instructions/global/AGENTS.md` is the canonical global policy source.
  Keep its adjacent discovery override in the repository. Editing or merging
  the source does not install it. Installation requires separate authorization.
- Add nested `AGENTS.md` files only for rules specific to a subsystem.
- Put reusable engineering methods in `plugins/personal-engineering/skills/`.
  Put delegable roles and specializations in `agents/`.
- Use memory for knowledge and past experience. Verify current state and
  obtain authority from the current instructions and user request.

## Delivery

Prefer native Codex mechanisms. Keep private configuration, credentials,
memory, transcripts and corporate material outside Git. Back up user settings
before an authorized local change.

Run `ruby scripts/validate.rb` and test the behavior you change. Increase
the plugin's numeric release version whenever its contents change. Install
only accepted `main` through the [documented marketplace](README.md).
Check installed content with `bash scripts/verify-install.sh` and run
`$personal-engineering:harness-version` in a fresh session after an update.
