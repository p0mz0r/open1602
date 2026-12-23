# Surplus shutdown in debt (collapse.md candidate 3)

There were two rounds. Round 1 (branch `p0mz0r/surplus-shutdown-2`, code `a70af49b`) gated the rule on
`short_of_gold`. Review held it back because that gate fires in normal early dips, which made every game diverge
from minute 60. Round 2 (branch `p0mz0r/surplus-shutdown-3`, code `c2f8cd9a`) gates it on real debt. Both
branches start from `p0mz0r/industrialist` at `50c1e038`, and Classic computers are unchanged in both.

## Round 2: gated on real debt (commit `c2f8cd9a`, standalone, cherry-picks cleanly onto `origin/main`)

`c2f8cd9a` is a single commit: round 1's code commit with the regate squashed in. It cherry-picks without
conflicts onto `origin/main` (`a2cab4e9`), and there the AI tests (510 run, 0 failed), including the new test and
the arena golden hashes, pass.

- Gate: `engine/sim/src/ai/ai_planner.cpp:838`. It is `broke = lean && !p.pirates`, where `lean` is the existing
  test of `production_switches`: `rivals() && gold < kLeanMoney (−1,000) && net_income < 0`. That is the same
  test that already switches full stores off in debt. There is no new constant. A dip below 2,000 gold
  (`short_of_gold`) is no longer enough.
- The rest of the rule is unchanged from round 1 (see below): one producer per refresh, a 50 t stock, 150 %
  remaining output, and a restart below 25 t or when the remaining output falls under consumption.
- Test: "ai debt: deep in debt, a surplus food producer goes off and on again before the city goes hungry"
  (`tests/unit/test_ai.cpp`). The broke cases now run at −3,000 gold with negative income; the fishers got a
  running cost, so income is negative. New cases at −500 gold and at 1,944 gold with falling income (both
  `short_of_gold`, neither in debt) expect nothing to change. With the round-1 gate restored, exactly those two
  checks fail.
- Frozen build `C:\tmp\surplus-fix3\bin\o1602-tool.exe`, SHA-256
  `df29e06ceaf8fb65e04b2eeb08f3e4a2a280c4ae0dbdbe0e4931203dec375fd7`, built from `c2f8cd9a`. Commands as in
  round 1 with `C:\tmp\surplus-fix3` ([run-3.ps1](../../measurements/surplus-shutdown/run-3.ps1)), two lanes
  at once. All six runs exited 0, reached minute 1,200 and wrote nothing to stderr. The SHA-256 values are in
  [runs-3.md](../../measurements/surplus-shutdown/runs-3.md), and all seats with the first minute below −1,000 are
  in [seats-3.md](../../measurements/surplus-shutdown/seats-3.md).

### First check: divergence only after real debt

| Phase | First base sample of any seat below −1,000 | First differing period | End save |
|---|---|---|---|
| 150 | 570 | 570 | differs |
| 300 | never | none | **identical to the base** (`B894BA61…`) |
| 450 | 750 | 720 | differs |
| 600 | 690 | 690 | differs |
| 900 | 690 | 720 | differs |
| 1050 | 690 | 690 | differs |

The bench prints gold only every 30 minutes, and gold dips between samples. In phase 450 the logged rerun shows
the first fire at 42,431 s (minute 707): seat 0 at −1,089 gold, income −340. The base samples on either side
were 590 at minute 720 and 3,765 at minute 690. Phase 300 is the only game in which no seat ever goes below
−1,000, and its end save matches the base exactly. No game diverges before a seat is in debt.

### Comparison with tables-1200-off.md (n=1 each)

| Phase | Collapses base / fix | Seats ending with gold below 0, base / fix | Residents base / fix |
|---|---|---|---|
| 150 | 1 / 2 | 0 / 0 | 7031 / 6468 |
| 300 | 1 / 1 | 0 / 0 | 6500 / 6500 |
| 450 | 3 / 2 | 2 / 2 | 4684 / 5372 |
| 600 | 0 / 1 | 0 / 0 | 7531 / 7201 |
| 900 | 1 / 0 | 0 / 0 | 6364 / 6743 |
| 1050 | 2 / 2 | 1 / 1 | 5952 / 6113 |
| **Total** | **8 / 8** | **3 / 3** | **38062 / 38397** |

Seats that went below −1,000 in either game (residents / peak, minimum gold, end gold):

