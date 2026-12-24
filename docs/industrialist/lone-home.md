# A lone home city (slice C item 2)

The first part measures the full guard, archived on `p0mz0r/lone-home` (its code lines are that
branch's). [Woodcutter only](#woodcutter-only) is the smaller follow-up.

24 December 2026, `p0mz0r/lone-home` from `b1a6fea2`. Improved computers only.
**Verdict: fails the rule; do not merge as it stands.** Collapses and residents are not worse by more
than two standard errors, but the long games do not lose fewer homes (17 seats lost everything
before, 20 after), and more seats end in debt. The cause is confirmed and the fixed-seat pairs improve.

## Cause

**Not the army budget: the stage order waiting for wood.** In both lost Industrialist homes
the first recruit passed `may_add_unit` as soon as a castle and a swordsmith stood (17/0: next upkeep
8 against a budget of 149). They stood too late. `need_market` returns true while a city with a
woodcutter cannot pay for its next market, so the order stops there on every visit, before `castle()`.
Wood stayed at 0 to 5 t because the smelter burned what the woodcutters made. City 13/0 of 17/0
planned nothing from minute 295 to 349 while its gold rose from 2,742 to 17,309; bought and shipped
wood arrived at 349, the castle and smith followed within seconds, and the war was declared at 352.
In 17/300 the castle came at 277 and the smith at 301, with the war declared at 298. No tower was
possible: it costs 2 t of cannons, and no foundry stood (it unlocks at 400 citizens). The Settler of
17/300 stood still the same way, up to 76,875 gold, so the cause is shared. The rule that gives a city
short of wood another woodcutter sits in `need_houses`, behind the market.

## Change

* `ai_planner.cpp:2696` (`guard_lone_home`), called at `:1544` before the colonies and the order: a home that is
  the only inhabited city orders castle, smelter (with ore in store), swordsmith, cannon foundry and
  one tower. Each keeps `ai_castle_reserve` (2,000) after its price and needs an income that carries its
  upkeep, the terms of `need_castle`'s early castle. Soldiers stay under `recruit`'s own budget, so
  the debt rule disbands nothing it would have allowed.
* `ai_planner.cpp:3303` (`add_woodcutter`): the woodcutter rule taken out of `need_houses`, unchanged,
  and also used where one of these waits for wood.
* `ai_logistics.cpp:195` (`cannons_kept`): a lone home without a tower keeps the 2 t of cannons after
  its search on the coast is spent, for the tower `recruit` builds beside a market. It changed
  nothing in the pairs: all six games ended with the same figures with and without it.
* No new constant. Tests in `tests/unit/test_ai.cpp`: the growing-home castle test (rich lone home, poor one, one
  with a second inhabited city, one without wood) and the arming test (tower search spent). The castle,
  tower and woodcutter checks were run with the guard switched off and fail; the arming case was not
  run against the old engine.

## Fixed-seat pairs, 600 minutes, logged, seat 3

Base / candidate. Events: [pairs.csv](../../measurements/lone-home/pairs.csv).

| | 17/0 Ind. | 17/0 Settler | 17/300 Ind. | 17/300 Settler | 18/0 Ind. | 18/0 Settler |
|---|---|---|---|---|---|---|
| Home razed | 374 / – | – / about 310 | 315 / – | 571 / – | – / – | – / – |
| End residents | 534 / 1479 | 1209 / 6 | 715 / 1359 | 0 / 1338 | 710 / 789 | 595 / 899 |
| End gold | 15308 / 32659 | 31384 / -221 | 2997 / 3987 | 76683 / 1494 | 24002 / 73 | 12102 / 4924 |
| End cities | 1 / 4 | 4 / 1 | 2 / 4 | 0 / 3 | 2 / 4 | 3 / 4 |
| End soldiers | 0 / 24 | 42 / 0 | 17 / 18 | 0 / 40 | 20 / 9 | 14 / 10 |
| First castle | 349 / 306 | 347 / – | 277 / 387 | 535 / 262 | 259 / 241 | 282 / 277 |
| First recruit | 349 / 307 | 355 / – | 301 / 407 | 537 / 262 | 259 / 244 | 282 / 278 |
| First foundry | 565 / 358 | 454 / – | 571 / 393 | – / 358 | 249 / 249 | 508 / 377 |
| First tower ordered | – / 430 | 466 / – | – / 396 | – / 419 | 251 / 258 | – / 403 |

* Five of six homes hold, against three. The lost one had 471 gold when four soldiers landed at 301,
  so the rule left it alone, as intended.
* Towers are orders, not standing towers: the log does not count those. At the last landing on
  17/300 Settler (554) none stood on the attacked island.
* A first version without the woodcutter held 17/0 but still lost 17/300 Industrialist: seven
  soldiers fell to three landings of four.
* Every computer plays the new rule, so the games part early; 17/300 Industrialist was not attacked.

## Final set: seeds 17 and 18, 1,200 minutes, both arms (32 games a build)

Residents and gold are per game (five seats). Differences are candidate minus base, paired by seed,
phase and arm, mean ± standard error. "Lost all": no inhabitants at some 30-minute sample after
a peak of 100 or more. The unlogged games do not record razed homes, so this misses one refounded
between two samples.

### Seed 17

| Arm, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| off, base | 40 | 6466 | 959226 | 7 | 2 | 3 | 1 | -286500 |
| off, candidate | 40 | 6635 | 935629 | 9 | 3 | 4 | 2 | -345602 |
| on, base | 40 | 6608 | 1107338 | 5 | 3 | 4 | 2 | -248523 |
| on, candidate | 40 | 6552 | 1233032 | 5 | 2 | 4 | 3 | -157885 |

| Arm | residents | gold | collapse | lost all |
|---|---|---|---|---|
| off | +169.12 ± 270.60 | -23,597.12 ± 124,363.62 | +0.25 ± 0.25 | +0.12 ± 0.23 |
| on | -56.12 ± 296.37 | +125,694.25 ± 127,059.64 | +0.00 ± 0.38 | -0.12 ± 0.23 |
| both | +56.50 ± 196.02 | +51,048.56 ± 88,018.41 | +0.12 ± 0.22 | +0.00 ± 0.16 |

### Seed 18

| Arm, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| off, base | 40 | 6803 | 781224 | 10 | 7 | 5 | 3 | -274573 |
| off, candidate | 40 | 5627 | 625835 | 14 | 8 | 13 | 6 | -286288 |
| on, base | 40 | 6478 | 685713 | 9 | 5 | 9 | 2 | -231196 |
| on, candidate | 40 | 6248 | 686238 | 11 | 7 | 9 | 4 | -201143 |

| Arm | residents | gold | collapse | lost all |
|---|---|---|---|---|
| off | -1,176.00 ± 675.24 | -155,389.25 ± 226,595.50 | +0.50 ± 0.33 | +0.12 ± 0.35 |
| on | -230.25 ± 691.10 | +525.50 ± 188,253.41 | +0.25 ± 0.45 | +0.25 ± 0.37 |
| both | -703.12 ± 482.43 | -77,431.88 ± 143,718.33 | +0.38 ± 0.27 | +0.19 ± 0.25 |

### Seed 17 and 18

| Arm, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| off, base | 80 | 6634 | 870225 | 17 | 9 | 8 | 4 | -286500 |
| off, candidate | 80 | 6131 | 780732 | 23 | 11 | 17 | 8 | -345602 |
| on, base | 80 | 6543 | 896526 | 14 | 8 | 13 | 4 | -248523 |
| on, candidate | 80 | 6400 | 959635 | 16 | 9 | 13 | 7 | -201143 |

| Arm | residents | gold | collapse | lost all |
|---|---|---|---|---|
| off | -503.44 ± 391.96 | -89,493.19 ± 126,011.56 | +0.38 ± 0.20 | +0.12 ± 0.20 |
| on | -143.19 ± 363.93 | +63,109.88 ± 110,893.06 | +0.12 ± 0.29 | +0.06 ± 0.21 |
| both | -323.31 ± 265.06 | -13,191.66 ± 83,693.62 | +0.25 ± 0.17 | +0.09 ± 0.14 |

### By character, off arm, both seeds (per seat)

| Character, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| aggressor, base | 23 | 1457 | 168077 | 7 | 3 | 2 | 2 | -235193 |
| aggressor, candidate | 23 | 1257 | 81697 | 9 | 2 | 8 | 7 | -345602 |
| conqueror, base | 17 | 1313 | 126958 | 3 | 0 | 2 | 2 | -286500 |
| conqueror, candidate | 17 | 1142 | 130905 | 6 | 4 | 3 | 1 | -125760 |
| settler, base | 21 | 1379 | 222095 | 1 | 1 | 1 | 0 | -6695 |
| settler, candidate | 21 | 1318 | 234033 | 1 | 1 | 2 | 0 | -2192 |
| trader, base | 19 | 1124 | 170292 | 6 | 5 | 3 | 0 | -3811 |
| trader, candidate | 19 | 1164 | 182768 | 7 | 4 | 4 | 0 | -2654 |

### By character, on arm, both seeds (per seat)

| Character, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| aggressor, base | 16 | 1492 | 176944 | 4 | 1 | 4 | 2 | -231196 |
| aggressor, candidate | 16 | 1273 | 176554 | 4 | 2 | 3 | 3 | -201143 |
| conqueror, base | 16 | 1806 | 226244 | 1 | 1 | 1 | 0 | -3607 |
| conqueror, candidate | 16 | 1719 | 269324 | 2 | 1 | 1 | 1 | -87465 |
| industrialist, base | 16 | 1042 | 160972 | 4 | 3 | 5 | 0 | -23337 |
| industrialist, candidate | 16 | 953 | 159521 | 6 | 3 | 5 | 2 | -157885 |
| settler, base | 16 | 1077 | 122028 | 4 | 2 | 2 | 2 | -248523 |
| settler, candidate | 16 | 1357 | 149862 | 3 | 2 | 3 | 1 | -69662 |
| trader, base | 16 | 1126 | 210339 | 1 | 1 | 1 | 0 | -265 |
| trader, candidate | 16 | 1098 | 204374 | 1 | 1 | 1 | 0 | -14 |

## Reading

* Pooled over both arms: residents -323 ± 265, collapses +0.25 ± 0.17 a game, seats that lost all
  17 to 20. Off arm collapses, +0.38 ± 0.20, are just inside two standard errors.
* The loss is in seed 18; seed 17 is level. Seats in debt at the end go from 21 to 30, below -50,000
  from 8 to 15. The largest shift is the aggressor of the off arm (below -50,000: 2 to 7).
* Why was not traced: the long games are unlogged. A possible reason, untested, is that a freed
  home spends its savings on growth and further towns, as the pairs' lower end gold shows, and meets
  trouble without them. The other computers get the same rule and arm earlier too.
* Next: log one seed 18 off-arm game where the aggressor falls into debt. Leaving the
  aggressor out (it has its own early castle) is the obvious variant, but it needs its own 32 games.

## Commands and checks

```powershell
python -I measurements/lone-home/pairs.py pairs3
python -I measurements/lone-home/queue.py 17,18 cand
python -I measurements/industrialist-final/summarize.py C:\tmp\lone-home\cand\runs measurements/lone-home/seats-1200-cand.csv
python -I measurements/lone-home/pooled.py measurements/lone-home/seats-1200-base.csv measurements/lone-home/seats-1200-cand.csv C:\tmp\debt-recovery\cand\runs C:\tmp\lone-home\cand\runs
```

`pooled.py` replaces `compare.py`, which would add the two seeds' phases together. Candidate
`o1602-tool.exe` SHA-256 `8623bc52…8d5978`; the base is the merged debt recovery build. All 32 games exited 0.
The pairs ran six at a time, the final set three.

Warnings-as-errors build clean; full suite 2,218 run, the 8 known failures; clang-format 18 clean;
clang-tidy 18 no finding in the changed engine files; both AI checks exit 0.

## Woodcutter only

24 December 2026, `p0mz0r/lone-home-wood`, code `dc66708c`, on `57180cfe`. Improved computers only, every character.
**Verdict: passes the rule, without a measured gain; I would not merge it on this set.** Pooled, collapses
and residents are not worse by more than two standard errors and 14 seats lost everything against 16,
a difference within the noise. More seats end in debt (24 to 30; below -50,000: 11 to 18), and seed 18
alone loses more residents than two standard errors allow.

### Change

One hook in `need_market` (`ai_planner.cpp`): where the stage order stops at the next market and only
wood is short (gold and tools are there), the city orders another woodcutter through
`another_woodcutter`, up to the houses' cap (one for every four houses, at most four). The order still
waits. No military package, no cannon rule, no new constant.

Test: "a city whose next market waits for wood gets a woodcutter, the original's only waits" in
`tests/unit/test_ai.cpp`: ordered when stalled; not with the wood in store, at the cap, with tools or
gold short too, without a first woodcutter, or for the original's computers. It fails with the hook
switched off.

### Fixed-seat pairs, 600 minutes, logged, seat 3

Base / woodcutter only. Both sides are from **before the rebase** (the candidate is the same hook on
`b1a6fea2`), so this shows the mechanism, not the merged state. Events:
[pairs-wood.csv](../../measurements/lone-home/pairs-wood.csv).

| | 17/0 Ind. | 17/0 Settler | 17/300 Ind. | 17/300 Settler | 18/0 Ind. | 18/0 Settler |
|---|---|---|---|---|---|---|
| Home razed | 374 / – | – / – | 315 / – | 571 / – | – / – | – / – |
| End residents | 534 / 1094 | 1209 / 1498 | 715 / 1403 | 0 / 799 | 710 / 837 | 595 / 870 |
| End gold | 15308 / 16012 | 31384 / 35611 | 2997 / 19083 | 76683 / 3532 | 24002 / 2373 | 12102 / 872 |
| End cities | 1 / 3 | 4 / 4 | 2 / 3 | 0 / 3 | 2 / 3 | 3 / 4 |
| End soldiers | 0 / 19 | 42 / 18 | 17 / 41 | 0 / 9 | 20 / 8 | 14 / 9 |
| First castle | 349 / 355 | 347 / 377 | 277 / 253 | 535 / 308 | 259 / 282 | 282 / 310 |
| First recruit | 349 / 356 | 355 / 378 | 301 / 260 | 537 / 308 | 259 / 283 | 282 / 310 |
| First foundry | 565 / 416 | 454 / 289 | 571 / 321 | – / 296 | 249 / 304 | 508 / 271 |
| First tower ordered | – / 426 | 466 / 323 | – / 402 | – / 311 | 251 / 319 | – / 397 |

* All six homes hold, against three on the base and five with the full guard. All six end with more residents.
* The castle does not come earlier in general: later in four games, earlier in two. The foundry comes
  earlier in five. Part of the gain is that the games part early, so the attacks differ.
* The hook works from the first minutes, not only in a rich stalled home: seat 3's first woodcutter by
  it is ordered at minute 10 to 17, its third or fourth. It is a change of the opening for every computer.

### Final set: seeds 17 and 18, 1,200 minutes, both arms (32 games a build)

Base: the merged rich-colony build (`C:\tmp\rich-colony\cand\runs`). Candidate: rebuilt after the
rebase. Columns as above; its base differs from the first part's, so the two candidates are not compared directly.

#### Seed 17

| Arm, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| off, base | 40 | 6499 | 996329 | 6 | 3 | 4 | 3 | -210501 |
| off, candidate | 40 | 6896 | 1185966 | 6 | 3 | 4 | 3 | -321721 |
| on, base | 40 | 6522 | 1089685 | 7 | 3 | 5 | 3 | -480796 |
| on, candidate | 40 | 6411 | 752425 | 9 | 3 | 8 | 3 | -104784 |

| Arm | residents | gold | collapse | lost all |
|---|---|---|---|---|
| off | +396.75 ± 488.44 | +189,637.75 ± 202,099.45 | +0.00 ± 0.46 | +0.00 ± 0.38 |
| on | -110.75 ± 329.38 | -337,259.88 ± 273,612.85 | +0.25 ± 0.37 | +0.00 ± 0.19 |
| both | +143.00 ± 292.02 | -73,811.06 ± 177,835.86 | +0.12 ± 0.29 | +0.00 ± 0.20 |

#### Seed 18

| Arm, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| off, base | 40 | 7180 | 978574 | 9 | 4 | 6 | 2 | -159533 |
| off, candidate | 40 | 6724 | 712753 | 9 | 5 | 7 | 4 | -425471 |
| on, base | 40 | 7162 | 1055592 | 9 | 6 | 9 | 3 | -407425 |
| on, candidate | 40 | 5932 | 878754 | 11 | 3 | 11 | 8 | -466135 |

| Arm | residents | gold | collapse | lost all |
|---|---|---|---|---|
| off | -455.25 ± 544.22 | -265,821.25 ± 150,208.97 | +0.00 ± 0.42 | +0.12 ± 0.40 |
| on | -1,230.38 ± 596.89 | -176,837.88 ± 248,512.53 | +0.25 ± 0.31 | -0.38 ± 0.32 |
| both | -842.81 ± 402.81 | -221,329.56 ± 140,737.05 | +0.12 ± 0.26 | -0.12 ± 0.26 |

#### Seed 17 and 18

| Arm, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| off, base | 80 | 6839 | 987452 | 15 | 7 | 10 | 5 | -210501 |
| off, candidate | 80 | 6810 | 949360 | 15 | 8 | 11 | 7 | -425471 |
| on, base | 80 | 6842 | 1072639 | 16 | 9 | 14 | 6 | -480796 |
| on, candidate | 80 | 6172 | 815590 | 20 | 6 | 19 | 11 | -466135 |

| Arm | residents | gold | collapse | lost all |
|---|---|---|---|---|
| off | -29.25 ± 369.96 | -38,091.75 ± 135,101.19 | +0.00 ± 0.30 | +0.06 ± 0.27 |
| on | -670.56 ± 359.64 | -257,048.88 ± 179,742.86 | +0.25 ± 0.23 | -0.19 ± 0.19 |
| both | -349.91 ± 260.24 | -147,570.31 ± 112,333.64 | +0.12 ± 0.19 | -0.06 ± 0.16 |

#### By character, off arm, both seeds (per seat)

| Character, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| aggressor, base | 23 | 1458 | 160531 | 7 | 2 | 5 | 3 | -210501 |
| aggressor, candidate | 22 | 1860 | 196350 | 2 | 1 | 2 | 2 | -285353 |
| conqueror, base | 17 | 1485 | 193772 | 1 | 1 | 0 | 0 | 1067 |
| conqueror, candidate | 18 | 978 | 75259 | 7 | 4 | 5 | 3 | -425471 |
| settler, base | 21 | 1389 | 281394 | 2 | 1 | 0 | 0 | 2462 |
| settler, candidate | 21 | 1383 | 265157 | 1 | 0 | 1 | 1 | -295360 |
| trader, base | 19 | 1131 | 152821 | 5 | 3 | 5 | 2 | -104041 |
| trader, candidate | 19 | 1126 | 207742 | 5 | 3 | 3 | 1 | -321721 |

#### By character, on arm, both seeds (per seat)

| Character, build | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|---|
| aggressor, base | 16 | 1334 | 162482 | 7 | 3 | 5 | 3 | -480796 |
| aggressor, candidate | 16 | 1337 | 185890 | 5 | 1 | 5 | 4 | -239111 |
| conqueror, base | 16 | 1865 | 319975 | 2 | 1 | 2 | 1 | -71670 |
| conqueror, candidate | 16 | 1379 | 71457 | 4 | 1 | 4 | 2 | -466135 |
| industrialist, base | 16 | 938 | 158741 | 5 | 5 | 5 | 1 | -124157 |
| industrialist, candidate | 16 | 1277 | 159282 | 3 | 0 | 3 | 2 | -72479 |
| settler, base | 16 | 1515 | 192965 | 2 | 0 | 1 | 1 | -118958 |
| settler, candidate | 16 | 1199 | 195770 | 4 | 0 | 4 | 3 | -104784 |
| trader, base | 16 | 1190 | 238475 | 0 | 0 | 1 | 0 | -1204 |
| trader, candidate | 16 | 979 | 203190 | 4 | 4 | 3 | 0 | -22151 |

### Reading

* Pooled over both arms: residents -350 ± 260, collapses +0.12 ± 0.19 and gold -147,570 ± 112,334 a game.
* On arm residents, -671 ± 360, are just inside two standard errors. Seed 18 alone is outside them:
  -843 ± 403 over both arms, -1,230 ± 597 on the on arm. Seed 17 is level.
* The Industrialist does better (seats that lost everything 5 to 0, residents 938 to 1,277 a seat). The
  Conqueror does worse on both arms (collapses 3 to 11 of 33 and 34 seats), the on-arm Trader too (lost
  everything 0 to 4). With 16 to 23 seats a cell these may be chance.
* As with the full guard, more seats end in debt. Two changes that free the same stall point the same
  way, but the unlogged games do not show why.
* Next, if wanted: hold the hook back until the city is rich (the stall that cost homes had thousands
  of gold banked), so the opening stays as it is. Not tried; it needs its own 32 games.

### Commands and checks

```powershell
python -I measurements/lone-home/pairs.py
python -I measurements/lone-home/mech.py
python -I measurements/lone-home/queue.py 17,18 final
python -I measurements/industrialist-final/summarize.py C:\tmp\lone-home-wood\final\runs measurements/lone-home/seats-1200-wood.csv
python measurements/lone-home/pooled.py measurements/lone-home/seats-1200-wood-base.csv measurements/lone-home/seats-1200-wood.csv C:\tmp\rich-colony\cand\runs C:\tmp\lone-home-wood\final\runs
```

The scripts now point at `C:\tmp\lone-home-wood`; the first part's versions are on `p0mz0r/lone-home`.
`o1602-tool.exe` SHA-256: pairs `49b9ca00…b9beaf`, final set `44b74ca4…8398d5`. All 32 games exited 0. The
pairs ran one at a time, the final set three.

After the rebase: warnings-as-errors build clean; full suite 2,220 run, the 8 known failures;
clang-format 18 clean; both AI checks exit 0. clang-tidy 18 has no finding in the changed file; it
stops on the installed MSVC headers' version check and reports `world.hpp:595`, which this branch does not touch.
