# Supply colonies of a rich seat (slice C item 4)

24 December 2026, branch `p0mz0r/rich-colony`, code `834413e0`, base `b1a6fea2`.

**Verdict.** Safe, but the goal is only partly met. No worse in collapses or residents over 32 games. In
one of the two Industrialist pairs the first crop colony comes 193 minutes earlier. Over the 16 long
games the Industrialist's second city does not come earlier. Merging is justified as a fix of a stall,
not as a measured gain.

## Cause: wood, not the valuation

`refused: not positive` decides nothing. `patience` is called only for two log lines
(`log_colony_rates`, `ai_settle.cpp`, and `ai_core.cpp:419`). `colony_plan` chooses by `colony_rank` and
the budget. The logged value is negative because it counts gold only: seed 18 at minute 408, cocoa,
−4,025 against a cost of 3,500, with nothing for the merchants the cocoa allows. The code comment there
already says so. Changing the valuation would have changed only the log.

In pair 18/0 the plan for cocoa (crop 51) stood from minute 257, with the gold for it. `want_colony` calls
the ship only once the home holds the whole load, 20 t each of wood, tools and bricks (or food).

* The home held 0 to 1 t of wood in nearly every sample from minute 261 to 571. Tools and bricks were there.
* It made 5 to 10 t of wood in ten minutes, and its workshops (the smelter) burned about as much.
* It had lost all but one woodcutter. `need_houses` orders more only when a house waits for wood, and
  the city built no houses then.
* On the base build with extra logging, `cargo not ready` was the refusal 114,316 times, `no colony`
  18,980 and `no ship` 2,088.

## Change

* `ai_settle.cpp:2487` (`want_colony`): while the planned crop's good is one the home needs now or in its next
  class, and the home holds less wood than the load, it orders one more woodcutter.
* `ai_planner.cpp:3265` (`another_woodcutter`): the rule `need_houses` had, moved out: one for every four
  houses, at most four. No new constant.
* `ai_budget.cpp:317` (`home_wants_crop`): demand with the next class's (`demand_ahead`) above own supply.

**Shared by all Improved computers.** Every character's crop colony passes through `want_colony`, and the
Settler twin of 18/0 stalled the same way. Classic computers and pirates are excluded. A seat whose
budget does not carry the colony has no plan and orders nothing. The decisions in force stay: no land goal
is added, and no colony is planned that was not planned before.

Test: "ai colony plan: a home short of the load's wood orders a woodcutter for a colony whose crop it wants"
(`test_ai_landing.cpp`). It covers a rich seat, a poor one, a crop nobody uses and a stocked home. Without the
rule it fails.

**Tried and dropped:** also bidding the full price for the load's wood. In 17/0 the workshops burned each small
delivery and no colony came by minute 600 (581 without the bid).

## Pairs, 600 minutes, logged

Seat 3; base and candidate both carry extra log lines only. Shortage: ten-minute city samples
with demand not fully met. [pairs.csv](../../measurements/rich-colony/pairs.csv) has the rest.

| Pair | Build | First crop colony | Largest city: residents, pioneers to aristocrats | Gold | Spices / cocoa short | `not positive` lines |
|---|---|---|---|---|---|---|
| 18/0 Industrialist | base | 486 | 518: 8/14/480/16/0 | 31829 | 36 / 15 | 152 |
| 18/0 Industrialist | candidate | 293 | 857: 0/47/210/600/0 | 16288 | 31 / 14 | 87 |
| 18/0 Settler | base | none | 505: 10/30/465/0/0 | 51795 | 32 / 12 | 21 |
| 18/0 Settler | candidate | 358 | 914: 2/42/120/750/0 | 5475 | 29 / 20 | 95 |
| 17/0 Industrialist | base | none | 534: 6/18/510/0/0 | 15308 | 16 / 15 | 78 |
| 17/0 Industrialist | candidate | 581 | 638: 2/6/630/0/0 | 53384 | 15 / 15 | 460 |
| 17/0 Settler | base | 317 | 640: 0/60/405/175/0 | 6016 | 17 / 10 | 192 |
| 17/0 Settler | candidate | 321 | 854: 0/7/255/592/0 | 37428 | 19 / 27 | 395 |

* The largest city is bigger with the candidate in all four, but each is a single game. In 17/0 the base
  Industrialist lost its only home at 374 and the candidate did not. The games had diverged before the rule
  first fired for seat 3, so that is chance.