| Phase · seat | Base | Fix |
|---|---|---|
| 150 · 7 settler | 1279 / 1535, −6567, 291702 | 1389 / 1418, −9606, 286869 |
| 450 · 0 trader | 881 / 924, −4685, 131208 | 292 / 924, −33799, −33799 (collapse) |
| 450 · 2 conqueror | 198 / 1117, −157271, −157271 (collapse) | 182 / 1117, −132081, −132081 (collapse) |
| 450 · 7 settler | 645 / 1374, −46994, −46994 (collapse) | 1434 / 1434, 97, 1401 (never in debt) |
| 600 · 2 conqueror | 908 / 920, −1507, 1988 | 869 / 917, −2720, 1582 |
| 600 · 3 aggressor | 1714 / 1937, −421, 31948 | 1868 / 1927, −4733, 114047 |
| 600 · 7 settler | 1171 / 1302, −9218, 5276 | 928 / 1326, −12118, 1113 (collapse) |
| 900 · 0 trader | 635 / 982, −5788, 1634 (collapse) | 780 / 982, −5824, 1439 |
| 900 · 7 settler | 777 / 777, −30456, 18976 | 714 / 714, −19605, 21201 |
| 1050 · 2 conqueror | 85 / 970, −379578, −379578 (collapse) | 84 / 970, −302671, −302671 (collapse) |

The other changed collapses come after the divergence in seats that were never in debt: 150 · 1 trader (1381 of
2007) and 450 · 1 aggressor (1233, no longer a collapse). They follow from the changed game, not from the rule
acting on them.

### Where the rule fired, and hunger

The logged reruns (`O1602_AI_LOG=1`, diagnostic only) match the unlogged runs: phase 900 all 200 per-player lines,
and phase 450 the first 120, up to minute 720. Fire lists are in
[diag3-p900-fires.txt](../../measurements/surplus-shutdown/diag3-p900-fires.txt) and
[diag3-p450-m720-fires.txt](../../measurements/surplus-shutdown/diag3-p450-m720-fires.txt).

- Phase 900: 8 switch-offs in the whole game, all for seat 0 in city 10/0 (a colony of 138–144 people), at
  minutes 707, 723–725 and 1008–1009, between −1,220 and −5,859 gold. From minute 665 to 1,175, the "report city"
  lines for 10/0 every 30 minutes show a food stock of 22–71 t and `short 0` in every report, with people at 138–144.
  The one dip, to 46 people at minute 785, came with 37 t of food in store and `short 0`, and the city was back to
  138 at the next report, so it was not hunger. The same period shows 330 "switches full producers off" lines from
  the existing lean rule. The new rule adds little to them.
- Phase 450 (logged to minute 720): 10 switch-offs, all for seat 0 in city 19/0, at minutes 707–717. The last
  report before them (minute 694) showed food 235 made against 57 eaten. The log ends before the next report, so
  it does not show hunger either way.

## Round 2 verdict

The regate does what review asked. A game in which nobody goes into real debt is now bit-identical to the base
(phase 300), and each other game diverges only once a seat is below −1,000. The rule then fires rarely (8 times
in the phase-900 game, 10 in phase 450 by minute 720) and only in one seat's colony. In the one logged game the
city never ran short of food.

There is still no measured benefit. Collapses stay at 8 of 30 seats and seats ending in debt at 3, and residents
are +0.9 %. The seats in debt come out mixed: 900 · 0 and 450 · 7 improve, while 450 · 0 and 600 · 7 get worse.
The deep spirals (450 · 2, 1050 · 2) still end beyond −100,000. As collapse.md expected, cutting surplus food
upkeep does not carry a city whose taxes cannot pay for its other buildings.

An upstream PR could claim: "An improved computer deep in debt (the existing lean test: below −1,000 gold and
falling) switches off a surplus producer of its food chain while the city holds 50 t and still makes half again
what it eats, and switches it back on below 25 t or when supply falls short. Games without real debt are
unchanged (seed 17, phase 300: identical end save). Unit tested. No measurable effect on collapses on one seed."

---

# Round 1: gated on short_of_gold (branch `p0mz0r/surplus-shutdown-2`)

## The change (commit `a70af49b`, standalone, cherry-picks cleanly onto `origin/main`)

