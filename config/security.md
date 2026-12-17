# Security Engineering selection

17 December 2026 · Proposal for independent review · [Controlled checks](../evals/security.md) · [Installed tools and permissions](../INVENTORY.md)

## Two general-purpose candidates

Use standalone CLIs on explicitly scoped inputs. Neither candidate was installed globally. Keep reports private and record the target revision, files actually covered, rule or database identity and failures. No new service, wrapper, hook or mandatory scan.

| Candidate | Reason to select | Boundary |
| --- | --- | --- |
| [Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) | Local secret patterns, entropy and redaction beyond literal Git or ripgrep searches. Directory mode detected a synthetic token and passed a placeholder. | Use a trusted ruleset and review exclusions. A repository-controlled config, ignore file or baseline can hide findings. Directory mode omits history. Findings indicate candidates only. Keep raw matches out of logs, prompts and remote validators. |
| [OSV-Scanner 2.8.0](https://github.com/google/osv-scanner/releases/tag/v2.8.0) | Local multi-ecosystem package matching across supported lockfiles and SBOMs. Covers a different question from secret scanning, dependency listing, registry audit or ShellCheck. | Use [strict offline mode](https://github.com/google/osv-scanner/blob/v2.8.0/docs/offline-mode.md) for private inputs. Pre-stage trusted ecosystem archives separately. Record date, digest, extracted package count and missing ecosystems. A stale or incomplete database limits negative results. |

The tested Gitleaks binary and OSV process ran without network access. The [OSV data flow](https://github.com/google/osv-scanner/blob/v2.8.0/README.md#data-sources-and-privacy) in online mode can disclose package names, versions, ecosystems and file hashes to OSV. Resolution, containers, licenses or deprecations can also query deps.dev or registries. A database download reveals the requested ecosystem and request metadata. `--offline-vulnerabilities` still allows other network features. `--offline` disables call analysis and lacks commit-level coverage. Verify actual package use, reachable behavior and compensating controls separately. No registry audit or full database download was needed for the fixture.

## Scoped Codex Security evaluation

The latest stable [CLI and SDK 0.14.1](https://github.com/openai/codex-security/releases/tag/npm-v0.14.1) checked here resolve to `f2de46bd277e7e055d4588a728c998acabc00f3e`. The [source plugin](https://github.com/openai/codex-security/blob/npm-v0.14.1/plugins/codex-security/.codex-plugin/plugin.json) says 0.1.95. The separate [official catalog snapshot](https://github.com/openai/plugins/tree/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/codex-security) contains 0.1.33. Verify the actual channel and payload at adoption. These version numbers are independent.

The published `@openai/codex-security` 0.14.1 tarball had SHA-256 `38f89e5feb3b9fb7b6ee36937efea91cdd31411586985339982969e43843f384`. Its bundled plugin manifest and `check-skills` matched the tagged source byte for byte. Its declared Codex CLI and SDK dependencies are both 0.177.4. The running Harness CLI is 0.178.0. The independent skill trial does not prove compatibility of the bundled server.

- **Native path.** Codex offers the plugin on demand with authentication on use, a local stdio MCP launcher, skills and connector declarations. The [skill guide](https://github.com/openai/codex-security/blob/npm-v0.14.1/plugins/codex-security/skills/README.md) includes `check-skills`, which can read untrusted material without starting the server. Only this method was exercised. The candidates under review were inert text.
- **Scope.** Standard examines a repository or selected paths. Diff focuses on changed behavior relative to an identified base. Deep repeats discovery, combines and validates findings across a repository or paths. Use it only when the risk and budget warrant it. A threat model maps assets and trust boundaries. Confirm those against the current system. Path filters can exclude findings while allowing contextual reads. Isolate permissible inputs before invoking any provider.
- **Data and authority.** The [CLI](https://github.com/openai/codex-security/blob/npm-v0.14.1/sdk/typescript/docs/cli.md) stores history in `$CODEX_SECURITY_STATE_DIR/workbench.sqlite3` or `$CODEX_HOME/state/plugins/codex-security/workbench.sqlite3` and can write reports. Model processing can send source context and findings off-device. The single method trial used Codex with the existing OpenAI account. No full scan provider or entitlement was exercised. OpenAI, Bedrock, OpenRouter and Fireworks configurations exist. Noninteractive automatic authentication can prefer environment keys to stored login. Review provider, model, authentication, destination and sandbox with the same target and `scan --dry-run --json` before a separately authorized run. A planned provider can differ from the effective managed configuration. Verify the actual destination before sending any protected material. Some requests or protected results require [Trusted Access](https://github.com/openai/codex-security/blob/npm-v0.14.1/README.md). Never infer permission from login.
- **Separation.** Preserve read-only source access and separate private output. `verify-fix` rechecks a saved finding or description against the candidate in a read-only sandbox. Patching, policy writes, ticketing, [external validation](https://github.com/openai/codex-security/blob/npm-v0.14.1/docs/validation-providers.md) and publishing require their own scope. No scan, patch or third-party integration was enabled.

Keep Personal Engineering `review` responsible for material defects and consumers, `verify` for independent regression evidence and coverage, and `correct` for the recurring failure mechanism. Codex Security adds focused threat modeling, skill inspection and finding-specific reassessment. Prefer those narrow methods before adopting the whole plugin.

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
