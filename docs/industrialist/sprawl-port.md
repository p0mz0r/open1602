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

## Mine chains (step 3)

The sprawl mine chains, ported to `p0mz0r/industrialist` at `0e81278b`. That is the port merge `83dd5e97` plus a fix: an early mine is built only while income covers the mine's and one market's running costs. Files, commands and the summary are in [`measurements/industrialist-sprawl/mines`](../../measurements/industrialist-sprawl/mines/).

**Setup.** Same save, command and phases as the baseline. The `mine` arm is a frozen copy of the llvm-mingw clang Release build of `0e81278b` (`build/giant/mines/o1602-tool-0e81278b.exe`, SHA-256 `aa3c7c06…d2b6`). For fair tick times the baseline `ind` binary ran again at the same time: 6 runs at once, then the traced `mine` phase 0 on its own. That traced run ended with the same state hash as the untraced one. The `ind` rerun reproduced the baseline exactly: same three state hashes and byte-identical end saves. The `spr` rows are the recorded baseline runs, which ran 8 at once, so their ticks are not comparable with this run's.

| Phase | Inhabitants | Giant-island inhabitants / houses | Gold | Taxes / running costs per min | Cities | Giant-island mines / markets | Mean / max tick | Computers | Peak memory |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `mine` 0 | 45,282 | 19,885 / 906 | 3.12 M | 106,286 / 72,023 | 50 | 23 / 337 | 20.5 / 219 ms | 82.6% | 769 MB |
| `mine` 300 | 45,525 | 19,798 / 919 | 2.90 M | 108,145 / 75,040 | 51 | 21 / 349 | 21.8 / 250 ms | 83.6% | 770 MB |
| `mine` 900 | 45,194 | 20,471 / 924 | 3.04 M | 105,517 / 71,724 | 49 | 21 / 346 | 22.5 / 234 ms | 83.5% | 770 MB |
| `mine` mean | 45,334 | 20,051 / 916 | 3.02 M | 106,649 / 72,929 | 50 | 21.7 / 344 | 21.6 / 234 ms | 83.2% | 770 MB |
| `ind` mean (rerun) | 45,392 | 19,658 / 898 | 3.08 M | 106,222 / 70,504 | 51.3 | 15 / 317 | 21.9 / 234 ms | 83.3% | 767 MB |
| `spr` mean (recorded) | 49,461 | 23,747 / 1,324 | 2.95 M | 116,520 / 76,563 | 49 | 23 / 350 | 31.3 / 307 ms (8 at once) | 89.4% | 782 MB |

The `ind` rerun's per-phase rows equal the baseline table, apart from ticks within noise: 23.2, 20.1 and 22.3 ms mean.

**Mines.** Giant-island mines added per player, phases 0/300/900: player 1 0/1/1, 2 2/0/2, 3 2/1/0, 7 0/0/1, 9 1/1/0, 10 1/1/0, 11 2/2/2, players 0 and 8 none. That is 8, 6 and 6 mines, against none in `ind` and 7, 9 and 8 in `spr`. Over all cities, mines rose from 38 to 70, 72 and 68 (`ind` 48, `spr` 64 in phase 0). The traced phase 0 logged 32 mine sites with road (`mine N at`), 8 of them on the giant islands. It also logged 73 distinct markets toward deposits (`mine N: market`, 74 lines), 34 of them on the giant islands. By player, sites/markets: 0 5/11, 1 1/2, 2 4/8, 3 4/9, 7 2/8, 8 4/5, 9 3/9, 10 2/9, 11 7/12. Cut at minute 95 like the `spr` trace, that is 27 sites (5 on giants) and 60 markets (30 on giants), against 22 (7) and 26 (17) in `spr`. A mine line has no island id, so "on the giant islands" means island-local X ≥ 100 or Y ≥ 90 (every other island is 100x90). The 8 giant sites match the 8 mines that phase 0 added there.

