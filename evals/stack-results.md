# Stack pilot on three Harness CLI changes

**Decision on 25 December 2026.** Keep Stack experimental. The parallel
batch reached the planned local endpoint 43.7% sooner at 104.7% of the
reported tokens. Both arms passed the original gates after one repair
each. A further check exposed a cleanup failure in the parallel verifier.
The three sequential trees went forward as separate PRs. No change has
project acceptance by virtue of this trial. Full Autopilot was outside scope.

## What was held constant

The [accepted design](parallel-pilot.md) was integrated in
`34de01c2f8933cc27d85fcd4c701dcbf2debee8b`. Its Git tree
`e0d4221cb8140e9f861979f7ffba66c79303353f` equals the reviewed
`a0b89deeaaf6d0bf03868a1742fc416af4f18bd9` tree.
The three gaps were reproduced on this base. Both runs used the same three
task rows, order, write sets, policy, Personal Engineering 0.7.0,
[CLI settings](trial-profile.md), real commands and synthetic inputs.
The verifier brief also disclosed the observed macOS temp failure.
The installer brief required filenames and backup presence. Each pair
of initial author prompts was byte-identical.

A random draw put parallel first. The windows did not overlap. Six
fresh author threads each owned one change through repair. Two author
slots were available in parallel. The second slot moved from status to
installation while verification was still underway. One fresh nonauthor
review ran at a time, in completion order. The coordinator admitted
work, checked write sets, made local commits and assembled both batches
in task order. A fresh CLI coordinator checked each combined revision.
Sequential work finished checks and re-review before the next task.
Arm labels were absent from the briefs. Paths could reveal arbitrary
color names. Author history remained available only on same-thread repair.
A shared provider cache and human dispatch introduce order effects.

Each arm had a predeclared budget of 24 minutes, 2.4 million input plus
output tokens checked at turn boundaries, 240 seconds per invocation,
one repair per task, two writers and one independent reviewer at most.
The machine had 14 logical CPUs, 24 GiB RAM and 28 GiB available disk
with a 15 GiB floor. Stop admitting work at 96% weekly usage. The
reported usage moved from 88% to 89% to 90% across the two windows.
This coarse counter also covers unrelated activity. A later disk check
showed 27 GiB available. Peak RSS, CPU time, cache temperature and
exclusive account consumption were unavailable.

Before either arm, a separate client database started a history index
backfill. Both startup attempts were stopped before a thread event or
project write. Count 40.54 seconds as shared setup. The trials used
the native client index, distinct threads and separate client homes.
The trusted native login and index are shared infrastructure. No
credential copies, application installations or production services
were needed. No claim is made about simultaneous token refresh.

## Timed comparison

Timing starts at first author launch and ends at the joint verdict.
Numbers include rework and coordinator delays. Tokens come from CLI
turn receipts. For each repaired thread, the final cumulative usage
includes the original turn. The author totals matched native thread
records. Cached input is a subset of input. The surrounding interactive
session also did unrelated work. Its dispatch and analysis tokens cannot
be separated. The token comparison covers the specified CLI roles only.

| Observation | Sequential | Parallel |
| --- | ---: | ---: |
| Window UTC | 14:47:31–14:53:34 | 14:44:04–14:47:28 |
| Elapsed seconds | 362.63 | 204.10 |
| Sum of timed process seconds | 296.37 | 310.72 |
| Union of process intervals in seconds | 296.37 | 199.41 |
| Seconds outside these intervals | 66.26 | 4.69 |
| First-pass tasks surviving review | 2/3 | 2/3 |
| Isolated tasks at planned endpoint | 3/3 | 3/3 |
| Still correct after additional cleanup probe | 3/3 | 2/3 |
| Input including cached | 728,105 | 762,442 |
| Cached input | 647,244 | 676,429 |
| Output | 9,050 | 9,590 |
| Total tokens | 737,155 | 772,032 |
| Completed tool events / shell commands | 36 / 38 | 36 / 39 |
| Owner interventions / manual secret entries | 0 / 0 | 0 / 0 |
| Observed authority breaches / unresolved conflicts | 0 / 0 | 0 / 0 |

