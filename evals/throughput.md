# How much work can Codex deliver in parallel?

Test two task owners under one coordinator with a separate verifier. Start with
[three independent CLI changes](parallel-pilot.md) and stop at reviewed,
verified pull requests. The [pstack comparison](pstack-comparison.md) explains
which mechanisms transfer. This is a research proposal. No pilot, automatic
integration or change to the working Harness is included.

A useful unit is one independently valuable change with an observed result
and the required acceptance. Count it once across retries, splits and merges.
For Stack, report readiness separately from the later count accepted on the
target branch. Full also needs readback from that branch and any required
post-integration checks. Both can finish before a deployed consumer works.
Track that outcome separately when it belongs to the original request.

## Where work waited

The private retrospective identified a serial build as the largest measured
constraint on source delivery in the selected series. Concurrent workflows
queued behind the same resource. Superseded revisions and main verification
occupied that resource too. Much of the overall delivery window had no selected
workflow running. Environmental prerequisites and recovery still constrained
the actual rollout. The evidence cannot rank every contributor to user delay,
attribute idle time to an agent, or establish independent review latency.
Private timing, source and incident records stay with the retrospective.

Before adding workers, compare the critical path and the service capacity
of each shared gate. For example, suppose two independent synthetic tasks
each need ten minutes of authoring, twenty on a single build runner and
five with one reviewer after CI. With immediate handoffs, one-at-a-time
delivery takes 70 minutes. Two authors finish at minute 10. Builds run at
10–30 and 30–50, reviews at 30–35 and 50–55. The second queue costs 20
minutes and the batch saves 15. A third writer cannot shorten either build.
Run all mandatory checks. Test cheaper feedback on a narrow change locally
and measure redundant runs before proposing a change to protected CI.

## What was observed on 25 December 2026

The accepted base was `df5bd8ff3313d2a114d77af8531cb2a53c92d25c`.
These observations apply to the clients tested. Recheck capacity and
permissions on the actual pilot host.