**Gold and debt.** No computer goes into debt at any 5-minute sample in either arm. The lowest values are player 8 at 359 and player 1 at 365 in `mine`, and 123 and 173 in `ind`. Player 12 is at about -336,000 in every arm, debt it brings from the start save. Against `ind`, two players' mean gold at minute 120 falls by more than their `ind` phase spread. Player 2 ends at 121k/73k/102k against 165k/128k/132k: 43k below, spread 37k. Player 10 ends at 130k/43k/95k against 114k/110k/119k: 25k below, spread 9k, nearly all of it in phase 300. Players 3, 8 and 11 end higher.

**Supplied-resident proxy.** Bench's class content value, not fulfilment. Residents at full content were 72%, 71% and 53% in `mine`, against 48%, 70% and 64% in `ind`.

**Reading.** The port builds mines on the giant islands: 6 to 8 per phase, about as many as `spr`, where `ind` builds none. It also builds 27 more markets there than `ind` (344 vs 317), close to `spr`'s 350. Running costs rise about 3% (72.9k vs 70.5k per minute) for about 0.06 M less gold, so the mines do not yet pay for themselves by minute 120. Inhabitants stay level with `ind`: +390 on the giant islands, -60 overall. `spr`'s growth (+4,000 on the giants) therefore comes from other parts, not the mine chains alone. Tick time, the computers' share and memory are the same as `ind` within noise. The income gate kept every computer out of debt, but players 2 and 10 end poorer than their `ind` spread. These are mechanism-level results from 3 phases of one save, not a significance claim.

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

## Paired follow-ups on 9 Gigantes

Each comparison uses two frozen llvm-mingw Release tools and the baseline save. For each phase (0, 300, 900), both arms play 120 minutes, sampling every five minutes with `--per-player`. All six untraced runs start together. For completed comparisons the changed arm then repeats phase 0 alone with logging enabled. Compare tick times only within each pair. The district review overlapped builds and tests in a separate worktree. All results are mechanism evidence from one save.

Each linked run record names the revisions and SHA-256 digests of the binaries. To repeat a pair, use the names and executables from the record as `-Arms` in [run.ps1](../../measurements/industrialist-sprawl/baseline/run.ps1), the changed arm as `-Trace` and an empty directory as `-Out`. Put the baseline `start-metrics.txt` there and run `python measurements/industrialist-sprawl/baseline/metrics.py OUT`. For the expanded summary, run `python measurements/industrialist-sprawl/baseline/paired.py OUT BEFORE AFTER REPORT_TOOL` with the two arm names and a tool supporting construction totals in `state --city-metrics`. It checks that the traced and untraced end saves match. The reports include per-player cash, taxes, costs and class content. A house lacking services means its current class lacks coverage. This does not measure goods fulfilment or fire safety.

### District placement and fire coverage

[District review](../../measurements/industrialist-sprawl/district-review/) holds small tool runs constant. Both builds predate upstream #958. The next comparison starts from the merge of #958 at `419b839d`. That change reopens exhausted housing and market searches after losses. With the new layout and rebuilding together the arena reached 167 / 165 houses at the hour, meeting upstream's stronger minimum of 165 each.

At 120 minutes, mean inhabitants went from 45,402 to 44,335 overall and 20,157 to 20,272 on the giants. Off the giants the loss was 1,182 residents and 85 houses. The trace selected 42 centres and logged no house swaps. Markets changed by -21/-14/-1 and chapels by +7/+17/+34 across phases. Mean taxes fell by 2,886 per minute and upkeep by 1,029, leaving a smaller operating surplus. Gold fell by 39,541. Fewer houses outside the giants and lost tax income explain more of the shortfall than direct placement costs. Mean ticks were 24.45 to 24.62 ms. Peak memory stayed below 781 MB. Both arms had zero houses lacking current-class services, though only 81% of houses in the changed phase 0 were in fire-station range (85% before).

### Frontier markets

[Frontier markets](../../measurements/industrialist-sprawl/markets/) compares Settler expansion with the merged districts and fire recovery. A local search must place the road and market together and put the target within half a market radius. The income and cash test also budgets the next building. The weighted search for mine routes stays separate. The trace counts distinct city and target pairs.