* Shortages of spices and cocoa did not fall.
* **17/0 is not solved.** The plan came only at 431, the crowded island has no site left for woodcutters
  that last, and the seat sat on up to 66,000 gold with no wood until 581.

## Final, 1,200 minutes, seeds 17 and 18

32 games, all exit 0, minute 1,200, empty stderr. Base: `C:\tmp\debt-recovery\cand\runs` (`f67c01fd`, no engine
change to `b1a6fea2`). Cells: base → candidate (paired difference ± standard error).

| Arm, seed | Games | Residents | Gold | Collapses | In debt | Cities |
|---|---|---|---|---|---|---|
| on, 17 | 8 | 6608 → 6522 (-86 ± 507) | 1107338 → 1089685 (-17653 ± 259378) | 0.62 → 0.88 (+0.25 ± 0.45) | 0.50 → 0.62 (+0.12 ± 0.44) | 15.38 → 16.25 (+0.88 ± 0.55) |
| on, 18 | 8 | 6478 → 7162 (+684 ± 722) | 685713 → 1055592 (+369879 ± 275767) | 1.12 → 1.12 (+0.00 ± 0.42) | 1.12 → 1.12 (+0.00 ± 0.46) | 19.00 → 18.38 (-0.62 ± 1.39) |
| on, 17+18 | 16 | 6543 → 6842 (+299 ± 437) | 896526 → 1072639 (+176113 ± 189593) | 0.88 → 1.00 (+0.12 ± 0.30) | 0.81 → 0.88 (+0.06 ± 0.31) | 17.19 → 17.31 (+0.12 ± 0.75) |
| off, 17 | 8 | 6466 → 6499 (+33 ± 491) | 959226 → 996329 (+37102 ± 269151) | 0.88 → 0.75 (-0.12 ± 0.35) | 0.38 → 0.50 (+0.12 ± 0.30) | 16.00 → 16.00 (+0.00 ± 0.65) |
| off, 18 | 8 | 6803 → 7180 (+377 ± 465) | 781224 → 978574 (+197350 ± 154735) | 1.25 → 1.12 (-0.12 ± 0.30) | 0.62 → 0.75 (+0.12 ± 0.23) | 18.12 → 18.25 (+0.12 ± 0.35) |
| off, 17+18 | 16 | 6634 → 6839 (+205 ± 330) | 870225 → 987452 (+117226 ± 151387) | 1.06 → 0.94 (-0.12 ± 0.22) | 0.50 → 0.62 (+0.12 ± 0.18) | 17.06 → 17.12 (+0.06 ± 0.36) |
| both, pooled | 32 | 6589 → 6841 (+252 ± 270) | 883375 → 1030045 (+146670 ± 119453) | 0.97 → 0.97 (+0.00 ± 0.19) | 0.66 → 0.75 (+0.09 ± 0.18) | 17.12 → 17.22 (+0.09 ± 0.41) |

Industrialist by seed, then the other characters pooled ([all rows](../../measurements/rich-colony/tables.md)):