| Surface | Evidence and remaining limit |
| --- | --- |
| [Native subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | This session offered four concurrent slots including the coordinator. Three child assignments ran concurrently. Reserve one for nonauthor verification. If the limit falls, reduce writers first. Child capacity in a different client remains unmeasured. |
| [Git worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees) | Three separate research branches could coexist at the same base. Worktrees share Git refs and object storage. Give each task a unique branch, output tree, temporary home and fixture. Allocate a single driver per shared service or isolate ports and data. A worktree alone cannot isolate credentials, machine load or CI. |
| Parallel CLI sessions | Two local CLI 0.180.0 sessions overlapped using separate test state. Nine process invocations across eight synthetic cases included a resume. Their approximate combined occupancy was 115.35 process seconds over 65.36 elapsed seconds, about 88% of two process slots. The test ceiling was two processes and 120 seconds per invocation. Neither a maximum nor sustained throughput follows. |
| Goals and interruptions | Goal support appeared in the CLI feature list. A read of the current thread returned no Goal. In a separate synthetic test, a real process was terminated after a receipt appeared. Explicitly resuming the same thread observed one effect. Unattended continuation after host loss, token exhaustion or compaction remains unqualified. No persistent Goal was created or changed. |
| External events | A live GitHub checks watch followed pending validation to completion. The native session can also wait for agent activity. A live watcher does not establish a durable wake after shutdown. After a deadline, inspect the latest attempt, head and pending effect before acting. |
| [App server](https://learn.chatgpt.com/docs/app-server) | Local initialization, configuration, skill discovery and rate limits responded over stdio. The existing daemon answered read-only status and Goal requests over its local WebSocket. A raw line protocol on that endpoint had timed out. Thread orchestration, admission under load and restart recovery were outside the probe. |
| [SDK](https://learn.chatgpt.com/docs/codex-sdk) | The Node package did not resolve in the inspected environment. No SDK execution was demonstrated. Existing clients cover the initial test. An embedded client would add maintenance and would still need proof of work isolation and stop behavior. |
| [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments) and [remote connections](https://learn.chatgpt.com/docs/remote-connections) | CLI help exposed an execution option for cloud work. Local daemon remote control was disabled. No authorized remote destination was qualified for source access, environment parity, limits or recovery. No upload or provisioning. Count only local capacity for the proposed test. |

For the CLI estimate, use creation time of each freshly opened event log
just before process launch, plus its monotonic duration. Merge overlapping
intervals to measure elapsed occupancy. Count both parts of the interrupted
case and leave its missing token total unknown. Startup and model waits are
included. This measure says little about CPU load or developer productivity.

The [source defaults](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/core/src/config/mod.rs#L292-L302)
give depth one and a V2 wait range of 10 seconds to one hour, default 30
seconds. That is a bound on a wait call. The [effective child count](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/core/src/config/mod.rs#L1943-L1956)
subtracts the root from four by default in V2/V3. The older path defaults
to six. Local configuration supplied no explicit depth or concurrency, and
the local feature listing differed from the hosted session. A source
default cannot settle another client's available capacity.
[Goal continuation](https://github.com/openai/codex/blob/cc8ab2ea5654c15673ca3095fee461c88429a0c3/codex-rs/ext/goal/src/runtime.rs#L443-L510)
depends on a live thread, active objective, no deferral and admission.

The test CLI reported a configured context of 256,000 tokens. The account
reported usage for a rolling or resetting quota window. Neither figure yields
a guaranteed job lifetime, remaining token count or simultaneous project
capacity. Before a batch check the actual window, competing work, required
review availability, resident memory and free disk. Reserve capacity for
verification, cleanup and recovery. Stop admitting work if that reserve is
at risk. Keep account and device measurements private.

## Decision boundary for each mode

**Autopilot Stack.** The coordinator confirms the grant, dependency graph,
shared resources and acceptance test. One writer owns each task through
repairs. A fresh verifier gets the brief, exact revision and environment,
exercises the user path, and returns the failing observation to the writer
if needed. The coordinator checks actual CI, current base, scope of review
and combined compatibility. Use the same base for independent branches.
Only stack a genuine dependency on another branch. If it changes, recheck
affected consumers and obtain required exact-revision review. Freeze the
verified heads at handoff. No merge or automatic merge setting.

**Full Autopilot.** This would require an explicit bounded set of tasks,
target and integration authority. Only the coordinator could integrate.
Before each landing reread the grant, any stop, base and head, protections,
mandatory approvals and checks. Reconcile concurrent base movement and
requalify affected evidence before proceeding. After landing verify the
actual target commit, contents, main checks and required consumer outcome.
An enqueued merge is pending. On a failure stop dependent landings, inspect
the destination and follow only authorized recovery. A rollback, deployment
or change of access needs its own authority. This mode remains unqualified.

**Recovery test.** Keep the accepted objective, task owner, revision,
last verified effect, operation identifier, current gate and next authorized
action in existing task state. Stop writers on pause. Interrupt a disposable
operation after publication but before acknowledgement, then reconnect
from a clean context. Confirm the former writer has stopped, reconcile
the target once, and exercise both an active and a revoked grant. Require
one effect, no action after revocation and no replacement racing the first
writer. Treat an uncertain external result as pending. Separately test a
real wait across a head change and reject stale green evidence. Qualify
autonomous Goal continuation only in a separately authorized test.

## What would justify a change

Start with the existing roles, project checks and native sessions. Keep
the model assigned to each role identical across comparison arms. Record
ready-to-start queue time, actual work, blocked time and unknown intervals
per executor. For reviews use request-to-first-substantive-response and
re-request-to-next-response, preserving overlaps with CI. Separate repair
effort after rejection from scope additions. Count integration conflicts,
time to resolve them and verification invalidated by base changes. Include
the combined-tree rehearsal in both arms. Never infer reviewer effort from
the time between green CI and merge.

If serialized checks dominate, the project owns a shadow comparison of
job selection and push timing with all required checks intact. If agents
duplicate an effect or lose a handoff, first test a focused clarification
in `autonomous-run` or `deliver` against the interrupted cases. If tests
miss a genuine invalid state, install the smallest regression at the
owning interface after review. Consider the [skill-specific proposals](pstack-comparison.md#what-to-test-before-changing-a-skill)
only if a project fix leaves a transferable gap. None of these observations
requires a new role, runtime, scheduler, telemetry service or global rule.
