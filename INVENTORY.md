# Personal Codex Harness v1.1 qualification inventory

17 December 2026 · [Accepted baseline](https://github.com/1SwagLord1/personal-codex-harness/commit/5df7f3cf6f57af9813fffccf90c9a93abbed51d9) · [Machine-readable inventory](INVENTORY.json) · [Capability gaps](CAPABILITY_GAPS.md)

This snapshot includes the accepted Personal Engineering 0.7.0 and seven explicit public NMT entries. The local additions are two [security CLIs](config/security.md) and 30 native discovery exclusions. Codex Security remains disconnected. The CLI and bundled app-server returned identical plugin, skill, hook and MCP name lists at user scope. The separate hosted session had a different catalog. Listed tools indicate discovery only. No account access or successful invocation is inferred from a name.

Reproduce the local view with `config/read`, `skills/list`, `hooks/list`, `plugin/list`, `mcpServerStatus/list`, `experimentalFeature/list` on each client, then compare the CLI feature listing and installed manifests. No private paths, workspace names, command arguments from users, credential values, memory records, session identifiers or project trust entries are included. Only the authorized Harness root was compared with the user scope. Other project overlays and inactive caches remain outside this snapshot.

## Runtime and local ownership

CLI 0.178.0, Desktop 26.1212.42035, bundled server 0.178.0-alpha.5. Parent and default workers use gpt-6.2-sol and ultra, Standard with no service tier override. Each has 256,000 configured tokens and total compaction accounting. Native Memory V1 and Claude-Mem 17.12.0 coexist. The installed policy, six role files and plugin tree match the accepted baseline.

User roles — `pe-architect`, `pe-diagnostician`, `pe-explorer`, `pe-implementer`, `pe-reviewer`, `pe-verifier`.

Programmatic tools — `git 2.54.0`, `gh 2.96.0`, `rg 16.0.0`, `codegraph 1.6.7`, `gitleaks 8.30.1`, `osv-scanner 2.8.0`. CodeGraph uses the CLI. Its telemetry and independent update check are disabled. OSV has seven [offline archives](config/security.md#offline-data) totaling 276,057,412 bytes. The JSON inventory records each generation and digest.

The single daily Harness job `local.personal-harness.maintenance` runs at 00:38 local. The installed script matches this qualification source. It detects changes for `codex`, `claude-mem`, `node`, `bun`, `npm`, `nmt`, `gitleaks`, `osv-scanner`. Only eligible CodeGraph patches can be applied automatically. Direct probes reported both security CLIs and NMT current, Claude-Mem 17.13.0 pending. The next scheduled run of this revision was not observed. Desktop and hosted OpenAI Docs follow vendor controls. Personal Engineering follows accepted main. See [maintenance](config/maintenance.md).

## Scope and access

Both app-servers returned `danger-full-access`, `approval_policy = "never"` and `approvals_reviewer = "user"`. These settings provide no general filesystem containment or approval prompt. The reviewer field alone adds no gate. A human grant, app permissions, account policies, destination scope and actual credential validity remain separate. Existing settings were left intact.

At the Harness root, `config/read` reported the same user and system layers and selected runtime values as the user probe. `AGENTS.md` and the marketplace declaration apply. No root `AGENTS.override.md`, `.codex/config.toml`, `.codex/hooks.json`, `.codex/agents` or `.agents/skills` was present. Nested instructions apply only in their subtrees. No other working project was inspected.

| Evidence | Access actually established |
| --- | --- |
| Codex and GitHub | Existing ChatGPT sign-in completed a fresh task. GitHub CLI performed the authorized integration. A separate connector read matched the accepted inventory blob. Neither result grants access elsewhere. |
| Claude-Mem and OpenAI Docs | Scoped retrieval succeeded from a fresh worker. Native summaries were present in parent and worker. Docs startup was pending on one turn. Both public MCP calls succeeded separately. |
| Hosted permissions | GitHub, Sites, LinkedIn and ChatGPT Space follow the low-risk default. One Google Drive connection has an explicit “Allow all actions” override. The 12 listed scopes cover identity, full Drive, file and read-only access plus Docs, Sheets and Slides read/write and read-only access. The 49 Drive operations include 30 read and 19 write-capable hints. Actual access depends on resource permissions. No Drive file or setting was touched. |
| Conflicting surfaces | Local entries exist for Context7 and Engram. Hosted permission lookup returned “not installed” by name and ID. Treat effective access as unconfirmed. Disabled skill names do not disable MCP tools. |

## Local command probes

Versions come from client output. Other hits establish PATH resolution only. A miss does not exclude project-local packages. No containers, clusters or real project tests were started. The local Docker server returned 29.10.1. Kubernetes and Helm checks covered clients only. `xcodebuild` and `xctrace` resolved to launchers but require full Xcode with the active toolchain.

| Area | Reported versions | Other PATH hits | Absent from PATH |
| --- | --- | --- | --- |
| containers | `docker 29.10.1`, `kubectl 1.36.1`, `helm 4.2.3` | — | `podman`, `colima`, `orbctl`, `nerdctl`, `k3d`, `minikube` |
| tests | `pytest 9.0.2`, `npm 12.2.3`, `cargo 1.93.0`, `forge 1.5.1`, `anvil 1.5.1`, `cast 1.5.1`, `solc 0.8.37`, `swift 6.4.2` | `uvx`, `npx`, `xcodebuild` | `tox`, `jest`, `vitest`, `playwright`, `dotnet`, `go` |
| defense | `gitleaks 8.30.1`, `osv-scanner 2.8.0`, `slither 0.11.5`, `shellcheck 0.11.0`, `openssl 3.3.6` | `codesign`, `spctl`, `sandbox-exec` | `semgrep`, `trivy`, `snyk`, `grype`, `syft`, `cosign`, `pip-audit`, `govulncheck`, `cargo-audit`, `actionlint`, `bandit`, `detect-secrets`, `trufflehog` |
| profiling | — | `sample`, `xctrace`, `xcrun`, `time`, `leaks`, `vmmap` | `instruments`, `hyperfine`, `perf`, `py-spy`, `memray` |
| packages | `brew 6.0.15`, `npm 12.2.3`, `pnpm 10.26.0`, `bun 1.4.5`, `node 26.15.0`, `pip3 25.3`, `uv 0.9.15`, `gem 3.0.3`, `bundle 1.17.2`, `rustup 1.29.3`, `gh 2.96.0`, `git 2.54.0`, `python3 3.13.11`, `ruby 2.6.10p210` | `jq` | `yarn`, `corepack`, `deno`, `pipx`, `poetry`, `conda`, `composer`, `mvn`, `gradle` |

## Marketplaces and plugins

The 25 rows below were installed and enabled in both plugin lists. Twelve also have explicit user enablement. The curated remote catalog is supplied by the platform. Cache versions identify local files, not a running cloud backend. App slugs are catalog identifiers.

| Marketplace | Plugin | Display | Cached version | Explicit user enable |
| --- | --- | --- | --- | --- |
| openai-primary-runtime | documents | documents | 26.1216.10124 | yes |
| openai-primary-runtime | pdf | pdf | 26.1216.10124 | yes |
| openai-primary-runtime | spreadsheets | spreadsheets | 26.1216.10124 | yes |
| openai-primary-runtime | presentations | presentations | 26.1216.10124 | yes |
| openai-primary-runtime | template-creator | template-creator | 26.1216.10124 | yes |
| claude-mem-local | claude-mem | claude-mem | 17.12.0 | yes |
| openai-bundled | codex-app-tools | codex-app-tools | 26.1212.42035 | yes |
| openai-bundled | browser | browser | 26.1212.42035 | yes |
| openai-bundled | unified-computer-use | unified-computer-use | 26.1212.42035 | yes |
| openai-bundled | computer-use | computer-use | 1.0.1002552 | yes |
| openai-bundled | visualize | visualize | 1.0.132 | yes |
| personal-harness | personal-engineering | personal-engineering | 0.7.0 | yes |
| openai-curated-remote | google-drive | google-drive | 0.1.32 | platform |
| openai-curated-remote | github | github | 0.1.13-77c10e110b37 | platform |
| openai-curated-remote | app-69949aa62bf48191be5e57a01202beca | LinkedIn | 1.0.0 | platform |
| openai-curated-remote | app-69ef18c674308191a2f952431f91ea61 | Context7 | 1.0.0 | platform |
| openai-curated-remote | cloud-environment | cloud-environment | 0.2.12 | platform |
| openai-curated-remote | app-6a438975e2488191923ab04c4fea893d | Engram | 2.1.0 | platform |
| openai-curated-remote | openai-templates | openai-templates | 0.1.1 | platform |
| openai-curated-remote | pages | pages | 0.1.50 | platform |
| openai-curated-remote | sites | sites | 1.2.8 | platform |
| openai-curated-remote | plugin-management | plugin-management | 0.1.2-proactive.1 | platform |
| openai-curated-remote | work-pets | work-pets | 0.1.10 | platform |
| openai-curated-remote | video-tool | video-tool | 0.3.6 | platform |
| openai-curated-remote | visualize | visualize | 1.1.0 | platform |

## Local skill discovery

Both clients returned 41 enabled names each at user scope and the Harness root, down from 71. These include 17 Personal Engineering, seven explicit-only NMT, four Claude-Mem and 13 platform entries. [Qualified exclusions](config/claude-mem-skills.md) control discovery only.

**claude-mem@claude-mem-local** — `claude-mem:backup-setup`, `claude-mem:codex-setup`, `claude-mem:how-it-works`, `claude-mem:mem-search`.

**documents@openai-primary-runtime** — `documents:documents`.

**pdf@openai-primary-runtime** — `pdf:pdf`.

**personal-engineering@personal-harness** — `personal-engineering:architect`, `personal-engineering:autonomous-run`, `personal-engineering:correct`, `personal-engineering:deliver`, `personal-engineering:diagnose`, `personal-engineering:edit`, `personal-engineering:eval`, `personal-engineering:harness-version`, `personal-engineering:implement`, `personal-engineering:investigate`, `personal-engineering:optimize`, `personal-engineering:refactor`, `personal-engineering:review`, `personal-engineering:specify`, `personal-engineering:technical-writing`, `personal-engineering:verify`, `personal-engineering:write`.

**presentations@openai-primary-runtime** — `presentations:Presentations`.

**spreadsheets@openai-primary-runtime** — `spreadsheets:Spreadsheets`, `spreadsheets:excel-live-control`.

**system** — `create-statusline`, `imagegen`, `openai-docs`, `review-agent`, `skill-creator`, `skill-installer`.

**template-creator@openai-primary-runtime** — `template-creator:template-creator`.

**visualize@openai-bundled** — `visualize:visualize`.

**User skills, explicit only** — `nmt-analyze-interviews`, `nmt-chat`, `nmt-craft-go-to-market`, `nmt-craft-value-proposition`, `nmt-diagnose`, `nmt-market-research`, `nmt-product-requirements`. The [NMT 0.6.18 pack](config/nmt.md) is limited to authorized noncommercial scenarios. No updater entry or embedded version request is active.

**Pre-existing user exclusions** — `app-6a438975e2488191923ab04c4fea893d:recall-topic`, `app-6a438975e2488191923ab04c4fea893d:recent-memories`, `app-6a438975e2488191923ab04c4fea893d:remember-this`, `app-6a438975e2488191923ab04c4fea893d:vault-reference`, `google-drive:google-docs`, `google-drive:google-drive`, `google-drive:google-drive-comments`, `google-drive:google-sheets`, `google-drive:google-slides`. These names were outside the local discovery list.

**Disabled Claude-Mem names** — `claude-mem:2026`, `claude-mem:agent-cost-report`, `claude-mem:babysit`, `claude-mem:build`, `claude-mem:build-and-release`, `claude-mem:ccs-align`, `claude-mem:childhood`, `claude-mem:cloud-sync`, `claude-mem:design-is`, `claude-mem:do`, `claude-mem:gbrain`, `claude-mem:handoff`, `claude-mem:knowledge-agent`, `claude-mem:learn-codebase`, `claude-mem:make-plan`, `claude-mem:mode-creator`, `claude-mem:oh-my-issues`, `claude-mem:owner-goals`, `claude-mem:pathfinder`, `claude-mem:release`, `claude-mem:request-progress`, `claude-mem:screenpipe`, `claude-mem:set-mode`, `claude-mem:smart-explore`, `claude-mem:standup`, `claude-mem:timeline-report`, `claude-mem:version-bump`, `claude-mem:weekly-digests`, `claude-mem:what-the`, `claude-mem:wowerpoint`.

## Active hooks

These seven commands remain enabled and trusted on both clients. [Observed capture and search](evals/security.md#memory-and-discovery) show 106,079 of 106,079 eligible documents indexed at 07:58:11 UTC, 118,850 vector chunks, no failed or orphan vectors, queue depth one with processing active and no parked sessions. Registration does not prove every event fired.

| Event | Handler | Matcher |
| --- | --- | --- |
| SessionStart | `claude-mem hook codex context` | `startup\|resume\|clear\|compact\|fork` |
| UserPromptSubmit | `claude-mem hook codex session-init` | all |
| PreToolUse | `claude-mem hook codex file-context` | `^Bash$\|^mcp__.+__(read\|view\|cat)(_file\|_files)?$\|^Grep$\|^Glob$\|^memory_search$\|^memory$\|^mcp__.+__memory_search$` |
| PostToolUse | `claude-mem hook codex observation` | `.*` |
| Stop | `claude-mem hook codex summarize` | all |
| PostCompact | `claude-mem hook codex post-compact` | all |
| SubagentStart | `claude-mem hook codex subagent-context` | all |

## MCP servers and advertised tools

User configuration enables node_repl and openaiDeveloperDocs and disables the computer-use server entry. Platform bridges have their own registration. Both status lists returned seven names and 298 tool entries, including zero-tool statuses. Tool discovery does not confirm that an integration is signed in, active as a memory store, or permitted for a particular operation.

### Operation boundaries

`mcpServerStatus/list` returned `bearerToken` for `codex_apps` and `unsupported` for the other six. The latter is a protocol status, with no conclusion about access. See `mcp_hints` in [JSON](INVENTORY.json) for the exact operation names in each read-only class, unknowns, destructive and open-world flags. Hints describe the server contract. Inspect arguments and downstream actions before use.

| Surface | Read examples | Possible effects or limits |
| --- | --- | --- |
| `codex_apps` | 149 tools marked read-only, including GitHub fetch, Drive get, Sites status, Space read and plugin search | 118 marked non-read-only, including 55 destructive hints. File, comment, permission, scheduling, PR, deployment, settings and memory changes. Document commands depend on their payload. |
| `mcp-search` | 14 read hints including timeline, observation and work-state reads | Import is marked non-read-only. Seven missing hints include memory save, work-state writes and corpus operations. Check effects before use. |
| `openaiDeveloperDocs` | Search and fetch only | Requests send terms or URLs to a hosted endpoint. Use public inputs. |
| `node_repl` and `cua_repl` | Inspection depends on supplied code | JavaScript, process state and GUI actions can change files or external state even when the wrapper carries a read hint. |
| `codex_app` and `computer-use` | No methods advertised | Other bridges can operate independently. |

### codex_app (0)

No tools advertised.

### codex_apps (267)

**automations**

`automations.peek`, `automations.update`

**chatgpt_space**

`chatgpt_space.attach_automation_to_page`, `chatgpt_space.create_page`, `chatgpt_space.create_page_visualization`, `chatgpt_space.create_presentation`, `chatgpt_space.create_space`, `chatgpt_space.create_template`, `chatgpt_space.duplicate_page`, `chatgpt_space.edit_page`, `chatgpt_space.edit_page_metadata`

`chatgpt_space.execute_artifact_code`, `chatgpt_space.find_pages`, `chatgpt_space.get_artifact_execution_status`, `chatgpt_space.get_page_sharing`, `chatgpt_space.get_presentation_import_status`, `chatgpt_space.get_sharing_availability`, `chatgpt_space.get_space`, `chatgpt_space.get_space_sharing`, `chatgpt_space.inspect_artifact`

`chatgpt_space.inspect_page_reference`, `chatgpt_space.list_page_automations`, `chatgpt_space.list_page_comments`, `chatgpt_space.list_pages`, `chatgpt_space.list_spaces`, `chatgpt_space.manage_page_comment`, `chatgpt_space.move_page`, `chatgpt_space.patch_page`, `chatgpt_space.progress_update`

`chatgpt_space.read_page`, `chatgpt_space.read_page_changes`, `chatgpt_space.read_page_reference`, `chatgpt_space.read_page_transcript`, `chatgpt_space.reply_page_comment`, `chatgpt_space.search_page_file_references`, `chatgpt_space.search_sharing_recipients`, `chatgpt_space.search_templates`, `chatgpt_space.submit_presentation_import`

`chatgpt_space.trash_page`, `chatgpt_space.trash_space`, `chatgpt_space.update_page_sharing`, `chatgpt_space.update_space_sharing`, `chatgpt_space.upload_artifact_images`, `chatgpt_space.use_native_template`, `chatgpt_space.write_page_reference`

**codex_document_control**

`codex_document_control.execute_document_command`, `codex_document_control.get_document_tool_schemas`, `codex_document_control.list_document_sessions`

**context7**

`context7.query-docs`, `context7.resolve-library-id`

**engram**

`engram.append_messages`, `engram.create_conversation`, `engram.delete_conversation`, `engram.get_conversation`, `engram.list_conversations`, `engram.memory_status`, `engram.search`, `engram.whoami`

**github**

`github.add_comment_to_issue`, `github.add_issue_assignees`, `github.add_issue_labels`, `github.add_reaction_to_issue_comment`, `github.add_reaction_to_pr`, `github.add_reaction_to_pr_review_comment`, `github.add_review_to_pr`, `github.compare_commits`, `github.convert_pull_request_to_draft`

`github.create_blob`, `github.create_branch`, `github.create_commit`, `github.create_file`, `github.create_issue`, `github.create_pull_request`, `github.create_tree`, `github.delete_file`, `github.dismiss_pull_request_review`

`github.download_user_content`, `github.download_workflow_artifact`, `github.enable_auto_merge`, `github.fetch`, `github.fetch_blob`, `github.fetch_commit`, `github.fetch_commit_workflow_runs`, `github.fetch_file`, `github.fetch_issue`

`github.fetch_issue_comments`, `github.fetch_pr`, `github.fetch_pr_comments`, `github.fetch_pr_file_patch`, `github.fetch_pr_patch`, `github.fetch_workflow_job_logs`, `github.fetch_workflow_job_steps`, `github.fetch_workflow_run_artifacts`, `github.fetch_workflow_run_jobs`

`github.get_commit_combined_status`, `github.get_issue_comment_reactions`, `github.get_pr_diff`, `github.get_pr_info`, `github.get_pr_mergeability`, `github.get_pr_reactions`, `github.get_pr_review_comment_reactions`, `github.get_pr_statuses`, `github.get_profile`

`github.get_repo`, `github.get_repo_collaborator_permission`, `github.get_user_login`, `github.get_users_recent_prs_in_repo`, `github.label_pr`, `github.list_installations`, `github.list_installed_accounts`, `github.list_pr_changed_filenames`, `github.list_pull_request_review_threads`

`github.list_pull_request_reviews`, `github.list_recent_issues`, `github.list_repositories`, `github.list_repositories_by_affiliation`, `github.list_repositories_by_installation`, `github.list_user_org_memberships`, `github.list_user_orgs`, `github.lock_issue_conversation`, `github.mark_pull_request_ready_for_review`

`github.merge_pull_request`, `github.remove_issue_assignees`, `github.remove_issue_label`, `github.remove_pull_request_reviewers`, `github.remove_reaction_from_issue_comment`, `github.remove_reaction_from_pr`, `github.remove_reaction_from_pr_review_comment`, `github.reply_to_review_comment`, `github.request_pull_request_reviewers`

`github.rerun_failed_workflow_run_jobs`, `github.rerun_workflow_job`, `github.resolve_review_thread`, `github.search`, `github.search_branches`, `github.search_commits`, `github.search_installed_repositories_streaming`, `github.search_installed_repositories_v2`, `github.search_issues`

`github.search_prs`, `github.search_repositories`, `github.unlock_issue_conversation`, `github.unresolve_review_thread`, `github.update_file`, `github.update_issue`, `github.update_issue_comment`, `github.update_pull_request`, `github.update_ref`

`github.update_review_comment`

**google_drive**

`google_drive.batch_update_document`, `google_drive.batch_update_presentation`, `google_drive.batch_update_spreadsheet`, `google_drive.bulk_update_file_comments`, `google_drive.copy_file`, `google_drive.copy_sheet_to_spreadsheet`, `google_drive.create_file`, `google_drive.create_folder`, `google_drive.create_presentation_from_template`

`google_drive.delete_file`, `google_drive.duplicate_sheet_in_new_spreadsheet`, `google_drive.export_file`, `google_drive.fetch`, `google_drive.fetch_file_revision`, `google_drive.find_document_text_range`, `google_drive.get_document`, `google_drive.get_document_comments`, `google_drive.get_document_paragraph_range`

`google_drive.get_document_tables`, `google_drive.get_document_text`, `google_drive.get_file_comments`, `google_drive.get_file_metadata`, `google_drive.get_presentation`, `google_drive.get_presentation_comments`, `google_drive.get_presentation_outline`, `google_drive.get_presentation_tables`, `google_drive.get_presentation_text`

`google_drive.get_profile`, `google_drive.get_slide`, `google_drive.get_slide_thumbnail`, `google_drive.get_spreadsheet_cells`, `google_drive.get_spreadsheet_comments`, `google_drive.get_spreadsheet_metadata`, `google_drive.get_spreadsheet_range`, `google_drive.import_document`, `google_drive.import_presentation`

`google_drive.import_spreadsheet`, `google_drive.list_drives`, `google_drive.list_file_revisions`, `google_drive.list_folder`, `google_drive.list_folder_page`, `google_drive.recent_documents`, `google_drive.remove_public_link_access`, `google_drive.search`, `google_drive.search_spreadsheet_rows`

`google_drive.share_file`, `google_drive.trash_file`, `google_drive.update_file`, `google_drive.upload_file`

**hotline**

`hotline.get_local_hotline`

**linkedin**

`linkedin.linkedin_search_people`

**pets**

`pets.adopt`, `pets.create_pet`, `pets.delete_pet`, `pets.get_pet_download_link`, `pets.list_pets`, `pets.prepare_pet_upload`, `pets.select_pet`, `pets.share_pet`, `pets.unshare_pet`

`pets.update_pet`, `pets.validate_pet_spritesheet`

**plugin_management**

`plugin_management.get_app_permissions`, `plugin_management.get_plugin_dependencies`, `plugin_management.search_plugins`, `plugin_management.suggest_plugins`, `plugin_management.uninstall_app`, `plugin_management.update_app_permissions`

**safety_settings**

`safety_settings.get_family_info`, `safety_settings.get_parental_controls`, `safety_settings.get_trusted_contact`, `safety_settings.prepare_parental_control_update`, `safety_settings.update_parental_control`

**sites**

`sites.add_custom_domain`, `sites.change_site_slug`, `sites.check_slug_availability`, `sites.create_schedule`, `sites.create_site`, `sites.create_source_repository_write_credential`, `sites.delete_site`, `sites.deploy_private_site_version`, `sites.deploy_site_version`

`sites.generate_siwc_bypass_token`, `sites.get_capabilities`, `sites.get_database_overview`, `sites.get_database_table_rows`, `sites.get_deployment_status`, `sites.get_environment`, `sites.get_environment_variables`, `sites.get_project`, `sites.get_site`

`sites.get_site_analytics_overview`, `sites.get_site_version`, `sites.get_site_worker_logs`, `sites.list_custom_domains`, `sites.list_projects`, `sites.list_site_analytics_events`, `sites.list_site_versions`, `sites.list_sites`, `sites.list_sites_creator_control_panel_projects`

`sites.query_site_analytics_event`, `sites.read_database_overview`, `sites.read_database_table_rows`, `sites.refresh_custom_domain_status`, `sites.remix_site`, `sites.remove_custom_domain`, `sites.save_site_version`, `sites.save_version_and_deploy_private`, `sites.update_access`

`sites.update_environment`, `sites.update_environment_variables`, `sites.update_site_access`, `sites.update_site_metadata`, `sites.validate_suggested_schedule`

**video_understanding**

`video_understanding.get_metadata`, `video_understanding.video_tool_info`, `video_understanding.video_tool_mock_media`, `video_understanding.video_view`

### computer-use (0)

No tools advertised.

### cua_repl (3)

`js`, `js_reset`, `turn_ended`

### mcp-search (22)

`build_corpus`, `dumb_search`, `get_observations`, `get_review_stack`, `get_tool_uses`, `get_transcript_segment`, `import_review_cards`, `important_workflow`, `list_corpora`

`prime_corpus`, `query_corpus`, `rebuild_corpus`, `reprime_corpus`, `save_memory`, `search`, `session_start_context`, `smart_outline`, `smart_search`

`smart_unfold`, `timeline`, `work_state_read`, `work_state_write`

### node_repl (4)

`js`, `js_add_node_module_dir`, `js_reset`, `turn_ended`

### openaiDeveloperDocs (2)

`fetch_openai_doc`, `search_openai_docs`

## Native commands and functions

Interaction, task continuation, Goals, memory, compaction, skill and plugin discovery, custom agents, approval handling and session lifecycle are native surfaces. Commands come from CLI help. Requests come from the CLI-generated ClientRequest schema with and without experimental methods. A schema entry describes a protocol capability, not a live grant or effective feature switch.

### CLI commands

`agents`, `exec`, `review`, `login`, `logout`, `mcp`, `plugin`, `app-server`, `remote-control`

`app`, `completion`, `update`, `doctor`, `sandbox`, `debug`, `resume`, `queue`, `archive`

`delete`, `migrate-rollouts`, `migrate-nfs-db`, `unarchive`, `fork`, `exec-server`, `features`, `help`

### App server requests

`account/gatewayOAuth/cancel`, `account/gatewayOAuth/login`, `account/gatewayOAuth/read`, `account/login/cancel`, `account/login/start`, `account/logout`, `account/rateLimitResetCredit/consume`, `account/rateLimits/read`, `account/read`

`account/securitySetup/read`, `account/sendAddCreditsNudgeEmail`, `account/usage/read`, `account/workspaceMessages/read`, `app/installed`, `app/list`, `app/read`, `command/exec`, `command/exec/resize`

`command/exec/terminate`, `command/exec/write`, `config/batchWrite`, `config/mcpServer/reload`, `config/read`, `config/value/write`, `configRequirements/read`, `experimentalFeature/enablement/set`, `experimentalFeature/list`

`externalAgentConfig/detect`, `externalAgentConfig/import`, `externalAgentConfig/import/readHistories`, `externalAgentConfig/import/recordHistory`, `feedback/save`, `feedback/upload`, `fs/copy`, `fs/createDirectory`, `fs/getMetadata`

`fs/readDirectory`, `fs/readFile`, `fs/remove`, `fs/unwatch`, `fs/watch`, `fs/writeFile`, `fuzzyFileSearch`, `hooks/list`, `initialize`

`marketplace/add`, `marketplace/remove`, `marketplace/upgrade`, `mcpServer/oauth/login`, `mcpServer/resource/read`, `mcpServer/tool/call`, `mcpServerStatus/list`, `model/list`, `modelProvider/capabilities/read`

`modelProvider/config/write`, `modelProvider/default/set`, `modelProvider/list`, `permissionProfile/list`, `plugin/install`, `plugin/installed`, `plugin/list`, `plugin/read`, `plugin/reconcile`

`plugin/share/checkout`, `plugin/share/delete`, `plugin/share/list`, `plugin/share/save`, `plugin/share/updateTargets`, `plugin/skill/read`, `plugin/uninstall`, `review/start`, `skills/config/write`

`skills/extraRoots/set`, `skills/list`, `thread/approveGuardianDeniedAction`, `thread/archive`, `thread/attachment/add`, `thread/attachment/list`, `thread/attachment/remove`, `thread/attachmentOwner/list`, `thread/compact/start`

`thread/delete`, `thread/fork`, `thread/goal/clear`, `thread/goal/get`, `thread/goal/set`, `thread/inject_items`, `thread/items/list`, `thread/list`, `thread/loaded/list`

`thread/metadata/update`, `thread/name/set`, `thread/read`, `thread/resume`, `thread/revert`, `thread/section/move`, `thread/shellCommand`, `thread/start`, `thread/turns/list`

`thread/unarchive`, `thread/unsubscribe`, `threadSection/create`, `threadSection/delete`, `threadSection/list`, `threadSection/update`, `turn/interrupt`, `turn/start`, `turn/steer`

`windowsSandbox/readiness`, `windowsSandbox/setupStart`

### Additional experimental requests

`account/bedrock/checkGovCloudRequirements`, `account/bedrock/discover`, `account/bedrock/setup`, `account/gcp/setup`, `account/voiceSettings/read`, `account/voiceSettings/write`, `accountSession/add`, `accountSession/list`, `accountSession/switch`

`collaborationMode/list`, `environment/add`, `environment/info`, `environment/status`, `fs/createUniqueDirectory`, `fuzzyFileSearch/sessionStart`, `fuzzyFileSearch/sessionStop`, `fuzzyFileSearch/sessionUpdate`, `mcpServer/event/stream/start`

`mcpServer/event/stream/stop`, `memory/reset`, `memory/status`, `mock/experimentalMethod`, `plugin/search`, `process/kill`, `process/resizePty`, `process/spawn`, `process/writeStdin`

`project/create`, `project/delete`, `project/import`, `project/list`, `project/move`, `project/read`, `project/update`, `remoteControl/client/list`, `remoteControl/client/revoke`

`remoteControl/disable`, `remoteControl/enable`, `remoteControl/pairing/start`, `remoteControl/pairing/status`, `remoteControl/status/read`, `rollout/compress`, `server/diagnostics`, `thread/backgroundTerminals/clean`, `thread/backgroundTerminals/list`

`thread/backgroundTerminals/terminate`, `thread/decrement_elicitation`, `thread/environment/attach`, `thread/guardianReview`, `thread/images/read`, `thread/increment_elicitation`, `thread/items/read`, `thread/memory/read`, `thread/memoryMode/set`

`thread/metadata/list`, `thread/prediction/request`, `thread/prepareApprovedPlan`, `thread/queue/add`, `thread/queue/delete`, `thread/queue/list`, `thread/queue/reorder`, `thread/queue/start`, `thread/queue/update`

`thread/readState/update`, `thread/realtime/appendAudio`, `thread/realtime/appendSpeech`, `thread/realtime/appendText`, `thread/realtime/list`, `thread/realtime/listVoices`, `thread/realtime/start`, `thread/realtime/stop`, `thread/sample`

`thread/sample/cancel`, `thread/search`, `thread/search/cancel`, `thread/search/stream`, `thread/search/stream/cancel`, `thread/searchOccurrences`, `thread/settings/update`, `thread/timeline/list`, `turn/settings/update`

`userVerification/cancel`, `userVerification/delete`, `userVerification/enroll`, `userVerification/status`, `userVerification/verify`

## Feature flags

All 254 registry entries, including disabled, deprecated and removed names. Both clients use the same stage, value and default except where shown. The CLI listing agrees on all values. The registry calls experimental features beta. Removed names can retain a true value without a supported switch. Agent availability also depends on the thread, model and effort.

| Flag | CLI stage / value / default | Bundled if different |
| --- | --- | --- |
| `agent_message_board` | underDevelopment / off / off |  |
| `agent_message_board_mcp` | underDevelopment / off / off |  |
| `analytics_plan_history` | beta / off / off |  |
| `api_key_cyber_access_programs` | stable / on / on |  |
| `api_key_model_discovery` | stable / on / on |  |
| `app_server_websocket_compression` | underDevelopment / off / off |  |
| `apply_patch_freeform` | removed / off / off |  |
| `apply_patch_preserve_line_endings` | removed / off / off |  |
| `apply_patch_streaming_events` | underDevelopment / off / off |  |
| `apps` | stable / on / on |  |
| `apps_early_resource_discovery` | underDevelopment / off / off |  |
| `apps_mcp_path_override` | removed / off / off |  |
| `artifact` | underDevelopment / off / off |  |
| `async_compaction` | underDevelopment / off / off |  |
| `async_compaction_root_only` | underDevelopment / off / off |  |
| `auth_elicitation` | stable / on / on |  |
| `background_paginated_rollout_migration` | underDevelopment / off / off |  |
| `bedrock_setup_wizard` | stable / on / on |  |
| `browser_annotation_api` | stable / on / on |  |
| `browser_use` | stable / on / on |  |
| `browser_use_external` | stable / on / on |  |
| `browser_use_full_cdp_access` | stable / on / on |  |
| `catalog_apps_instructions` | underDevelopment / off / off |  |
| `chatgpt_account_switching` | underDevelopment / off / off |  |
| `chronicle` | underDevelopment / off / off |  |
| `cli_daybreak` | stable / on / on |  |
| `cli_resume_account_check` | underDevelopment / off / off |  |
| `code_mode` | underDevelopment / off / off |  |
| `code_mode_all_tools_schema` | underDevelopment / off / off |  |
| `code_mode_buffered_exec` | removed / off / off |  |
| `code_mode_host` | stable / on / on |  |
| `code_mode_host_grpc` | removed / off / off |  |
| `code_mode_host_output_truncation` | stable / on / on |  |
| `code_mode_interrupt` | stable / on / on |  |
| `code_mode_mcp_result_dedup` | underDevelopment / off / off |  |
| `code_mode_only` | underDevelopment / off / off |  |
| `code_mode_only_strict_3p_tools` | underDevelopment / off / off |  |
| `code_mode_prewarm` | underDevelopment / off / off |  |
| `code_mode_schema_composition` | underDevelopment / off / off |  |
| `code_mode_tool_description_first` | removed / off / off |  |
| `code_mode_tool_search` | underDevelopment / off / off |  |
| `codex_apps_mcp_2026_07_28` | underDevelopment / off / off |  |
| `codex_git_commit` | removed / off / off |  |
| `collaboration_modes` | removed / on / on |  |
| `command_sessions_world_state` | stable / on / on |  |
| `compact_filesystem_context` | underDevelopment / off / off |  |
| `compaction_image_budget` | stable / on / on |  |
| `compress_skill_paths` | underDevelopment / off / off |  |
| `computer_use` | stable / on / on |  |
| `concurrent_reasoning_summaries` | stable / on / on |  |
| `config_tools` | underDevelopment / off / off |  |
| `connector_tool_result_passthrough` | underDevelopment / off / off |  |
| `content_item_kinds` | stable / on / on |  |
| `context_management` | underDevelopment / off / off |  |
| `credential_masking` | underDevelopment / off / off |  |
| `critical_path_timing` | underDevelopment / off / off |  |
| `current_time_reminder` | underDevelopment / off / off |  |
| `cwd_relative_turn_diffs` | underDevelopment / off / off |  |
| `daemon_auto_start` | stable / on / on |  |
| `daemon_updates` | stable / on / on |  |
| `daybreak_program_propagation` | underDevelopment / off / off |  |
| `default_mode_request_user_input` | underDevelopment / off / off |  |
| `defer_async_user_messaging` | stable / on / on |  |
| `defer_current_time_tool` | underDevelopment / off / off |  |
| `defer_environment_context` | underDevelopment / off / off |  |
| `defer_goal_tools` | stable / on / on |  |
| `defer_image_generation` | underDevelopment / off / off |  |
| `defer_mailbox_preemption` | underDevelopment / off / off |  |
| `deferred_executor` | underDevelopment / off / off |  |
| `deferred_tool_world_state` | stable / on / on |  |
| `elevated_windows_sandbox` | removed / off / off |  |
| `enable_fanout` | removed / off / off |  |
| `enable_mcp_apps` | underDevelopment / off / off |  |
| `enable_request_compression` | stable / on / on |  |
| `exec_permission_approvals` | underDevelopment / off / off |  |
| `executed_tool_call_metadata` | underDevelopment / off / off |  |
| `executor_capability_discovery` | underDevelopment / off / off |  |
| `executor_capability_discovery_v2` | underDevelopment / off / off |  |
| `experimental_windows_sandbox` | removed / off / off |  |
| `external_agent_memory_import` | underDevelopment / off / off |  |
| `external_migration` | removed / off / off |  |
| `fast_mode` | stable / on / on |  |
| `file_backed_tool_audio` | underDevelopment / off / off |  |
| `gateway_setup_wizard` | stable / on / on |  |
| `gcp_setup_wizard` | stable / on / on |  |
| `goals` | stable / on / on |  |
| `guardian_approval` | stable / on / on |  |
| `guardian_audio_transcription` | underDevelopment / off / off |  |
| `guardian_conversation_history_tools` | underDevelopment / off / off |  |
| `guardian_denial_reconsideration` | underDevelopment / off / off |  |
| `guardian_enhanced_node_repl_transcripts` | underDevelopment / off / off |  |
| `guardian_ext` | removed / off / off |  |
| `guardian_include_additional_context` | stable / on / on |  |
| `guardian_native_action_framing` | removed / off / off |  |
| `guardian_native_multi_agent_history` | underDevelopment / off / off |  |
| `guardian_nested_approval_context` | underDevelopment / off / off |  |
| `guardian_node_repl_transcript_images` | underDevelopment / off / off |  |
| `guardian_recorded_items` | underDevelopment / off / off |  |
| `guardian_reuse_parent_compaction` | stable / on / on |  |
| `guardian_root_handoff_context` | underDevelopment / off / off |  |
| `guardian_trust_orchestrator_connectors` | underDevelopment / off / off |  |
| `guardianv2` | underDevelopment / off / off |  |
| `guardianv2.thread_context` | removed / off / off |  |
| `guardianv2_decisions_comparison` | underDevelopment / off / off |  |
| `guardianv3` | underDevelopment / off / off |  |
| `guardianv3.shadow_enabled` | underDevelopment / off / off |  |
| `hide_model_catalog_in_context` | stable / on / on |  |
| `hooks` | stable / on / on |  |
| `host_skills_read` | underDevelopment / off / off |  |
| `image_detail_original` | removed / off / off |  |
| `image_generation` | stable / on / on |  |
| `image_generation_animation` | underDevelopment / off / off |  |
| `image_resize_notice` | underDevelopment / off / off |  |
| `in_app_browser` | stable / on / on |  |
| `in_app_chat` | stable / on / on |  |
| `in_app_dictation` | stable / on / on |  |
| `in_app_local_automation` | stable / on / on |  |
| `in_app_updates` | stable / on / on |  |
| `in_app_voice` | stable / on / on |  |
| `incremental_exec_tools` | underDevelopment / off / off |  |
| `incremental_tools` | stable / on / on |  |
| `incremental_tools_legacy` | stable / on / on |  |
| `incremental_tools_legacy_gcp` | stable / on / on |  |
| `instant_interrupt` | underDevelopment / on / on |  |
| `interrupt_on_cancel` | underDevelopment / off / off |  |
| `item_ids` | removed / on / on |  |
| `js_repl` | removed / off / off |  |
| `js_repl_tools_only` | removed / off / off |  |
| `local_thread_store_compression` | underDevelopment / off / off |  |
| `local_thread_store_shared_compression` | removed / off / off |  |
| `login_shell_package_path` | beta / off / off |  |
| `mcp_2026_07_28` | underDevelopment / off / off |  |
| `mcp_connection_sharing` | stable / on / on |  |
| `mcp_lazy_stdio_startup` | stable / on / on |  |
| `mcp_oauth_refresh_coordination` | stable / on / on |  |
| `mcp_refresh_reason_telemetry` | underDevelopment / off / off |  |
| `mcp_shared_repl_cwd` | stable / on / on |  |
| `mcp_tool_list_changed` | underDevelopment / off / off |  |
| `memories` | stable / on / off |  |
| `mentions_v2` | stable / on / on |  |
| `model_catalog_in_context` | stable / on / on |  |
| `model_catalog_lookup` | stable / on / on |  |
| `multi_agent` | deprecated / on / on |  |
| `multi_agent_mode` | removed / off / off |  |
| `multi_agent_v2` | stable / off / off |  |
| `multi_agent_v2_dynamic_tools` | underDevelopment / off / off |  |
| `multi_env_copy_file` | underDevelopment / off / off |  |
| `multi_environment_mcp` | underDevelopment / off / off |  |
| `network_proxy` | beta / off / off |  |
| `non_prefixed_mcp_tool_names` | underDevelopment / off / off |  |
| `nonfatal_clock_read_errors` | underDevelopment / off / off |  |
| `omit_app_server_notification_media` | underDevelopment / off / off |  |
| `omit_skill_descriptions` | stable / on / on |  |
| `omit_tool_namespace_descriptions` | underDevelopment / off / off |  |
| `output_token_replay` | underDevelopment / off / off |  |
| `pathless_host_skills` | underDevelopment / off / off |  |
| `per_environment_context` | underDevelopment / off / off |  |
| `personality` | removed / off / off |  |
| `pets` | stable / on / on |  |
| `pets_creation` | stable / on / on |  |
| `plugin_discovery_prefetch` | removed / off / off |  |
| `plugin_hooks` | removed / off / off |  |
| `plugin_sharing` | stable / on / on |  |
| `plugins` | stable / on / on |  |
| `powershell_shell_version` | underDevelopment / off / off |  |
| `prediction_preserve_parent_tools` | stable / on / on |  |
| `prefer_mxc` | underDevelopment / off / off |  |
| `prefer_search_mcp` | underDevelopment / off / off |  |
| `prevent_idle_sleep` | beta / on / off |  |
| `psp` | underDevelopment / off / off |  |
| `realtime_conversation` | removed / on / on |  |
| `realtime_frames_local` | underDevelopment / off / off |  |
| `reasoning_effort_override` | stable / on / on |  |
| `recommended_plugins` | stable / off / off |  |
| `remote_compaction_v2` | removed / off / off |  |
| `remote_control` | removed / off / off |  |
| `remote_models` | removed / off / off |  |
| `remote_plugin` | stable / on / on |  |
| `request_permissions_tool` | underDevelopment / off / off |  |
| `request_rule` | removed / off / off |  |
| `resize_all_images` | removed / on / on |  |
| `respect_system_proxy` | beta / off / off |  |
| `responses_websockets` | removed / off / off |  |
| `responses_websockets_v2` | removed / off / off |  |
| `restored_history_prewarm` | underDevelopment / off / off |  |
| `retain_client_developer_messages` | underDevelopment / off / off |  |
| `retain_client_tool_outputs` | stable / on / on |  |
| `reuse_executor_config_for_mcp` | underDevelopment / off / off |  |
| `rollout_budget` | underDevelopment / off / off |  |
| `runtime_agent_instances` | underDevelopment / off / off |  |
| `runtime_metrics` | underDevelopment / off / off |  |
| `safe_image_decoder` | underDevelopment / off / off |  |
| `search_tool` | removed / off / off |  |
| `secret_auth_storage` | stable / off / off |  |
| `send_async_message` | removed / off / off |  |
| `send_message_to_user_async` | underDevelopment / off / off |  |
| `shell_snapshot` | stable / on / on |  |
| `shell_snapshot_v2` | underDevelopment / off / off |  |
| `shell_tool` | stable / on / on |  |
| `shell_zsh_fork` | removed / off / off |  |
| `simplified_selection_hints` | underDevelopment / off / off |  |
| `skill_catalog_deltas` | underDevelopment / off / off |  |
| `skill_env_var_dependency_prompt` | removed / off / off |  |
| `skill_mcp_dependency_install` | stable / on / on |  |
| `skill_search` | removed / off / off |  |
| `skip_host_skill_discovery` | underDevelopment / off / off |  |
| `sleep_tool` | stable / on / on |  |
| `sqlite` | removed / on / on |  |
| `stable_environment_tools` | removed / off / off |  |
| `standalone_web_search` | underDevelopment / off / off |  |
| `statsig_gates` | underDevelopment / off / off |  |
| `steer` | removed / on / on |  |
| `step_model_switching` | underDevelopment / off / off |  |
| `subagent_default_context_limits` | underDevelopment / off / off |  |
| `subagent_thread_environments` | underDevelopment / off / off |  |
| `suppress_model_change_announcements` | stable / off / off |  |
| `system_proxy_fallback` | stable / on / on |  |
| `terminal_resize_reflow` | removed / on / on |  |
| `terminal_visualization_instructions` | underDevelopment / off / off |  |
| `token_budget` | underDevelopment / off / off |  |
| `tool_call_mcp_elicitation` | stable / on / on |  |
| `tool_search` | removed / off / off |  |
| `tool_search_always_defer_mcp_tools` | removed / on / on |  |
| `tool_suggest` | stable / on / on |  |
| `transcript_v2` | removed / off / off |  |
| `tui_app_server` | removed / on / on |  |
| `tui_dots` | underDevelopment / off / off |  |
| `tui_extensions_statusline` | stable / on / on |  |
| `tui_multi_backend` | stable / on / on | beta / off / off |
| `tui_workspace` | stable / on / on |  |
| `ultrafast_mode` | stable / on / on |  |
| `unavailable_dummy_tools` | removed / off / off |  |
| `unbounded_connection_retries` | stable / on / on |  |
| `undo` | removed / off / off |  |
| `unified_exec` | stable / on / on |  |
| `unified_exec_tty` | stable / on / on |  |
| `unified_exec_zsh_fork` | removed / off / off |  |
| `unified_image_budget` | stable / on / on |  |
| `untrusted_as_tool_output` | stable / on / on |  |
| `use_agent_identity` | underDevelopment / off / off |  |
| `use_legacy_landlock` | deprecated / off / off |  |
| `use_linux_sandbox_bwrap` | removed / off / off |  |
| `use_xaa` | underDevelopment / off / off |  |
| `utc_environment_date` | underDevelopment / off / off |  |
| `view_image` | stable / on / on |  |
| `wake_on_agent_messages` | underDevelopment / off / off |  |
| `web_search_cached` | deprecated / off / off |  |
| `web_search_indexed_default` | stable / off / off |  |
| `web_search_request` | deprecated / off / off |  |
| `windows_sandbox_service` | underDevelopment / off / off |  |
| `workspace_dependencies` | stable / on / on |  |
| `workspace_owner_usage_nudge` | removed / off / off |  |
| `worktrees` | removed / on / on |  |
| `write_stdin_approval` | stable / on / on |  |

## Separate hosted session

The existing hosted session still advertises 66 skills including the original 34 Claude-Mem entries. This catalog is independent of fresh local discovery. Its snapshot predates the selector change. It includes platform connectors, aliases and roles absent from local user configuration. Do not add these counts to the local totals. Personal Engineering was readable on disk and discoverable in both local clients, but absent from this session’s advertised skill list. GitNexus and Chrome DevTools appear on this surface only. No local reinstallation was inferred.

### Skills

`app-6a438975e2488191923ab04c4fea893d:recall-topic`, `app-6a438975e2488191923ab04c4fea893d:recent-memories`, `app-6a438975e2488191923ab04c4fea893d:remember-this`, `app-6a438975e2488191923ab04c4fea893d:vault-reference`, `claude-mem:2026`, `claude-mem:agent-cost-report`, `claude-mem:babysit`, `claude-mem:backup-setup`, `claude-mem:build`

`claude-mem:build-and-release`, `claude-mem:ccs-align`, `claude-mem:childhood`, `claude-mem:cloud-sync`, `claude-mem:codex-setup`, `claude-mem:design-is`, `claude-mem:do`, `claude-mem:gbrain`, `claude-mem:handoff`

`claude-mem:how-it-works`, `claude-mem:knowledge-agent`, `claude-mem:learn-codebase`, `claude-mem:make-plan`, `claude-mem:mem-search`, `claude-mem:mode-creator`, `claude-mem:oh-my-issues`, `claude-mem:owner-goals`, `claude-mem:pathfinder`

`claude-mem:release`, `claude-mem:request-progress`, `claude-mem:screenpipe`, `claude-mem:set-mode`, `claude-mem:smart-explore`, `claude-mem:standup`, `claude-mem:timeline-report`, `claude-mem:version-bump`, `claude-mem:weekly-digests`

`claude-mem:what-the`, `claude-mem:wowerpoint`, `cloud-environment:cloud-desktop`, `cloud-environment:cloud-environment-runtime`, `documents:documents`, `google-drive:google-docs`, `google-drive:google-drive`, `google-drive:google-drive-comments`, `google-drive:google-sheets`

`google-drive:google-slides`, `imagegen`, `openai-docs`, `pages:maintain-space`, `pages:manage-schedules`, `pages:page-comments`, `pages:write-page`, `pdf:pdf`, `plugin-management:plugin-management`

`presentations:Presentations`, `sites:sites`, `sites:sites-remix`, `skill-creator`, `skill-installer`, `spreadsheets:Spreadsheets`, `spreadsheets:excel-live-control`, `template-creator:template-creator`, `video-tool:video-understanding`

`visualize:visualize`, `work-pets:pets`, `work-pets:update-pet`

### Advertised agent types

`a11y-architect`, `architect`, `build-error-resolver`, `chief-of-staff`, `code-architect`, `code-explorer`, `code-reviewer`, `code-simplifier`, `comment-analyzer`

`conversation-analyzer`, `cpp-build-resolver`, `cpp-reviewer`, `csharp-reviewer`, `dart-build-resolver`, `database-reviewer`, `default`, `django-build-resolver`, `django-reviewer`

`docs-lookup`, `e2e-runner`, `explorer`, `fastapi-reviewer`, `flutter-reviewer`, `fsharp-reviewer`, `gan-evaluator`, `gan-generator`, `gan-planner`

`go-build-resolver`, `go-reviewer`, `harmonyos-app-resolver`, `harness-optimizer`, `healthcare-reviewer`, `homelab-architect`, `java-build-resolver`, `java-reviewer`, `kotlin-build-resolver`

`kotlin-reviewer`, `loop-operator`, `mle-reviewer`, `network-architect`, `network-config-reviewer`, `network-troubleshooter`, `opensource-forker`, `opensource-packager`, `opensource-sanitizer`

`performance-optimizer`, `planner`, `pr-test-analyzer`, `python-reviewer`, `pytorch-build-resolver`, `refactor-cleaner`, `rust-build-resolver`, `rust-reviewer`, `security-reviewer`

`seo-specialist`, `silent-failure-hunter`, `swift-build-resolver`, `swift-reviewer`, `tdd-guide`, `type-design-analyzer`, `typescript-reviewer`, `worker`

### Direct tools

`functions.exec`, `functions.wait`, `functions.list_agent_models`, `functions.request_user_input_async`, `functions.send_message_to_user_async`, `clock.sleep`, `mcp__cua_repl.js`, `mcp__cua_repl.js_reset`, `collaboration.send_message`

`collaboration.followup_task`, `collaboration.interrupt_agent`, `collaboration.list_agents`, `collaboration.spawn_agent`, `collaboration.wait_agent`

### Tool directory · chrome_devtools

`mcp__chrome_devtools__click`, `mcp__chrome_devtools__close_page`, `mcp__chrome_devtools__drag`, `mcp__chrome_devtools__emulate`, `mcp__chrome_devtools__evaluate_script`, `mcp__chrome_devtools__fill`, `mcp__chrome_devtools__fill_form`, `mcp__chrome_devtools__get_console_message`, `mcp__chrome_devtools__get_network_request`

`mcp__chrome_devtools__handle_dialog`, `mcp__chrome_devtools__hover`, `mcp__chrome_devtools__lighthouse_audit`, `mcp__chrome_devtools__list_console_messages`, `mcp__chrome_devtools__list_network_requests`, `mcp__chrome_devtools__list_pages`, `mcp__chrome_devtools__navigate_page`, `mcp__chrome_devtools__new_page`, `mcp__chrome_devtools__performance_analyze_insight`

`mcp__chrome_devtools__performance_start_trace`, `mcp__chrome_devtools__performance_stop_trace`, `mcp__chrome_devtools__press_key`, `mcp__chrome_devtools__resize_page`, `mcp__chrome_devtools__select_page`, `mcp__chrome_devtools__take_heapsnapshot`, `mcp__chrome_devtools__take_screenshot`, `mcp__chrome_devtools__take_snapshot`, `mcp__chrome_devtools__type_text`

`mcp__chrome_devtools__upload_file`, `mcp__chrome_devtools__wait_for`

### Tool directory · codex_apps

`mcp__codex_apps__automations_peek`, `mcp__codex_apps__automations_update`, `mcp__codex_apps__chatgpt_space_attach_automation_to_page`, `mcp__codex_apps__chatgpt_space_create_page`, `mcp__codex_apps__chatgpt_space_create_page_visualization`, `mcp__codex_apps__chatgpt_space_create_presentation`, `mcp__codex_apps__chatgpt_space_create_space`, `mcp__codex_apps__chatgpt_space_create_template`, `mcp__codex_apps__chatgpt_space_duplicate_page`

`mcp__codex_apps__chatgpt_space_edit_page`, `mcp__codex_apps__chatgpt_space_edit_page_metadata`, `mcp__codex_apps__chatgpt_space_execute_artifact_code`, `mcp__codex_apps__chatgpt_space_find_pages`, `mcp__codex_apps__chatgpt_space_get_artifact_execution_status`, `mcp__codex_apps__chatgpt_space_get_page_sharing`, `mcp__codex_apps__chatgpt_space_get_presentation_import_status`, `mcp__codex_apps__chatgpt_space_get_sharing_availability`, `mcp__codex_apps__chatgpt_space_get_space`

`mcp__codex_apps__chatgpt_space_get_space_sharing`, `mcp__codex_apps__chatgpt_space_inspect_artifact`, `mcp__codex_apps__chatgpt_space_inspect_page_reference`, `mcp__codex_apps__chatgpt_space_list_page_automations`, `mcp__codex_apps__chatgpt_space_list_page_comments`, `mcp__codex_apps__chatgpt_space_list_pages`, `mcp__codex_apps__chatgpt_space_list_spaces`, `mcp__codex_apps__chatgpt_space_manage_page_comment`, `mcp__codex_apps__chatgpt_space_move_page`

`mcp__codex_apps__chatgpt_space_patch_page`, `mcp__codex_apps__chatgpt_space_progress_update`, `mcp__codex_apps__chatgpt_space_read_page`, `mcp__codex_apps__chatgpt_space_read_page_changes`, `mcp__codex_apps__chatgpt_space_read_page_reference`, `mcp__codex_apps__chatgpt_space_read_page_transcript`, `mcp__codex_apps__chatgpt_space_reply_page_comment`, `mcp__codex_apps__chatgpt_space_search_page_file_references`, `mcp__codex_apps__chatgpt_space_search_sharing_recipients`

`mcp__codex_apps__chatgpt_space_search_templates`, `mcp__codex_apps__chatgpt_space_submit_presentation_import`, `mcp__codex_apps__chatgpt_space_trash_page`, `mcp__codex_apps__chatgpt_space_trash_space`, `mcp__codex_apps__chatgpt_space_update_page_sharing`, `mcp__codex_apps__chatgpt_space_update_space_sharing`, `mcp__codex_apps__chatgpt_space_upload_artifact_images`, `mcp__codex_apps__chatgpt_space_use_native_template`, `mcp__codex_apps__chatgpt_space_write_page_reference`

`mcp__codex_apps__codex_document_control_execute_document_command`, `mcp__codex_apps__codex_document_control_get_document_tool_schemas`, `mcp__codex_apps__codex_document_control_list_document_sessions`, `mcp__codex_apps__context7_query_docs`, `mcp__codex_apps__context7_resolve_library_id`, `mcp__codex_apps__engram_append_messages`, `mcp__codex_apps__engram_create_conversation`, `mcp__codex_apps__engram_delete_conversation`, `mcp__codex_apps__engram_get_conversation`

`mcp__codex_apps__engram_list_conversations`, `mcp__codex_apps__engram_memory_status`, `mcp__codex_apps__engram_search`, `mcp__codex_apps__engram_whoami`, `mcp__codex_apps__github_add_comment_to_issue`, `mcp__codex_apps__github_add_issue_assignees`, `mcp__codex_apps__github_add_issue_labels`, `mcp__codex_apps__github_add_reaction_to_issue_comment`, `mcp__codex_apps__github_add_reaction_to_pr`

`mcp__codex_apps__github_add_reaction_to_pr_review_comment`, `mcp__codex_apps__github_add_review_to_pr`, `mcp__codex_apps__github_compare_commits`, `mcp__codex_apps__github_convert_pull_request_to_draft`, `mcp__codex_apps__github_create_blob`, `mcp__codex_apps__github_create_branch`, `mcp__codex_apps__github_create_commit`, `mcp__codex_apps__github_create_file`, `mcp__codex_apps__github_create_issue`

`mcp__codex_apps__github_create_pull_request`, `mcp__codex_apps__github_create_tree`, `mcp__codex_apps__github_delete_file`, `mcp__codex_apps__github_dismiss_pull_request_review`, `mcp__codex_apps__github_download_user_content`, `mcp__codex_apps__github_download_workflow_artifact`, `mcp__codex_apps__github_enable_auto_merge`, `mcp__codex_apps__github_fetch`, `mcp__codex_apps__github_fetch_blob`

`mcp__codex_apps__github_fetch_commit`, `mcp__codex_apps__github_fetch_commit_workflow_runs`, `mcp__codex_apps__github_fetch_file`, `mcp__codex_apps__github_fetch_issue`, `mcp__codex_apps__github_fetch_issue_comments`, `mcp__codex_apps__github_fetch_pr`, `mcp__codex_apps__github_fetch_pr_comments`, `mcp__codex_apps__github_fetch_pr_file_patch`, `mcp__codex_apps__github_fetch_pr_patch`

`mcp__codex_apps__github_fetch_workflow_job_logs`, `mcp__codex_apps__github_fetch_workflow_job_steps`, `mcp__codex_apps__github_fetch_workflow_run_artifacts`, `mcp__codex_apps__github_fetch_workflow_run_jobs`, `mcp__codex_apps__github_get_commit_combined_status`, `mcp__codex_apps__github_get_issue_comment_reactions`, `mcp__codex_apps__github_get_pr_diff`, `mcp__codex_apps__github_get_pr_info`, `mcp__codex_apps__github_get_pr_reactions`

`mcp__codex_apps__github_get_pr_review_comment_reactions`, `mcp__codex_apps__github_get_profile`, `mcp__codex_apps__github_get_repo`, `mcp__codex_apps__github_get_repo_collaborator_permission`, `mcp__codex_apps__github_get_user_login`, `mcp__codex_apps__github_get_users_recent_prs_in_repo`, `mcp__codex_apps__github_label_pr`, `mcp__codex_apps__github_list_installations`, `mcp__codex_apps__github_list_installed_accounts`

`mcp__codex_apps__github_list_pr_changed_filenames`, `mcp__codex_apps__github_list_pull_request_review_threads`, `mcp__codex_apps__github_list_pull_request_reviews`, `mcp__codex_apps__github_list_recent_issues`, `mcp__codex_apps__github_list_repositories`, `mcp__codex_apps__github_list_repositories_by_affiliation`, `mcp__codex_apps__github_list_repositories_by_installation`, `mcp__codex_apps__github_list_user_org_memberships`, `mcp__codex_apps__github_list_user_orgs`

`mcp__codex_apps__github_lock_issue_conversation`, `mcp__codex_apps__github_mark_pull_request_ready_for_review`, `mcp__codex_apps__github_merge_pull_request`, `mcp__codex_apps__github_remove_issue_assignees`, `mcp__codex_apps__github_remove_issue_label`, `mcp__codex_apps__github_remove_pull_request_reviewers`, `mcp__codex_apps__github_remove_reaction_from_issue_comment`, `mcp__codex_apps__github_remove_reaction_from_pr`, `mcp__codex_apps__github_remove_reaction_from_pr_review_comment`

`mcp__codex_apps__github_reply_to_review_comment`, `mcp__codex_apps__github_request_pull_request_reviewers`, `mcp__codex_apps__github_rerun_failed_workflow_run_jobs`, `mcp__codex_apps__github_rerun_workflow_job`, `mcp__codex_apps__github_resolve_review_thread`, `mcp__codex_apps__github_search`, `mcp__codex_apps__github_search_branches`, `mcp__codex_apps__github_search_commits`, `mcp__codex_apps__github_search_installed_repositories_streaming`

`mcp__codex_apps__github_search_installed_repositories_v2`, `mcp__codex_apps__github_search_issues`, `mcp__codex_apps__github_search_prs`, `mcp__codex_apps__github_search_repositories`, `mcp__codex_apps__github_unlock_issue_conversation`, `mcp__codex_apps__github_unresolve_review_thread`, `mcp__codex_apps__github_update_file`, `mcp__codex_apps__github_update_issue`, `mcp__codex_apps__github_update_issue_comment`

`mcp__codex_apps__github_update_pull_request`, `mcp__codex_apps__github_update_ref`, `mcp__codex_apps__github_update_review_comment`, `mcp__codex_apps__google_drive_batch_update_document`, `mcp__codex_apps__google_drive_batch_update_presentation`, `mcp__codex_apps__google_drive_batch_update_spreadsheet`, `mcp__codex_apps__google_drive_bulk_update_file_comments`, `mcp__codex_apps__google_drive_copy_file`, `mcp__codex_apps__google_drive_copy_sheet_to_spreadsheet`

`mcp__codex_apps__google_drive_create_file`, `mcp__codex_apps__google_drive_create_folder`, `mcp__codex_apps__google_drive_create_presentation_from_template`, `mcp__codex_apps__google_drive_delete_file`, `mcp__codex_apps__google_drive_duplicate_sheet_in_new_spreadsheet`, `mcp__codex_apps__google_drive_export_file`, `mcp__codex_apps__google_drive_fetch`, `mcp__codex_apps__google_drive_fetch_file_revision`, `mcp__codex_apps__google_drive_find_document_text_range`

`mcp__codex_apps__google_drive_get_document`, `mcp__codex_apps__google_drive_get_document_comments`, `mcp__codex_apps__google_drive_get_document_paragraph_range`, `mcp__codex_apps__google_drive_get_document_tables`, `mcp__codex_apps__google_drive_get_document_text`, `mcp__codex_apps__google_drive_get_file_comments`, `mcp__codex_apps__google_drive_get_file_metadata`, `mcp__codex_apps__google_drive_get_presentation`, `mcp__codex_apps__google_drive_get_presentation_comments`

`mcp__codex_apps__google_drive_get_presentation_outline`, `mcp__codex_apps__google_drive_get_presentation_tables`, `mcp__codex_apps__google_drive_get_presentation_text`, `mcp__codex_apps__google_drive_get_profile`, `mcp__codex_apps__google_drive_get_slide`, `mcp__codex_apps__google_drive_get_slide_thumbnail`, `mcp__codex_apps__google_drive_get_spreadsheet_cells`, `mcp__codex_apps__google_drive_get_spreadsheet_comments`, `mcp__codex_apps__google_drive_get_spreadsheet_metadata`

`mcp__codex_apps__google_drive_get_spreadsheet_range`, `mcp__codex_apps__google_drive_import_document`, `mcp__codex_apps__google_drive_import_presentation`, `mcp__codex_apps__google_drive_import_spreadsheet`, `mcp__codex_apps__google_drive_list_drives`, `mcp__codex_apps__google_drive_list_file_revisions`, `mcp__codex_apps__google_drive_list_folder`, `mcp__codex_apps__google_drive_list_folder_page`, `mcp__codex_apps__google_drive_recent_documents`

`mcp__codex_apps__google_drive_remove_public_link_access`, `mcp__codex_apps__google_drive_search`, `mcp__codex_apps__google_drive_search_spreadsheet_rows`, `mcp__codex_apps__google_drive_share_file`, `mcp__codex_apps__google_drive_trash_file`, `mcp__codex_apps__google_drive_update_file`, `mcp__codex_apps__google_drive_upload_file`, `mcp__codex_apps__hotline_get_local_hotline`, `mcp__codex_apps__linkedin_linkedin_search_people`

`mcp__codex_apps__pets_adopt`, `mcp__codex_apps__pets_create_pet`, `mcp__codex_apps__pets_delete_pet`, `mcp__codex_apps__pets_get_pet_download_link`, `mcp__codex_apps__pets_list_pets`, `mcp__codex_apps__pets_prepare_pet_upload`, `mcp__codex_apps__pets_select_pet`, `mcp__codex_apps__pets_share_pet`, `mcp__codex_apps__pets_unshare_pet`

`mcp__codex_apps__pets_update_pet`, `mcp__codex_apps__pets_validate_pet_spritesheet`, `mcp__codex_apps__plugin_management_get_app_permissions`, `mcp__codex_apps__plugin_management_get_plugin_dependencies`, `mcp__codex_apps__plugin_management_search_plugins`, `mcp__codex_apps__plugin_management_suggest_plugins`, `mcp__codex_apps__plugin_management_uninstall_app`, `mcp__codex_apps__plugin_management_update_app_permissions`, `mcp__codex_apps__safety_settings_get_family_info`

`mcp__codex_apps__safety_settings_get_parental_controls`, `mcp__codex_apps__safety_settings_get_trusted_contact`, `mcp__codex_apps__safety_settings_prepare_parental_control_update`, `mcp__codex_apps__safety_settings_update_parental_control`, `mcp__codex_apps__sites_add_custom_domain`, `mcp__codex_apps__sites_change_site_slug`, `mcp__codex_apps__sites_create_schedule`, `mcp__codex_apps__sites_create_site`, `mcp__codex_apps__sites_create_source_repository_write_credential`

`mcp__codex_apps__sites_deploy_private_site_version`, `mcp__codex_apps__sites_deploy_site_version`, `mcp__codex_apps__sites_generate_siwc_bypass_token`, `mcp__codex_apps__sites_get_capabilities`, `mcp__codex_apps__sites_get_deployment_status`, `mcp__codex_apps__sites_get_environment_variables`, `mcp__codex_apps__sites_get_site`, `mcp__codex_apps__sites_get_site_version`, `mcp__codex_apps__sites_get_site_worker_logs`

`mcp__codex_apps__sites_list_custom_domains`, `mcp__codex_apps__sites_list_site_versions`, `mcp__codex_apps__sites_list_sites`, `mcp__codex_apps__sites_read_database_overview`, `mcp__codex_apps__sites_read_database_table_rows`, `mcp__codex_apps__sites_refresh_custom_domain_status`, `mcp__codex_apps__sites_remix_site`, `mcp__codex_apps__sites_remove_custom_domain`, `mcp__codex_apps__sites_save_site_version`

`mcp__codex_apps__sites_save_version_and_deploy_private`, `mcp__codex_apps__sites_update_environment_variables`, `mcp__codex_apps__sites_update_site_access`, `mcp__codex_apps__sites_update_site_metadata`, `mcp__codex_apps__video_understanding_get_metadata`, `mcp__codex_apps__video_understanding_video_tool_info`, `mcp__codex_apps__video_understanding_video_tool_mock_media`, `mcp__codex_apps__video_understanding_video_view`

### Tool directory · codex_tui

`mcp__codex_tui__create_thread`, `mcp__codex_tui__create_worktree`, `mcp__codex_tui__fork_thread`, `mcp__codex_tui__get_worktree_creation_status`, `mcp__codex_tui__list_archived_threads`, `mcp__codex_tui__list_threads`, `mcp__codex_tui__list_worktrees`, `mcp__codex_tui__open_in_codex`, `mcp__codex_tui__read_thread`

`mcp__codex_tui__send_message_to_thread`, `mcp__codex_tui__set_thread_archived`, `mcp__codex_tui__set_thread_title`, `mcp__codex_tui__wait_threads`

### Tool directory · context7

`mcp__context7__query_docs`, `mcp__context7__resolve_library_id`

### Tool directory · gitnexus

`mcp__gitnexus__api_impact`, `mcp__gitnexus__check`, `mcp__gitnexus__context`, `mcp__gitnexus__cypher`, `mcp__gitnexus__detect_changes`, `mcp__gitnexus__explain`, `mcp__gitnexus__group_list`, `mcp__gitnexus__group_sync`, `mcp__gitnexus__impact`

`mcp__gitnexus__list_repos`, `mcp__gitnexus__pdg_query`, `mcp__gitnexus__query`, `mcp__gitnexus__rename`, `mcp__gitnexus__route_map`, `mcp__gitnexus__shape_check`, `mcp__gitnexus__tool_map`, `mcp__gitnexus__trace`

### Tool directory · mcp_search

`mcp__mcp_search__build_corpus`, `mcp__mcp_search__dumb_search`, `mcp__mcp_search__get_observations`, `mcp__mcp_search__get_review_stack`, `mcp__mcp_search__get_tool_uses`, `mcp__mcp_search__get_transcript_segment`, `mcp__mcp_search__import_review_cards`, `mcp__mcp_search__important_workflow`, `mcp__mcp_search__list_corpora`

`mcp__mcp_search__prime_corpus`, `mcp__mcp_search__query_corpus`, `mcp__mcp_search__rebuild_corpus`, `mcp__mcp_search__reprime_corpus`, `mcp__mcp_search__save_memory`, `mcp__mcp_search__search`, `mcp__mcp_search__session_start_context`, `mcp__mcp_search__smart_outline`, `mcp__mcp_search__smart_search`

`mcp__mcp_search__smart_unfold`, `mcp__mcp_search__timeline`, `mcp__mcp_search__work_state_read`, `mcp__mcp_search__work_state_write`

### Tool directory · native

`apply_patch`, `clock__curr_time`, `exec_command`, `goals__create_goal`, `goals__get_goal`, `goals__update_goal`, `image_gen__imagegen`, `list_available_plugins_to_install`, `list_mcp_resource_templates`

`list_mcp_resources`, `message_user__request_user_input`, `read_mcp_resource`, `request_plugin_install`, `view_image`, `web__run`, `write_stdin`

### Tool directory · node_repl

`mcp__node_repl__js`, `mcp__node_repl__js_add_node_module_dir`, `mcp__node_repl__js_reset`