| Arm, character, seed | Games | Residents | Gold | Collapses | In debt | Cities |
|---|---|---|---|---|---|---|
| on, industrialist, 17 | 8 | 1153 → 897 (-256 ± 370) | 199930 → 123234 (-76696 ± 79556) | 0.12 → 0.25 (+0.12 ± 0.23) | 0.12 → 0.25 (+0.12 ± 0.23) | 3.25 → 2.62 (-0.62 ± 0.75) |
| on, industrialist, 18 | 8 | 931 → 980 (+49 ± 291) | 122014 → 194249 (+72235 ± 85557) | 0.38 → 0.38 (+0.00 ± 0.19) | 0.50 → 0.38 (-0.12 ± 0.12) | 2.62 → 2.75 (+0.12 ± 0.79) |
| on, industrialist, 17+18 | 16 | 1042 → 938 (-104 ± 231) | 160972 → 158741 (-2230 ± 59619) | 0.25 → 0.31 (+0.06 ± 0.14) | 0.31 → 0.31 (+0.00 ± 0.13) | 2.94 → 2.69 (-0.25 ± 0.54) |
| on, aggressor, 17+18 | 16 | 1492 → 1334 (-158 ± 319) | 176944 → 162482 (-14462 ± 76259) | 0.25 → 0.44 (+0.19 ± 0.16) | 0.25 → 0.31 (+0.06 ± 0.14) | 3.38 → 3.06 (-0.31 ± 0.56) |
| on, conqueror, 17+18 | 16 | 1806 → 1865 (+58 ± 275) | 226244 → 319975 (+93731 ± 78274) | 0.06 → 0.12 (+0.06 ± 0.11) | 0.06 → 0.12 (+0.06 ± 0.11) | 3.81 → 3.94 (+0.12 ± 0.36) |
| on, settler, 17+18 | 16 | 1077 → 1515 (+438 ± 220) | 122028 → 192965 (+70937 ± 62231) | 0.25 → 0.12 (-0.12 ± 0.15) | 0.12 → 0.06 (-0.06 ± 0.11) | 3.12 → 3.69 (+0.56 ± 0.45) |
| on, trader, 17+18 | 16 | 1126 → 1190 (+64 ± 123) | 210339 → 238475 (+28137 ± 51628) | 0.06 → 0.00 (-0.06 ± 0.06) | 0.06 → 0.06 (+0.00 ± 0.09) | 3.94 → 3.94 (+0.00 ± 0.39) |
| off, aggressor, 17+18 | 16 | 2095 → 2096 (+1 ± 455) | 241610 → 230764 (-10847 ± 74975) | 0.44 → 0.44 (+0.00 ± 0.18) | 0.12 → 0.31 (+0.19 ± 0.16) | 5.19 → 5.00 (-0.19 ± 0.82) |
| off, conqueror, 17+18 | 16 | 1395 → 1578 (+183 ± 212) | 134893 → 205883 (+70989 ± 54735) | 0.19 → 0.06 (-0.12 ± 0.09) | 0.12 → 0.00 (-0.12 ± 0.09) | 4.06 → 4.06 (+0.00 ± 0.34) |
| off, settler, 17+18 | 16 | 1810 → 1823 (+13 ± 270) | 291500 → 369330 (+77830 ± 76846) | 0.06 → 0.12 (+0.06 ± 0.11) | 0.06 → 0.00 (-0.06 ± 0.06) | 4.88 → 4.56 (-0.31 ± 0.57) |
| off, trader, 17+18 | 16 | 1335 → 1343 (+7 ± 353) | 202222 → 181475 (-20747 ± 111462) | 0.38 → 0.31 (-0.06 ± 0.19) | 0.19 → 0.31 (+0.12 ± 0.15) | 2.94 → 3.50 (+0.56 ± 0.75) |

* **Safety passes.** Pooled residents +252 ± 270, collapses unchanged. No difference in collapses or residents
  is worse by two standard errors, in either arm or for any character pooled.
* **The Industrialist does not gain.** Residents −104 ± 231, within noise. Its first 30-minute sample with a second city is earlier
  in 4 games, later in 5 and the same in 7, counting a game without one as latest
  ([first-colony.csv](../../measurements/rich-colony/first-colony.csv)). That measure counts any second city,
  as unlogged games do not name the crop.
* The on-arm Settler's +438 ± 220 is one of nine character rows and no evidence by itself.

## Left open

1. Hold wood back from the smelter while a colony waits for its load. This is what still blocks 17/0.
2. On the base build a loaded ship at minute 478 lost its settlement without a log line; another ship founded the colony at 486.
3. The verdict in `log_colony_rates` reads like a decision and misled the slice C list; its wording should say it is only logged.

## Commands and checks

```powershell
python -I measurements/rich-colony/run_pairs.py      # pairs, one at a time (diag = base, candiag = candidate)
python -I C:\tmp\rich-colony\wait-final.py 17        # waits for an idle machine, then queue.py; again with 18
python -I measurements/industrialist-final/summarize.py C:\tmp\rich-colony\cand\runs measurements/rich-colony/seats-1200-cand.csv
python -I measurements/rich-colony/compare_seeds.py measurements/rich-colony/seats-1200-base.csv measurements/rich-colony/seats-1200-cand.csv
python -I measurements/rich-colony/pairs.py C:/tmp/rich-colony/pairs measurements/rich-colony/pairs.csv
```

`cand` SHA-256 `88fda2f4f0a4dc9588342a6024e1979161a6f569550fe939c417478203f226ce`. Pairs: base with logging
`d2f039a1…`, candidate with logging `e5b3ba93…`, bid variant `f352035e…`.

Warnings-as-errors build clean; full suite 2,219 run, the 8 known failures; clang-format 18 clean; clang-tidy 18
only two findings that were there before (`world.hpp:595`, `ai_settle.cpp:1780`); both AI checks exit 0.
