# Industrialist · Supply hold (collapse candidate 1)

**Verdict: the hold does what it says but does not prevent the phase-900 collapse.** It keeps the home's merchants at 300 through the cloth shortage at minutes 310–330 (base: 413 at 320). Aggressor 3 still raids the cloth colony at minute 329, the home still loses its cloth, alcohol and tobacco by 340, and debt still costs it the city. The Industrialist ends with 48 residents (base 54), so this is still a collapse by the 70 % rule. The cash crisis comes about 75 minutes later and is much smaller: gold stays positive through minute 440 (base: first negative sample at about 366), bottoms at −4,889 at 460 and ends at −2,737 (base −67,711). Phases 0, 300 and 600 show no stall: 1,493 / 1,096 / 1,008 residents at minute 600 against base 1,387 / 1,137 / 837. All runs are n=1 and measure the mechanism, not a balance result.

## The lock as built

`Engine::supply_hold` ([ai_planner.cpp](../../engine/sim/src/ai/ai_planner.cpp), called from `material_lock` before the debt test) applies only to Improved (`rivals()`), non-pirate, `character::kIndustrialist`. It looks at every city the Industrialist owns, not just the growth capital. It locks ascents with the existing material lock, whatever the gold, when all of the following hold:

* the city's top class (the highest with residents) is citizens or above (`top > kLockFromClass`, the debt lock's existing scope);
* for a non-food good in that class's `needs` list, `supply[w].ratio < kFullSupply` now, or the lock is already on;
* over the last `GoodsLedger::kQuarterMinutes` (15 min) the residents got less than they demanded (`Demand > Residents`);
* over the same quarter, purchases plus own freight exceeded the city's production (`production() < Bought + ShippedIn`).

The lock is released when no good qualifies, i.e. after a quarter with no shortfall or with own production ahead of imports. The existing debt and mine-saving branches then decide as before. While gold is below 3,000 an old debt lock can keep holding it (`kUnlockMoney` hysteresis). There are no new constants and no new saved state (AI state 27). Settler, other characters and Classic are unchanged.

Fixture: `ai: an Industrialist city holds ascents while its class's imported cloth runs short` ([test_ai.cpp](../../tests/unit/test_ai.cpp)). A profitable Industrialist home (10,000 gold, fully fed) whose citizens' cloth is short and shipped in is locked while a colony with more land is the growth capital. The Settler is not locked, settlers on top are not locked, and one delivery that refills the ratio does not free it. A quarter of full deliveries clears the lock. Cloth the city weaves itself and cloth that nothing brings are not held. The test fails with the hold disabled (three checks) and passes with it.

## How it got there (five frozen builds, same method)

