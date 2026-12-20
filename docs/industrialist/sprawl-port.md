# Sprawl port results

Measurements for porting the [sprawl reference](implementation-plan.md) parts in steps 3 and 4. Each port is compared against the baseline below.

## Giant-island baseline (9 Gigantes)

Step 0 baseline before any sprawl part is ported. No AI code changed. Files, commands and the summary are in [`measurements/industrialist-sprawl/baseline`](../../measurements/industrialist-sprawl/baseline/).

**Setup.** Start save `giants.o1602`, the start of the sprawl branch's 120-minute traces, SHA-256 `fddba221…9d87`. Game second 31,508, 13 players, 10 of them computers. Seat 0's human is handed to a computer by `bench`. Player 12 owns no giant-island city. The nine giant islands are islands 0–8, one home city each. Both arms ran `bench --minutes 120 --period 5 --per-player --ai-phase P` with phases 0, 300 and 900. All six end-state hashes differ. A traced phase-0 run per arm (`O1602_AI_LOG=1`) gives the mechanism counts. The industrialist trace ended with the same state hash as the untraced run, so logging changed nothing.

| Arm | Build |
|---|---|
| `ind` | `c8796127` (code as `1599ed64`), llvm-mingw clang Release. Plus the bench resume of a paused save, committed with this baseline (`tools/o1602-tool/bench.cpp`). Without it the save stays paused and no tick runs |
| `spr` | `sprawling-ai/build/ci/bin/o1602-tool.exe`, built 2026-12-16 from the uncommitted tree after the regression fixes, same toolchain. Predates `9ea19bb1` and `4047a1c0`, so it lacks the main merge, the lifted frontier cap and the fire rebuild |

Per-city numbers come from `o1602-tool state END.o1602 --city-metrics`. Start: 29,557 inhabitants in all, 16,149 in 800 houses on the giant islands, 15 mines and 268 marketplaces there.

