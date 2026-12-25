# Which configuration was actually exercised?

The tracked [runtime proposal](../config/runtime.toml) at the frozen base
still selects gpt-6.2-sol at ultra effort, with Standard obtained by
omitting the service tier. The [application procedure](../config/README.md)
is separate from plugin maintenance. A repository file cannot establish
the configuration observed by a running thread.

On 25 December 2026 a fresh CLI 0.180.0 app server reported gpt-6.3-astra,
low effort, fast tier and 256,000 configured tokens. The response to
`config/read` with layers located those four choices in persisted user
configuration across all three inspected directories, with no named profile.
Snapshots on 16 December at 18:50 and 22:58 UTC and on 17 December at
07:23 matched the tracked model and effort with no tier override.
An earlier 16 December snapshot at 18:17 contained Astra, ultra and fast.
The observed user file modification time was 24 December at 15:43 UTC.
The inspected configuration file had since changed. There is no evidence
identifying the writer, a deliberate user action or a platform migration.

A continuing application thread used Astra at ultra effort. A native child
used Sol at ultra effort. Their service tier was not established from those
records. The earlier writing and horizon tests copied the effective CLI
settings. The new isolated writers, nonauthor reviewers and integration
coordinators all requested the same fresh CLI settings above. The trials
used no model substitution, model escalation or global configuration edit.
Service allocation and cache behavior are not inferred from requested tier.

The pilot's six author thread records confirmed Astra and low effort,
including both repairs. Each CLI launched with explicit values from the
same fresh configuration. Ephemeral reviewer and writing sessions have
launch settings and usage receipts. They do not expose independent
server-side routing receipts. The application and native child were
outside the matched generation arms. No historical setting was restored.