Phase 0 logged eight frontier markets for players 2, 7 and 9, four on giant islands 3 and 7. Mean giant markets went from 344 to 353, houses from 926 to 911 and inhabitants from 20,271 to 20,113. Overall inhabitants went from 44,339 to 44,980 and gold from 2.98 M to 2.95 M. No current-class service gaps were reported at the end. Mean tick time rose from 19.96 to 20.20 ms, average phase maximum stayed at 187.5 ms, computer share went from 83.4% to 83.9% and peak memory stayed at or below 780 MB. The land claims worked without a corresponding increase in giant housing.

### Search steps per visit

[Search steps](../../measurements/industrialist-sprawl/steps/) isolates the additional cursor advances in mature Improved cities. Each twelve road segments earn another step up to the existing eight-step budget. The loop ends when the task changes.

The extra steps raised mean ticks from 20.98 to 31.84 ms (+52%), average phase maximum from 203 to 229 ms, computer share from 84.0% to 90.4% and peak memory from 768 to 772 MB. Mean giant houses increased from 911 to 1,079, while residents rose from 20,113 to 20,575 on the giants and from 44,980 to 45,693 overall. Gold fell by 206k to 2.75 M. Phase 900 ended with one house lacking services (player 1, island 108, nine houses without market), against zero before. This is a material speed and cash cost for more building, and the extra housing has not filled proportionally.

### Construction ledger

[Ledger comparison](../../measurements/industrialist-sprawl/ledger/) isolates booking temporary construction reservations. A successful build now accounts for the goods once. The changed arm is the new ledger baseline. The construction totals are stock units (32 per tonne) over the last 60 closed minutes per city, fewer for new cities. Ware 22 is tools, 23 wood and 24 bricks. Minutes are summed over the cities reporting each ware.

The controls reproduced all three search-step end saves byte for byte. Mean reported last-hour construction fell from 10,270 to 4,333 tonnes of tools, 18,110 to 7,720 of wood and 22,959 to 14,952 of bricks. This corrects the accounts. Population (45,693 overall and 20,575 on giants), houses, gold, taxes and upkeep matched in every phase. The same single current-class gap remained in phase 900. Mean ticks were 37.57 and 37.46 ms, peak memory 772 MB in both arms. The phase-0 trace logged 72 small runs carrying 316 tonnes. Five of 16 donors later received a run, the earliest after 60 seconds.

### Material budget

[Material budget](../../measurements/industrialist-sprawl/materials/) compares against the new ledger. The forecast covers pending promotions, the next housing batch, shared services, market and producers. A smith can delay another house but cannot lock promotions. A small tool run checks its donor's floor and forecast before subtracting ship bookings. The trace reports the shortest time from giving to subsequently receiving a small run by player and city. A receipt is a warning sign, not proof the first shipment caused the shortage.

All three ledger controls reproduced the preceding end saves. Mean inhabitants rose from 45,693 to 46,850 overall and 20,575 to 21,235 on the giants. Giant population changed by +894, -31 and +1,116 by phase despite fewer giant houses in all three (mean 1,079 to 1,046). Mean taxes rose by 2,545 per minute and upkeep by 1,657. Gold fell by 174,692 to 2.57 M. No sampled computer went into debt, but one reached 3 gold in phase 300. No current-class gaps remained at the end. Mean tick time went from 33.82 to 34.94 ms, computer share from 90.6% to 90.9% and peak memory from 772 to 769 MB. Mean last-hour construction tool use rose from 4,333 to 4,758 tonnes.

The repeated phase-0 trace reproduced the untraced save byte for byte. It logged 33 small runs carrying 184 tonnes, down from 72 runs and 316 tonnes. Two of 11 donors later received a run (after 250 and 330 seconds), compared with five of 16 and a minimum delay of 60 seconds. This is consistent with better donor protection, though the smaller number of shipments also reduces opportunities for a reversal. The trace cannot establish whether a donor missed a planned build.

### Rolling district growth

[Rolling growth](../../measurements/industrialist-sprawl/rolling/) adds Settler batches after the material budget. Optional growth pauses if the capital lacks food, required goods or current-class services, or taxes fall below city and military upkeep. Stage orders and recovery continue. A logged housing order is a queued search, not a completed house. Other characters retain their stage growth. There is no Industrialist character assignment or save change in this port.