| Phase | Inhabitants | Giant-island inhabitants / houses | Gold | Taxes / running costs per min | Cities | Giant-island mines / markets | Mean / max tick | Computers | Peak memory |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ind` 0 | 45,677 | 19,871 / 908 | 3.09 M | 106,428 / 69,690 | 50 | 15 / 318 | 23.3 / 188 ms | 84.5% | 769 MB |
| `ind` 300 | 45,444 | 19,609 / 897 | 3.08 M | 107,348 / 70,612 | 52 | 15 / 320 | 19.9 / 188 ms | 81.3% | 767 MB |
| `ind` 900 | 45,056 | 19,495 / 888 | 3.06 M | 104,891 / 71,211 | 52 | 15 / 312 | 22.7 / 234 ms | 83.7% | 766 MB |
| `spr` 0 | 50,342 | 24,075 / 1,347 | 2.88 M | 119,451 / 79,099 | 48 | 22 / 353 | 30.9 / 391 ms | 88.9% | 781 MB |
| `spr` 300 | 48,598 | 23,983 / 1,331 | 2.97 M | 114,776 / 75,070 | 49 | 24 / 348 | 32.7 / 297 ms | 89.8% | 782 MB |
| `spr` 900 | 49,444 | 23,184 / 1,295 | 2.99 M | 115,333 / 75,520 | 50 | 23 / 348 | 30.1 / 234 ms | 89.4% | 784 MB |

Mean and max tick are game-thread CPU time. "Computers" is that step's share of wall-clock tick time. All eight runs ran at once on an 8-core Ryzen 7 2700X, while an idle game client was open, so ticks are comparable between arms but not with the 24.4 ms the plan records for the branch point. Per-player and per-city values, classes and content are in `summary.jsonl`.

Traced phase 0, counted up to game minute 95 (the sprawl trace stopped at minute 96 when its runner timed out):

| Arm | Mine sites with road (`mine N at`) | Markets toward deposits | Frontier markets | District batches (city, batch) | Base-path mines built |
|---|---:|---:|---:|---:|---:|
| `ind` | 0 | 0 | 0 | 0 | 27 (33 by minute 120) |
| `spr` | 22 | 26 | 18 | 42 | 40 |

Over all cities, mines rose from 38 to 48 in `ind` phase 0, all of them off the giant islands, and to 64 in `spr`.

**Supplied-resident proxy.** This is bench's per-player class content value, not fulfilment. Residents in classes at full content (128) were 48%, 70% and 64% in `ind` and 68%, 66% and 71% in `spr`. It is a snapshot at minute 120 and swings between phases.

**Reading.** On the giant islands `ind` adds about 3,500 inhabitants and 100 houses, builds no mine there and adds about 50 markets. `spr` adds about 7,600 inhabitants and 520 houses, 7 to 9 mines and about 80 markets. The mine chains, frontier markets and district batches appear only in `spr`. `spr` also ends with 9% more inhabitants overall, 0.1 to 0.2 M less gold and about 9% higher running costs. It costs about 40% more mean tick time (31 vs 22 ms), with the computers' share at 89% against 83%. Memory is equal within 2%. These are mechanism-level results from 3 phases of one save, not a significance claim. The `spr` binary is an older uncommitted state, so ports from `4047a1c0` or the aggressor worktree may differ. Sprawl's `reserve_goods` is not part of `ind`. Landing it changes the goods ledger and requires a new baseline.

## Districts (step 3)

[Runs and per-city results](../../measurements/industrialist-sprawl/districts/) from the same save and commands as above. Each pair is baseline `ind` to `f85211cd`, which also includes mine chains and small tool runs. Housing follows normal stage orders. Rolling growth and the material budget are still absent.

| Phase | Inhabitants | Giant-island inhabitants | Giant-island houses | Gold |
|---|---:|---:|---:|---:|
| 0 | 45,677 → 44,013 | 19,871 → 19,843 | 908 → 905 | 3,089,793 → 2,965,335 |
| 300 | 45,444 → 45,029 | 19,609 → 20,139 | 897 → 946 | 3,076,037 → 3,026,877 |
| 900 | 45,056 → 44,748 | 19,495 → 20,462 | 888 → 936 | 3,062,606 → 2,931,338 |

Phase 0 selected 37 distinct district centres in 20 cities, 10 centres on giant islands. This counts each player, city and market centre once, including plans on load. Selection does not imply a house was built. Tracing produced a byte-identical end save. All six untraced saves reported zero houses lacking services for their current class (`--towns`).

Giant islands gained houses against baseline in two phases. Total inhabitants and gold were lower in all three. Mean ticks ran 15.0–17.2 ms and memory peaked at 767–772 MB with at most three district runs together and other work on the machine. The baseline ran eight together. These are mechanism observations from one save.

### District review before rolling growth

The same one-hour Improved arena, including its ten-minute reloads, has no fire station and only pioneer houses. The table shows both computers' house counts. The control changed only `Rules::fires` to `Outbreaks::Off`.

| Build | Minute 10 | Minute 60 | Minute 60, fires off |
|---|---:|---:|---:|
| Before districts, 6e93dd60 | 153 / 153 | 158 / 144 | 165 / 153 |
| Districts, 4577a4e7 | 124 / 153 | 115 / 73 | 165 / 159 |

Both builds logged fires before minute 10. The district layout made the loss worse. The fixture cannot build a brigade, and `without_fire` counts potential plots for the later material forecast. It does not direct placement. House search now favours plots within a fire station's radius, then gaps between unprotected houses when fires are enabled. This works even without a settler building in the rules. The arena ends at 115 / 104, above the restored hour-end minimum of 100 each but still below the previous build.

For the original district runs above, differences from the [mine-chain runs](../../measurements/industrialist-sprawl/mines/) at minute 120 follow. These also include the small tool runs. Counts cover all cities unless specified.

| Phase | Inhabitants | Gold | Giant houses | Other houses | Markets | Chapels | Running costs/min |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | -1,269 | -155,882 | -1 | -77 | +12 | +30 | -437 |
| 300 | -496 | +131,519 | +27 | -133 | -39 | +22 | -2,179 |
| 900 | -446 | -104,374 | +12 | -79 | -18 | +20 | +1,146 |

The phase-0 trace logged no house swaps. At the logged prices of 100 per chapel and 200 per market, the extra buildings standing in phase 0 represent 5,400 gold and 270 upkeep per minute. In the other phases fewer markets offset the extra chapels. These snapshots cannot reconstruct cumulative costs, demolition or lost production. The consistent shortfall is in houses off the giants during normal stage growth. There is no consistent rise in upkeep or fall in gold against the mine arm. The three deferred checks in `need_houses`, `task_houses` and `need_public` still allow construction to spend upgrade materials. Whether that diverted growth needs a separate budget comparison.