| Build | Commit | Rule | Phase 900 seat 1 | Why it changed |
|---|---|---|---|---|
| v1 | `a2272dc1` | growth capital, any top class, production < imports + missing | wiped out by 340 | Phase 0 stalled at 6 settlers for 3 h (68 residents at 240, base 200). The stages that build the first workshops wait for the ascents being held. |
| v2 | `3e645ddb` | + citizens or above | identical to base | The capital by land was colony 15/0 (room 1,456 vs the home's 1,475, a tie within one district, so the lower island ID won). It locked at minute 315. The home 22/0, whose merchants ran out of cloth, locked only at 342. |
| v3 | `211b7618` | + every city | lost all cities by 540 | Phase 600: city 13/0 locked for 66 min (12,911–16,879 s) on spices that nothing delivered, held at one citizen house, and the city was lost by 360 (1,006 gold). |
| v4 | `7326f0f6` | + imports must exceed production | ≈ base to 310, no cities at 480 | 22/0 locked at 306, a delivery freed it at 313, relocked at 317.5. Merchants went from 300 to 389 in that gap. |
| v5 | `04cd9406` | + a lock holds while the quarter is short | table below | built |

Log lines for these steps: [events.txt](../../measurements/industrialist-supply-hold/events.txt).

## Phase 900 · Industrialist 1, base vs v5

The base is from [collapse.md](collapse.md) (frozen `5951561a`). Net is shown here as tax − city costs, without military: the unlogged stdout has no military upkeep. Military for the base is in collapse.md. Classes are residents (contentment) for 0 pioneers … 3 merchants.

| Min | Base residents by class | Base gold | Base tax / costs | v5 residents by class | v5 gold | v5 tax / costs | v5 units |
|---:|---|---:|---:|---|---:|---:|---:|
| 300 | 22 / 108 / 405 / 270 (all 128) | 3756 | 1866 / 924 | same | 3756 | 1866 / 924 | 6 |
| 320 | 29 / 144 / 315 / 413 (103) | 2261 | 1987 / 1079 | 26 / 144 / 390 / 300 (108) | 1967 | 1927 / 1105 | 10 |
| 330 | 36 / 140 / 315 / 374 (117) | 5160 | 1575 / 1093 | 36 / 142 / 381 / 279 (128) | 4149 | 1453 / 1023 | 10 |
| 340 | 3 / 43 / 292 / 424 (92) | 6388 | 1351 / 889 | 21 / 21 / 302 / 168 (35) | 3444 | 1073 / 819 | 14 |
| 350 | 0 / 36 / 294 / 307 (106) | 4539 | 1087 / 869 | 34 / 18 / 570 / 0 | 3376 | 1271 / 894 | 14 |
| 360 | 0 / 14 / 411 (58) / 0 | 2020 | 868 / 884 | 36 / 14 / 454 (65) / 0 | 2823 | 1030 / 929 | 14 |
| 380 | 0 / 18 / 463 (68) / 0 | 1198 | 981 / 849 | 20 / 65 / 431 (104) / 0 | 1028 | 1060 / 964 | 14 |
| 400 | 0 / 79 / 155 (78) / 0 | −3928 | 437 / 674 | 5 / 117 / 387 (96) / 0 | 2363 | 1049 / 889 | 14 |
| 600 | 4 / 43 / 7 / 0 | −67711 | 91 / 489 | 48 / 0 / 0 / 0 | −2737 | 94 / 110 | 0 |

Cities: base 2 → 1 at 350 (colony razed). v5 keeps 2 to minute 420; at 461 min (27,643 s), in debt at −5,039, restructuring gives up the home 22/0 (`gives up city 22/0, which costs 344 a minute`), and the colony (172 residents then) stays. Seat 3 lands on it again at 29,164 s and it shrinks to 48. Seat 3's surprise raid on colony 15/0 came at 19,724 s (base 19,754 s). At 20,443 s the home's report shows cloth, alcohol and tobacco at 0 and contentment 128/4/48/35/26. The hold stopped the extra merchants but not the loss of the supplier. [Five-minute data](../../measurements/industrialist-supply-hold/v5-p900-seat1.csv).

**Did it avoid the collapse?** No. It delayed and shrank the cash crisis: gold positive through minute 440 instead of about 366, minimum −4,889 instead of −67,711. It did not stop the population loss. This fits collapse.md: the raid and the lost imports caused the collapse, and the ascents only made it bigger.

## Phases 0, 300, 600 (Industrialist seat 3, 600 min)

| Phase | Base min 240 / 360 / 480 / 600 | v5 min 240 / 360 / 480 / 600 | v5 gold at 600 (base) |
|---|---|---|---|
| 0 | 200 / 636 / 1256 / 1387 | 200 / 636 / 1213 / 1493 | 45,647 (56,198) |
| 300 | 265 / 642 / 931 / 1137 | 265 / 642 / 931 / 1096 | 42,555 (45,655) |
| 600 | 396 / 363 / 362 / 837 | 396 / 461 / 687 / 1008 | 15,698 (1,125) |

No stall. Phase 300 ends 41 residents lower (no merchants yet at 600: 14 / 138 / 944 vs 0 / 192 / 945). The others end higher. Every v5 run exited 0. All versions at the sampled minutes: [summary.csv](../../measurements/industrialist-supply-hold/summary.csv).

## Commands

Build `build/werror` (Release, clang, `-DO1602_WARNINGS_AS_ERRORS=ON`) at `04cd9406`. Freeze `build/werror/bin/o1602-tool.exe` to `C:\tmp\industrialist-fix1\bin` (SHA-256 `9784dbfbac65649dc465b294611188bcdcc8b065f0191ed36130736ce63d8c57`; v3–v5 also kept as `bin-v3`, `bin-v4`, `bin-v5`; v1 and v2 runs used `bin` before it was replaced). Then:

```powershell
# copy of measurements/industrialist-supply-hold/run.ps1; at most two at a time
powershell -File C:\tmp\industrialist-fix1\run.ps1 -Phase 900 -Period 5        # unlogged
powershell -File C:\tmp\industrialist-fix1\run.ps1 -Phase 900 -Period 5 -Log 1 # O1602_AI_LOG=1
powershell -File C:\tmp\industrialist-fix1\run.ps1 -Phase 0    # also 300, 600 (period 30)
# = o1602-tool bench --players 5 --seed 17 --minutes 600 --period P --level 2 --ai open1602
#   --ai-phase PHASE --per-player --industrialists 1 --out STEM.o1602, then aggressor STEM.o1602
python -I measurements/industrialist-supply-hold/seat.py RUN.out SEAT [MINUTE ...]
```

v5 end-save SHA-256: phase 900 `44CFE2C7…`, 0 `A121006A…`, 300 `0FC7E617…`, 600 `35DA9270…`. The logged phase-900 run (21 min wall against 3 min unlogged) wrote the same end save byte for byte. Its log lines above are from that run.

## What is left

The hold works as a supply guard and does not stall these games, but it does not address the collapse's cause. Candidates 2 and 3 in collapse.md (emergency recruitment above core, surplus upkeep) and the colony's defense are closer to it. Whether to keep the hold is a balance decision on more seeds. The restructure step that gives up the home city in debt (v4 and v5, never in the base) is worth a look before more runs.