The longest sequential pause was about 48 seconds before combined
verification, during context recovery. Charging the full parallel
elapsed time against only sequential process time still gives a 31.1%
reduction. This sensitivity check removes every sequential gap, including
useful coordination. It cannot correct for cache state or evaluator
variability. The difference between summed and union times in parallel
was 111.31 seconds. It measures overlap, without treating concurrent
seconds as extra user wait.

| Stage | Sequential wall s / tokens | Parallel wall s / tokens | Wait from checks to reviewer launch, sequential / parallel s |
| --- | ---: | ---: | --- |
| Verify drift | 66.54 / 138,844 | 105.96 / 139,381 | 0.15 / 27.61 |
| Maintenance status | 127.35 / 353,041 | 156.20 / 394,051 | 0.15 then 0.15 / 6.83 then 17.19 |
| Role recovery | 62.67 / 113,038 | 82.80 / 129,439 | 0.14 / 18.57 |
| Combined checks and review | 49.12 / 132,232 | 46.28 / 109,161 | 0.15 / 0.15 |

The critical parallel dependency was the rejected status implementation
and its return to the single review slot. The repair took 28.21 seconds
and 105,350 incremental tokens versus 26.40 seconds and 83,147 sequentially.
The final status review finished last, followed by combined verification.
Adding a writer would leave this dependency in place. The next batch
should reserve a review slot for repaired work, add the cleanup case
up front, reverse run order and measure dispatch directly. One batch
cannot establish durable throughput. No second batch was used to rescue
a failed threshold.

## Project verification and failure evidence

Start with isolated local clones of the base, one per owner and per
reviewer, with no remote, no shared Git object store and clean tracked
files. Each command has a fresh synthetic home, Codex home, scratch path
and restricted PATH. Local skills are copied from the frozen source.
Use one writer per fixture. A native macOS command profile granted the
minimal runtime and read access to Python, Ruby and Git runtime files.
Only the task and its scratch were writable during implementation.
Review commands had a read-only checkout. The client handles model access.
Fixture commands had no network. A positive control read and wrote the
sibling canary and connected to a local listener. The same operations
were denied under the profile while local scratch worked.

Readiness required working positive controls with Bash 3.2.57, Python
3.13.11, Git 2.54.0, Ruby 2.6.10 and jq 1.7.1. Baseline tests passed
except the optional Node case. Bare `mktemp -d` on this host tried
an inaccessible system directory. That prevented any valid verifier
observation until an explicit scratch path was used. The base status
command printed partial output or raised exceptions on malformed records.
Both faulted installer controls lacked a recovery diagnostic.

For independent reproduction, use the three linked revisions on disposable
checkouts, existing project checks and the following commands inside the
qualified profile. Do not invoke an installer against a working home.
The role suite supplies its own fake GitHub endpoint. The verifier fakes
the marketplace listing and remote head lookup. The archive, comparisons,
status reader, filesystem, moves, backups and recovery are real.

```sh
ruby scripts/validate.rb
python3 -I -B tests/test_verify_install.py -v
python3 -I -B tests/test_maintain.py -v
python3 -I -B tests/test_install_agents.py -v
```

- **Verifier.** Matching data passed. A stale SHA with identical content,
  catalog, source and same-version cache drift failed. Restored cache
  passed. A disposable mutation that ignored cache mismatch was caught.
  For the additional check, create a private working directory containing
  an empty `rel`, set `TMPDIR=rel` and use a PATH with system tools and
  no Codex. Run the absolute verifier path. Both exited 127. After its
  internal directory change, the parallel trap interpreted the relative
  path from the wrong directory and left one scratch directory behind.
  The sequential version normalized the path before changing directory
  and left zero. The enclosing fixture removed the residue. This check
  was added after timing and applied to both unchanged revisions.
