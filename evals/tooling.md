# Tool selection checks

December 2026, macOS arm64, Codex CLI 0.177.4. Choose a specialist for uncertain
cross-file impact while keeping cheap local checks and a small tool catalog.
Use disposable repositories. Do not index personal or company code for this trial.

## Fixture and independent oracle

Split at the path markers, omitting each marker. Commit the 12 files and make
separate clones for each arm. These are parser inputs, with no build step.

```text
-- ts/rate.ts
export function computeRate(n: number) { return n * 2; }
-- ts/bill.ts
import { computeRate } from './rate';
export function bill(n: number) { return computeRate(n) + 1; }
-- ts/alias.ts
import { computeRate as charge } from './rate';
export function receipt(n: number) { return charge(n); }
-- ts/order.ts
import { bill } from './bill';
export function checkout(n: number) { return bill(n); }
-- ts/dispatch.ts
import * as tariff from './rate';
export function dispatch(n: number) { return Reflect.get(tariff, ['compute','Rate'].join(''))(n); }
-- ts/other.ts
function computeRate(n: number) { return n - 1; }
export function unrelated(n: number) { return computeRate(n); }
-- py/cost.py
def net_cost(n):
    return n + 4
-- py/client.py
from cost import net_cost
def invoice(n):
    return net_cost(n)
-- cs/Fee.cs
public static class Fee {
    public static int CalculateFee(int n) { return n + 4; }
}
-- cs/Ledger.cs
public class Ledger {
    public int Book(int n) { return Fee.CalculateFee(n); }
}
-- sol/Tax.sol
pragma solidity ^0.8.20;
library Tax {
    function taxDue(uint256 n) internal pure returns (uint256) { return n / 10; }
}
-- sol/Cart.sol
pragma solidity ^0.8.20;
import {Tax} from "./Tax.sol";
contract Cart {
    function pay(uint256 n) external pure returns (uint256) { return Tax.taxDue(n); }
}
```

By inspection, changing the exported rate affects `bill`, `receipt` and dynamic
`dispatch` directly, plus `checkout` through `bill`. Exclude `unrelated`.
Count functions separately from definitions and import rows. The other three
consumer pairs are `net_cost → invoice`, `CalculateFee → Book` and `taxDue → pay`.

## Retrieval and cost

Index each graph clone separately. Use `codegraph init --local-only -y` or
`gitnexus analyze --index-only` with an isolated home. Run each lookup below.
For the compact MCP arm, use a temporary stdio server in that clone only,
`codegraph serve --mcp --no-telemetry --path "$PWD"` with `CODEGRAPH_NO_DAEMON=1`.
Its default tools list exposed only `codegraph_explore`.

| First lookup | Evidence returned | Bytes / approximate tokens |
| --- | --- | ---: |
| `rg -n 'computeRate' ts` | Six lines including the decoy, the aliased import and the direct call. No alias invocation or second hop. | 401 / 124 |
| `codegraph callers computeRate -f ts/rate.ts` | Both static direct callers and two import rows | 247 / 79 |
| `codegraph impact computeRate -f ts/rate.ts -d 2` | Both static callers and checkout, excluding the decoy | 332 / 100 |
| `codegraph_explore` query `computeRate ts/rate.ts` | Both definitions with source, static consumer hints including checkout | 1,208 / 331 |
| `gitnexus impact computeRate --file ts/rate.ts --depth 2` | Same three static functions in JSON | 1,810 / 546 |