- Condition: `engine/sim/src/ai/ai_planner.cpp:837`. `broke = rivals() && !p.pirates && short_of_gold(p)`,
  the same test that makes the strategy call `restructure` (ai_strategy.cpp `short_of_gold`: gold below 0, or
  net income falling with less than 2,000 gold; a war economy allows down to −2,000).
- Rule: `Engine::surplus_off`, `ai_planner.cpp:694`. It applies to a producer that `production_switches`
  otherwise keeps running in debt (`short_of`: the food chain or a good its cities go short of) when its ware
  is one that people use (`demand > 0`). A running producer goes off when the city holds at least
  `kSurplusStock` (50 t) and its other running producers of the ware still make at least `kSurplusKeepPct`
  (150 %) of what the people use. Only one goes off per refresh (`ai_planner.cpp:889`, `955`). An off producer
  stays off while the stock is at least `kSurplusRestart` (25 t) and the others still make at least what is
  used. If either fails, the normal switch rules turn it back on. When the player is no longer broke, the hold
  ends and the normal rules turn it back on too.
- Rates come from each producer's statistics (`production_rate`, split out of `supply`). Only switched-on
  producers count, because an off producer's statistics are frozen. Switching uses the existing
  `ProductionSwitch` path.
- Constants are in `ai_engine.hpp:801–803`, allowlisted as "unmeasured, from the collapse diagnosis".
- Test: `tests/unit/test_ai.cpp`, "ai debt: short of gold, a surplus food producer goes off and on again before
  the city goes hungry". It builds a real Engine, a city of 400 with three fishers making 2.4 times what is
  eaten, and 60 t of food. It checks four cases:
  - Broke: exactly one goes off and stays the only one, and the stock stays above the reserve.
  - The stock falls to the restart level: the fisher stays off. Below it: the fisher goes back on.
  - Supply breaks off (the others make 0): it goes back on while the stock is still full.
  - Not broke (50,000 gold), or Classic: nothing goes off.

  The test fails without the rule. With `broke` forced to false, four checks fail.

## Round 1 mechanism run

Frozen build `C:\tmp\surplus-fix\bin\o1602-tool.exe`, SHA-256
`2ff3aaf1c2e4d9e22ae030db7b74b118e83f638e1b7724c6033c94b3b905dc49`. It was built from `c0f98e6d`, whose engine
and tools are identical to `a70af49b` (the amend changed only the test file). It needs the llvm-mingw `bin` on
PATH (`run.ps1` sets it).

```powershell
powershell -File C:\tmp\surplus-fix\lane.ps1 -Phases "900,150,450"   # two lanes at once
powershell -File C:\tmp\surplus-fix\lane.ps1 -Phases "1050,300,600"
# each run: o1602-tool bench --players 5 --seed 17 --minutes 1200 --period 30 --level 2 --ai open1602
#           --ai-phase PHASE --per-player --industrialists 0 --out STEM.o1602   (O1602_AI_LOG unset)
python -I measurements/surplus-shutdown/compare.py C:\tmp\industrialist-final\runs C:\tmp\surplus-fix\runs 150 300 450 600 900 1050
```

The baseline runs are the `tables-1200-off.md` runs in `C:\tmp\industrialist-final\runs`; the engine is
unchanged between `5951561a` and `50c1e038`. All six runs exited 0, reached minute 1,200 and wrote nothing to
stderr. Per-run SHA-256 values are in [runs.md](../../measurements/surplus-shutdown/runs.md), and all seats
are in [seats.md](../../measurements/surplus-shutdown/seats.md).

### Per phase (seed 17, industrialists off, 1,200 minutes, n=1)

| Phase | Collapses base / fix | Residents base / fix | Seats ending with gold below 0, base / fix | First differing period |
|---|---|---|---|---|
| 150 | 1 / 2 | 7031 / 5466 | 0 / 2 | minute 60 |
| 300 | 1 / 1 | 6500 / 6432 | 0 / 1 | minute 60 |
| 450 | 3 / 3 | 4684 / 4746 | 2 / 3 | minute 60 |
| 600 (no-harm check) | 0 / 1 | 7531 / 6570 | 0 / 1 | minute 60 |
| 900 | 1 / 1 | 6364 / 6659 | 0 / 0 | minute 60 |
| 1050 | 2 / 1 | 5952 / 6642 | 1 / 0 | minute 60 |
| **Total** | **8 / 9** | **38062 / 36515** | **3 / 7** | |