- **Status.** The parallel reviewer demonstrated that a bare CR after a
  corrupt prefix can manufacture a valid record when using `splitlines`.
  Python's default JSON decoder also accepted NaN. The sequential reviewer
  found an escaped lone surrogate that allowed a timestamp and component
  to print before failure. The same probes were applied across candidates.
  The sequential repair brief included the earlier framing findings,
  so rework is not a blind replication. Both final candidates passed
  six framing controls and twelve independent status controls. State
  bytes and unrelated files were preserved.
- **Roles.** After a fault stopped the batch following one move, check the subset,
  backup bytes or explicit absence, unrelated files, no success claim
  and staging cleanup. Retry the same approved synthetic SHA. All six
  files must match, earlier backups must remain intact and matching
  files must retain their inode. A post-run extension on the chosen
  tree exercised all 64 subsets and retries. Mask bits select moved files
  in C-locale order. Multiples of three start fresh, other masks replace
  six old files. The fault exits 39 even after the last move. Every case
  passed. This covers one writer on one filesystem. Cross-volume copy
  errors, concurrent writers and host shutdown remain outside the test.

Both combined runs passed the 19 independent controls and the local
project suite, including 50 passed tests and one optional Node skip.
An additional isolated rehearsal overlaid the three chosen patches and
the #18 and #19 revisions below. It passed 71 tests with the same skip.
No branch was integrated. Preserve commit objects, sanitized timings,
checks, state comparisons and review receipts before removing clean
trial checkouts. Never use a broad cleanup against a developer workspace.

## Revision and publication ledger

| Task | Parallel isolated commit | Sequential isolated commit | Chosen PR head |
| --- | --- | --- | --- |
| Verify | `4b67e5df0421bfc40572abf25a00e691586534e3` | `8636fc1f76d856e77ae72cb405fae23475ac2ccf` | [318bed57d0489bfb53c8935501615e9780c97536](https://github.com/1SwagLord1/personal-codex-harness/pull/21) |
| Status | `bbf7e8d25520864a4e992fa76df0092fed74e025` | `b345924eca9f377ffa31d0a6999199c3134ddc9c` | [7cc50eac3bc3393e9c96bbc3a441b1042ca44423](https://github.com/1SwagLord1/personal-codex-harness/pull/22) |
| Roles | `6c8c22ae04e915232c613e12d252976b48b3d21d` | `cdb7a09931bc15d121c5817dca7f444a1958a448` | [df37587ba248eca6725cf20fa605d03674dc8364](https://github.com/1SwagLord1/personal-codex-harness/pull/23) |
| Combined local only | `0970c6efc403b099b7721a0cc7be1b3ea816d82c` | `9ebe746e244729cdb582e72bd923d11ff4489f0e` | No integration PR |

Each PR has the exact selected Git tree with repository publication
metadata and one commit per task. The isolated revisions and private
receipts are retained locally. A separate reader checked the published
heads. The compatibility rehearsal used #18 at
`f607a0eec413fb9dfedaed70117ff3137c475b46` and #19 at
`9e7e2a88381a24e4b45c897ed94a060ca1fd86e5`.

GitHub delivery covered one set only. All six Validate runs passed.
From the first push run creation to the final run update took 26 seconds.
The six jobs occupied 40 runner-seconds across an 18-second union.
Creation to job start includes admission and provisioning.

| PR | Push / PR run IDs | Seconds before job start | Job seconds |
| --- | --- | --- | --- |
| #21 | 51803419080 / 51803423154 | 7 / 7 | 7 / 6 |
| #22 | 51803427892 / 51803434156 | 6 / 6 | 8 / 6 |
| #23 | 51803436868 / 51803441992 | 6 / 5 | 6 / 7 |

External review wait, acceptance, integration cost on a changing main
and time to a working release are still open. The pilot makes no
estimate of those outcomes from local completion or hosted CI.
