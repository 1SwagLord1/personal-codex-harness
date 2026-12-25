# Personal Engineering 0.8.0 in operation

On 25 December 2026 the personal marketplace and the installed plugin matched
accepted main `dbb0d1954a5580f48d14add367a814e49b218df7`. This record applies
to one installation at that revision. The [v1.1 inventory](../INVENTORY.md)
retains its original 0.7.0 observations.

## What reached main

The starting point was `34de01c2f8933cc27d85fcd4c701dcbf2debee8b`. Both
Validate events passed on each reviewed head. For each new base, applying
the original delta in a clean clone produced the same tree as Git's merge
calculation. The affected path set stayed the same. Local validation ran
on that composition. Some GitHub previews still named the earlier base.
Those previews were checked against their own parents. The live tip was
checked separately before each head-pinned squash. Each actual parent and
result tree matched, and Validate passed on main before the next change.

| PR | Reviewed head | Squash on main | Validate run on main |
|---|---|---|---|
| #18 | `f607a0eec413fb9dfedaed70117ff3137c475b46` | `2295bc6c8cfb049dfdc77f37aaf4699621e9cd26` | [51822462588](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/51822462588) |
| #19 | `9e7e2a88381a24e4b45c897ed94a060ca1fd86e5` | `955163b5264c6319262236763eab2cd7e9a66fec` | [51822625807](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/51822625807) |
| #22 | `7cc50eac3bc3393e9c96bbc3a441b1042ca44423` | `dc04fe7c35239e7b8ab8c084cd2ce94d6d3ab32d` | [51822737755](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/51822737755) |
| #23 | `df37587ba248eca6725cf20fa605d03674dc8364` | `227af5d37bd612bbdb79fff54fb98e63efd6cc33` | [51822876324](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/51822876324) |
| #24 | `0431359ef3f8c7c8339d89311b26354cb551bee5` | `fd26d7322d2b4b19df2ed101093e3692ba63007c` | [51822982380](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/51822982380) |
| #25 | `43dc404afb41c655e1c369ce84ecac8592d52694` | `dbb0d1954a5580f48d14add367a814e49b218df7` | [51823105997](https://github.com/1SwagLord1/personal-codex-harness/actions/runs/51823105997) |

## Installation checks

From outside the developer checkout, the scoped commands were
`codex plugin marketplace upgrade personal-harness` and
`codex plugin add personal-engineering@personal-harness`. The plugin and
marketplace source at the final tip matched reviewed PR #19. All 21 cache
files matched the Git blobs byte for byte, with no extra files or symlinks.
The strict `bash scripts/verify-install.sh` from accepted main passed.
The pending verifier changes in PR #21 were outside this installation.

Native discovery returned 17 enabled entries without errors. A fresh
session resolved `$personal-engineering:harness-version` in the installed
0.8.0 cache. Its entry SHA-256 was
`4f8e51a439f7abe1b9cedb9e5063b541ffcf318d509d7a3ddf64d45f51835859`.
Each of `write`, `technical-writing` and `edit` could read
`editorial/argument.md`, `editorial/language.md` and
`editorial/research.md` relative to its entry. All nine lookups succeeded.

## Operating boundary

The global policy, configuration and six role files retained their bytes
and modes. The override state, both memory root identities, seven NMT links
and the third-party cache version inventory were unchanged. Normal memory
capture can continue. This check covers the memory setup, without comparing
private memory content. The proposed global writing policy remains inactive.

The working CLI was 0.180.0. Native configuration reported
`gpt-6.3-astra`, low effort, fast service and a 256,000-token context.
The role defaults still specified `gpt-6.2-sol` and ultra. The historical
[profile](trial-profile.md) and versioned settings were left intact.
The working access settings remained `danger-full-access` and `never`.
The [second Stack trial](stack-second.md) restricted its own child
commands in disposable environments.