Seats that collapsed in the baseline:

| Phase · seat | Base: residents / peak, minimum gold, end gold | Fix: residents / peak, minimum gold, end gold |
|---|---|---|
| 150 · 2 conqueror | 14 / 310, 175, 9795 | 0 / 782, −6275, −6275 (collapse) |
| 300 · 0 trader | 715 / 1262, 951, 72146 | 2086 / 2147, 39, 137633 |
| 450 · 1 aggressor | 831 / 1230, 339, 122244 | 79 / 926, −199547, −199547 (collapse) |
| 450 · 2 conqueror | 198 / 1117, −157271, −157271 | 2094 / 2116, 598, 524628 |
| 450 · 7 settler | 645 / 1374, −46994, −46994 | 382 / 1715, −275140, −275140 (collapse) |
| 900 · 0 trader | 635 / 982, −5788, 1634 | 1772 / 2280, 1037, 586819 |
| 1050 · 2 conqueror | 85 / 970, −379578, −379578 | 1520 / 2055, 698, 103182 |
| 1050 · 3 aggressor | 0 / 612, −258, 61 | 2126 / 2440, −34, 119262 |

New collapses with the fix: 150 · 0 trader (0 residents, −7240), 300 · 2 conqueror (0, −291), 450 · 0 trader
(55, −177682), 600 · 2 conqueror (146, −64459), 900 · 2 conqueror (0, 925), 1050 · 0 trader (0, 143701).

Food ratio and hunger: the unlogged bench prints neither food stock nor food production. The only hunger
proxy in the bench output is the number of 30-minute periods in which some class of the seat was below full
content (column in seats.md). Because the games diverge, that count cannot be compared seat by seat. These runs
do not measure food ratio or hunger. By construction, the rule never leaves the remaining output below what is
eaten and restarts below 25 t, so only ships taking food away can lower the stock while a producer is off. That
is shown in the unit test, not in these games.

### Why every game diverges at minute 60

The phase-600 game, where nobody went below 0 gold in the baseline, also diverges at minute 60, the same as
the others. A logged 120-minute rerun of phase 900 (`O1602_AI_LOG=1`, diagnostic only, fires listed in
[diag-p900-m120-fires.txt](../../measurements/surplus-shutdown/diag-p900-m120-fires.txt)) shows the first fire
at 3111 s: player 2, city 12/0, gold 1944, income −8. `short_of_gold` also counts "under 2,000 gold and net
income falling". That condition is true for short stretches while a young city is building, and a well-stocked
city then switches one surplus producer off. That single switch changes the rest of the game, so the n=1
per-seat comparison after minute 60 compares different games. It does not compare the same spiral with and
without the rule.

## Round 1 verdict

There is no evidence that the change helps. Collapses went from 8 to 9 and seats ending in debt from 3 to 7,
with every game diverging at minute 60. Because of that chaos, the per-seat result is noise, not a measured
harm. The deep spirals that remain with the fix (450 · 0, 1 and 7 ending at −177k to −275k) show that cutting
surplus food upkeep does not stop a spiral whose taxes cannot carry the city's other buildings, as collapse.md
already suspected ("addresses persistence, not the initial attack").

The unit test shows the rule is safe: one producer at a time, a 50 t reserve, a 25 t restart, and a restart as
soon as the remaining supply falls under consumption. The mechanism run does not show any benefit.

## What a round-1 PR could have claimed

Only this: "An improved computer short of gold switches off a surplus producer of its food chain while its
city holds 50 t and still makes half again what it eats, and switches it back on before the stock falls below
25 t or when supply falls short. Tested in unit tests. Measured on one seed (6 games, 1,200 minutes): no change
in collapses (8 → 9), within noise." It could not claim fewer collapses or a smaller deficit.

## Open after round 1 (the first point is round 2)

- Gate on the deeper existing test `lean` (gold < −1,000 and income falling, as `production_switches` already
  uses for full stores) instead of `short_of_gold`. That keeps the rule out of early-game dips, so games diverge
  only once a seat is really in debt, and a paired comparison would then show the mechanism. This needs a rerun
  of the same 6 games.
- A logged rerun of one spiral (450 · 7 or 450 · 1 of the fix) to read how often the rule fires there and what
  it saves per minute (log mode is about 5 times slower).
- More seeds before any claim about collapses.