All first lookups missed dynamic dispatch. Reading the namespace import and
computed property settled it. CodeGraph 1.6.7 found all three other pairs with
`callers`. GitNexus 1.6.9 impact found Python and C# but could not find `taxDue`.
Its network-disabled test lacked the optional full-text extension. No BM25 comparison.
The newer [1.6.12 provider registry](https://github.com/abhigyanpatwari/GitNexus/blob/v1.6.12/gitnexus/src/core/ingestion/languages/index.ts)
also lacked a Solidity provider. Only 1.6.9 ran here.

Single initial builds on 1,151 source bytes, using `/usr/bin/time -l` and `du -sk`.
CodeGraph took 0.88 s, peak process RSS 228 MiB, 232 KiB index directory
before warm reads (264 KiB with shared memory). GitNexus took 1.56 s, 618 MiB
and 2,444 KiB. No index is needed for text search. The CodeGraph bundle itself
took about 307 MiB. These tiny cases say little about scaling.

## Fresh Codex trials

One Sol ultra session per arm, no delegation, hooks or memory in these trials.
Ask for function consumers within two calls of the export, including dynamic ones.
Require the indicated first lookup, then `cat ts/*.ts` in a separate call to
cross-check. Report omissions and false positives. All three named the correct
four consumers after inspection. An initial CLI prompt requesting a home-directory
override was rejected before execution and excluded. The completed CLI run used the installed command.

| Arm | Total input + output | Cached input included | First → last request input | Growth |
| --- | ---: | ---: | ---: | ---: |
| ripgrep | 58,432 + 256 | 44,425 | 19,156 → 19,761 | 605 |
| CLI impact | 58,447 + 434 | 44,436 | 19,163 → 19,765 | 602 |
| MCP explore | 57,643 + 264 | 43,820 | 18,734 → 19,577 | 843 |

Raw body sizes above use UTF-8 and `o200k_base` estimates. The shared source read
added about 152 tokens. With both bodies fully retained, that gives 276 for ripgrep,
252 for CLI impact, 483 for explore and 698 for GitNexus. GitNexus only had a
local CLI probe. Session totals come from `turn.completed`, request inputs
from `token_count`. Growth includes prompts, model actions and tool envelopes.
It cannot isolate retained retrieval tokens. Startup context varied. No cost or
speed advantage follows from one run or the number of calls.

The upstream [one-question comparison](https://github.com/colbymchenry/codegraph/blob/v1.6.7/README.md#benchmark-results)
used Opus. A [three-turn Sonnet study](https://github.com/colbymchenry/codegraph/blob/v1.6.7/docs/benchmarks/residual-context-occupancy.md)
across 56 sessions reported lower total throughput with the graph on six of seven
repositories but 82% higher average residual retrieval context. Neither study
establishes a Codex CLI effect. Choose targeted CLI for disambiguation and small
answers. Explore can help with unfamiliar code but also returns source and
[opinionated tool instructions](https://github.com/colbymchenry/codegraph/blob/v1.6.7/src/mcp/tools.ts).

## Freshness and collaboration

- Initialize a linked worktree independently at the same commit. Add a new
  importing caller there. The CLI missed it before `sync` and found it after.
  Add a different caller in the original while serving MCP. The watcher logged
  one sync in 205 ms and the new symbol resolved at three seconds. The databases
  had distinct inodes and neither worktree reported the other's new caller.
- Two simultaneous CLI queries matched the serial outputs byte for byte.
  In a separate fresh thread, two overlapping `pe-explorer` workers ran callers
  and impact on the same settled index. Both exited zero with the expected rows.
  Parent plus worker token totals were 118,081 + 46,679 + 46,612 including cache.
  This tests shared reading only. Keep one writer for index maintenance.
- The [symbol resolver](https://github.com/colbymchenry/codegraph/blob/v1.6.7/src/graph/symbol-lookup.ts)
  and [bounded incoming-edge traversal](https://github.com/colbymchenry/codegraph/blob/v1.6.7/src/graph/traversal.ts)
  depend on indexed edges. Check the [worktree guard](https://github.com/colbymchenry/codegraph/blob/v1.6.7/src/sync/worktree.ts)
  and [MCP writer ownership](https://github.com/colbymchenry/codegraph/blob/v1.6.7/src/mcp/writer-lock.ts)
  when changing modes.

## Provenance and adjacent tools

The [release asset](https://github.com/colbymchenry/codegraph/releases/tag/v1.6.7)
passed the pinned digest and GitHub workflow attestation checks in the
[catalog](../config/tooling.md). The [build-to-tag diff](https://github.com/colbymchenry/codegraph/compare/a9ca3998927a91e840c63cc3defa9f83b091032b...1dd70eb2f9987e2110f8962557f467f6107a94ae)
only changed the changelog. With install scripts disabled, npm verified both
package signatures and attestations. The platform package matched the extracted
launcher, Node runtime and library tree including the native kernel byte for byte.

OpenAI Docs search for `Codex mcp_servers startup_timeout_sec` returned a generic
API page first and the relevant Codex section second. Fetching the section by
anchor reduced 28,308 characters to 2,145. Optional startup sometimes missed the
initial catalog deadline. A fresh Codex call returned the section and the default
of 10 seconds. [Context7](https://github.com/upstash/context7) 4.9.13 resolved
Playwright and returned `on-first-retry` with an upstream link. Both used only
public inputs. Chrome DevTools was reviewed from documentation without launching a browser.