All three controls reproduced the materials end saves. Logging reproduced the rolling phase-0 save. The trace recorded 11 distinct combinations of player, city and batch size across nine cities. Eight cities queued 236 housing searches. Giant islands gained standing houses in every phase (+104, +147, +139) and residents (+251, +1,334, +1,480). Mean giant housing rose from 1,046 to 1,176 and population from 21,235 to 22,256. Overall population changed by -459, -51 and +1,815, averaging 46,850 to 47,285. The gain on the giants coincided with 587 fewer residents elsewhere on average.

Mean gold rose from 2.57 M to 2.67 M. Taxes fell by 1,191 per minute and running costs by 2,268. No sampled computer went into debt (minimum 36 gold). For the three players with batches in the trace (2, 7 and 9), the lowest sampled taxes less reported running costs were +717, +143 and +171 per minute by phase. No house lacked current-class services at the end. Five-minute samples and end saves cannot establish continuous capital supply or the exact income at each order. The district growth test separately exercises service loss, low food and negative income.

Mean ticks changed from 41.01 to 38.73 ms, the average phase maximum from 276 to 286 ms, computer share from 90.6% to 89.9% and peak memory from 769 to 771 MB. This pair does not resolve the earlier 52% tick increase from extra search steps. The frozen arms predate the separate character identity and ship safety changes. These results cover Settler growth on one save.

### Keeping the extra search steps

[Two timing comparisons](../../measurements/industrialist-sprawl/search-time/) on the integrated branch kept the extra growth and beat the one-step control on mean tick time in every phase. The original 52% increase was measured before #967. In a separate diagnostic replay of two minutes from the search-step phase-0 end save, sampling the game thread every 2 ms and matching instruction addresses to llvm-nm symbols put 48% of executable samples in free_land for the old market build and 55% for the old extra-step build. Those samples include loading and saving. More search advances let cities finish tasks sooner and return to other planning work. The old result includes that work and the changing cities. It cannot be attributed entirely to site scoring.

By 49c47c91, #967 already counted free land by changed block. Repeated city upkeep scans and rebuilding road layouts after unrelated tile changes still took time. The first change shares upkeep totals within an Improved tick until a command. The second keeps the road piece at each tile, refreshes changed blocks and rebuilds the ordered runs only when a piece changes. Both keep the same search budget, scoring and cursor order.

| Batch | Build | Mean tick (ms) | Mean of phase maxima (ms) | AI wall time per tick (ms) | Peak MB |
|---|---|---:|---:|---:|---:|
| runs | Single step | 11.90 | 214 | 7.36 | 771 |
| runs | Full search before changes | 14.60 | 302 | 10.59 | 775 |
| runs | Cached upkeep | 12.25 | 297 | 7.75 | 776 |
| layouts | Single step | 11.81 | 214 | 7.72 | 772 |
| layouts | Cached upkeep | 12.12 | 292 | 8.04 | 775 |
| layouts | Cached upkeep and road pieces | 10.89 | 276 | 6.63 | 784 |

Compare within each batch. The current extra steps initially cost 22.6% over one step. Caching upkeep cut mean ticks by 16.1% against full search. In the second batch road reuse cut another 10.1% against cached upkeep. Full growth then averaged 7.8% faster than one step. The tradeoffs were 9 MB more peak memory than cached upkeep, higher worst ticks than one step and a mean still above the 6.25 ms budget for speed 8.

All full-search builds produced byte-identical end saves per phase, with the same five-minute population and house counts. The two phase-0 traces matched their end saves and each other across 74,348 log lines after stripping microsecond timings. Mean inhabitants were 47,779 overall and 22,085 on the giants, versus 45,361 and 20,203 with one step. Mean giant houses were 1,137 versus 967. All end saves had zero current-class service gaps.

For each batch in run.json, use the three named frozen Release tools in baseline/run.ps1 with the last arm as -Trace and a separate empty -Out. The nine untraced runs start together, then the trace runs alone. For each of the first two arms run baseline/paired.py against the last arm. Keep the three single-step rows once, then the full second comparison including its trace. Verify matching full-search save SHA-256 values by phase across both files. Other work ran on the machine, and the later-finishing arms ran partly under lighter load. These are observations on one save.
