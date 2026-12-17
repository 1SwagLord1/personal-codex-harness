# Security Engineering selection

17 December 2026 · Harness v1.1 qualification · [Controlled checks](../evals/security.md) · [Installed tools and permissions](../INVENTORY.md)

## Installed CLIs

Use standalone CLIs on explicitly scoped inputs. Keep reports private and record the target revision, files actually covered, rule or database identity and failures. No new service, wrapper, hook or mandatory scan.

| Installed | Reason to select | Boundary |
| --- | --- | --- |
| [Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) | Local secret patterns, entropy and redaction beyond literal Git or ripgrep searches. Directory mode detected a synthetic token and passed a placeholder. | Use a trusted ruleset and review exclusions. A repository-controlled config, ignore file or baseline can hide findings. Directory mode omits history. Findings indicate candidates only. Keep raw matches out of logs, prompts and remote validators. |
| [OSV-Scanner 2.8.0](https://github.com/google/osv-scanner/releases/tag/v2.8.0) | Local multi-ecosystem package matching across supported lockfiles and SBOMs. Covers a different question from secret scanning, dependency listing, registry audit or ShellCheck. | Use [strict offline mode](https://github.com/google/osv-scanner/blob/v2.8.0/docs/offline-mode.md) for private inputs. Pre-stage trusted ecosystem archives separately. Record date, digest, extracted package count and missing ecosystems. A stale or incomplete database limits negative results. |

The tested Gitleaks binary and OSV process ran without network access. The [OSV data flow](https://github.com/google/osv-scanner/blob/v2.8.0/README.md#data-sources-and-privacy) in online mode can disclose package names, versions, ecosystems and file hashes to OSV. Resolution, containers, licenses or deprecations can also query deps.dev or registries. A database download reveals the requested ecosystem and request metadata. `--offline-vulnerabilities` still allows other network features. `--offline` disables call analysis and lacks commit-level coverage. Verify actual package use, reachable behavior and compensating controls separately. The original one-advisory fixture and the full archives answer different coverage questions.

## Local installation

On Apple silicon use the exact publisher release assets and [verification record](../evals/security.md#activation-checks).
Check the stable tag, source commit, release checksum, binary digest and available signed provenance before execution.
Validate a staged build with disposable public inputs and deny network access.
Install each binary mode 0500 in `~/.local/opt/<name>/<version>/bin/<name>` with an absolute
`~/.local/bin/<name>` symlink. Stop on an unexpected existing target.
The [daily detector](../scripts/maintain.py) pins the two installed executable digests.
Keep the previous version through verification of a switch.

For Gitleaks keep a read-only copy of [rules.toml](gitleaks.toml) and a zero-byte `none`
ignore file beside the version's `bin` directory. Check both before use. The release owns the default rules.
Use an explicitly scoped `dir` or `git` input in a clean environment with trusted Git settings.
Supply `--config "$rules" --gitleaks-ignore-path "$empty" --ignore-gitleaks-allow --redact=100 --no-banner`
using absolute trusted paths. Exclude ambient overrides, unreviewed exclusions and baselines.
Capture output outside chat, memory and logs. Return only counts, coverage and approved rule identifiers.
The bare executable does not enforce these options. Paths, commit messages and diagnostics may contain sensitive text
even with redaction. Avoid passing secrets as inputs to the agent. Withhold results on parse errors or missing coverage.
Check the requested history range and actual commits read independently of exit status.

### Offline data

Seven full archives were staged under `~/Library/Caches/osv-scalibr/<ecosystem>/all.zip`.
See [snapshot metadata](../INVENTORY.json) for the public generations and SHA-256 values.
Use `osv-scanner scan source --offline` only on expressly authorized inputs.
Check extraction counts, the actual database loaded, project-local exclusions and missing sources.
An absent ecosystem, missing packages or a failed load leaves coverage open.
Never let a cache miss on private inputs trigger an online retry.

Refresh separately from a clean location with no project inputs. Follow the
[upstream offline instructions](https://github.com/google/osv-scanner/blob/v2.8.0/docs/offline-mode.md).
For the chosen ecosystem download the public `all.zip` from
`https://osv-vulnerabilities.storage.googleapis.com/<URL-encoded-ecosystem>/all.zip`
into staging. Check the generation, timestamp, byte count and published object checksum.
Test ZIP integrity and contents, record SHA-256, then check loading with a public fixture
using `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` pointing at the staging parent of `osv-scalibr`.
Replace the verified archive atomically while idle. Keep a rollback copy until the standard cache loads.
These are cache files and can be evicted. No database or package list is committed.

## Scoped Codex Security evaluation

The latest stable [CLI and SDK 0.14.1](https://github.com/openai/codex-security/releases/tag/npm-v0.14.1) checked here resolve to `f2de46bd277e7e055d4588a728c998acabc00f3e`. The [source plugin](https://github.com/openai/codex-security/blob/npm-v0.14.1/plugins/codex-security/.codex-plugin/plugin.json) says 0.1.95. The separate [official catalog snapshot](https://github.com/openai/plugins/tree/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/codex-security) contains 0.1.33. Verify the actual channel and payload at adoption. These version numbers are independent.

The published `@openai/codex-security` 0.14.1 tarball had SHA-256 `38f89e5feb3b9fb7b6ee36937efea91cdd31411586985339982969e43843f384`. Its bundled plugin manifest and `check-skills` matched the tagged source byte for byte. Its declared Codex CLI and SDK dependencies are both 0.177.4. The running Harness CLI is 0.178.0. The bundled runtime started. End-to-end compatibility remains unproven.

- **Native path.** Codex offers the plugin on demand with authentication on use, a local stdio MCP launcher, skills and connector declarations. The [skill guide](https://github.com/openai/codex-security/blob/npm-v0.14.1/plugins/codex-security/skills/README.md) includes `check-skills`, which can read untrusted material without starting the server. The accepted standalone skill trial used inert text. No MCP launcher was installed.
- **Scope.** Standard examines a repository or selected paths. Diff focuses on changed behavior relative to an identified base. Deep repeats discovery, combines and validates findings across a repository or paths. Use it only when the risk and budget warrant it. A threat model maps assets and trust boundaries. Confirm those against the current system. Path filters can exclude findings while allowing contextual reads. Isolate permissible inputs before invoking any provider.
- **Data and authority.** The [CLI](https://github.com/openai/codex-security/blob/npm-v0.14.1/sdk/typescript/docs/cli.md) stores history in `$CODEX_SECURITY_STATE_DIR/workbench.sqlite3` or `$CODEX_HOME/state/plugins/codex-security/workbench.sqlite3` and can write reports. Model processing can send source context and findings off-device. The synthetic run reached OpenAI with existing stored credentials. See the [failure boundary](../evals/security.md#codex-security). OpenAI, Bedrock, OpenRouter and Fireworks configurations exist. Noninteractive automatic authentication can prefer environment keys to stored login. Review provider, model, authentication, destination and sandbox with the same target and `scan --dry-run --json` before a separately authorized run. A planned provider can differ from the effective managed configuration. Verify the actual destination before sending any protected material. Some requests or protected results require [Trusted Access](https://github.com/openai/codex-security/blob/npm-v0.14.1/README.md). Never infer permission from login.
- **Separation.** Preserve read-only source access and separate private output. `verify-fix` rechecks a saved finding or description against the candidate in a read-only sandbox. Patching, policy writes, ticketing, [external validation](https://github.com/openai/codex-security/blob/npm-v0.14.1/docs/validation-providers.md) and publishing require their own scope. No persistent integration, patching or automatic audit was enabled.

Keep Personal Engineering `review` responsible for material defects and consumers, `verify` for independent regression evidence and coverage, and `correct` for the recurring failure mechanism. Codex Security adds focused threat modeling, skill inspection and finding-specific reassessment. Prefer those narrow methods before adopting the whole plugin.

Prefer the exact official npm release and its matching tagged source for isolated qualification.
The CLI needs Node `^22.13.0 || ^24 || ^26`, a compatible Codex child, scoped source access,
a writable private state directory and existing permitted model access. Diff planning needs Git revisions.
The marketplace snapshot has a different plugin payload. Leave native connection pending until
the selected package, access and enforced boundaries are verified. No additional key, provider or grant is assumed.

## Restricted execution

The [native permission schema](https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/core/config.schema.json)
supports a disposable profile for a single local command. Use a fresh private directory outside the input
tree for `CODEX_HOME`, with this `config.toml`, and a separate empty `HOME`. Only stage the minimum
permitted files in an unrelated directory with no parent Git checkout or project configuration.

```toml
approval_policy = "never"
default_permissions = "inspect"

[permissions.inspect.filesystem]
":minimal" = "read"
":project_roots" = "read"

[permissions.inspect.network]
enabled = false
```

From the staged input root, using absolute paths and a trusted Codex executable, a local read looks like this.

```sh
env -i HOME="$empty_home" CODEX_HOME="$inspection_home" PATH=/opt/homebrew/bin:/usr/bin:/bin \
  /opt/homebrew/bin/codex sandbox -P inspect -- /bin/cat public-fixture.txt
```

Test a permitted read, denied sibling read, denied write and denied network connection before relying on a host.
Keep untrusted skills, plugins and repository instructions inert. Inspect a plain export without hooks or build steps.
Use the [read-only session mode](https://developers.openai.com/codex/agent-approvals-security/)
for authorized review where broad reads and model processing are acceptable.
A local shell restriction does not confine the client, MCP, inherited credentials or model traffic.
Use sanitized fixtures for sensitive or financial work. Keep live credentials and transaction authority outside
the session. Use a disposable isolated machine for untrusted binaries if the required boundary cannot be demonstrated.

The existing [Drive permission](../INVENTORY.md#scope-and-access) permits all actions at the app layer.
The [Drive scope](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) extends
beyond files created with this app. A filesystem sandbox or hidden skill cannot revoke that connection.

## Project choices

- [Semgrep CE 1.189.0](https://github.com/semgrep/semgrep/releases/tag/v1.189.0) is useful when a recurring code pattern has positive and negative fixtures across a project. Use local reviewed rules, `semgrep scan`, [metrics off](https://semgrep.dev/docs/metrics), version checks off and a network boundary. Registry requests, usage metrics and authenticated platform workflows involve different data transfers. Avoid cloud reporting and unreviewed rules. No project rule gap justified global activation.
- [Slither 0.11.6](https://github.com/crytic/slither/releases/tag/0.11.6) is the upstream candidate. The existing CLI reports 0.11.5. Keep compiler, dependencies and Foundry tests pinned by project. Compilation can run project tooling. Restrict it to a trusted, isolated build. Exercise state invariants and recovery through authorized local tests. No production contract, chain or user project was examined.
- Use [Trail of Bits at c8b8821](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins) as selective reference material. Its tool lists and delegation conventions do not enforce permissions in Codex. No marketplace installation or copied skill text.

| Original plugin | Useful question | Where it adds value |
| --- | --- | --- |
| `audit-context-building` | Who owns state and which caller assumptions cross a boundary? | Focused mapping before unfamiliar high-impact review |
| `differential-review` | Which callers depend on changed behavior and what evidence covers them? | High-risk diffs where ordinary review needs historical context |
| `agentic-actions-auditor` | Do workflow inputs, token permissions and delegated actions stay within the approved scope? | CI projects that actually run agents, including reusable workflows |
| `entry-point-analyzer` | Which exposed operations change state and under what authority? | Contract inventory alongside read surfaces and indirect effects |
| `building-secure-contracts` | What properties must survive upgrades, integrations and failure? | Project-specific guidance, secure workflow and maturity checks. Prefer tested properties to an aggregate score. |

Only the two general-purpose CLIs and the standalone skill method received synthetic trials. Other recommendations reflect source inspection and existing local version checks. Reconsider them when a concrete project requires their capability.
