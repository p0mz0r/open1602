# Wood held for a planned colony (slice C item 4, second step)

25 December 2026, branch `p0mz0r/wood-hold`, code `d90223b4` and `5638158b`, base `57180cfe`.

**Verdict.** Archived: the code stays on `p0mz0r/wood-hold`. Held for the Industrialist only, that branch's last version
fails the gate: its collapses rise from 5 to 10 of 16 seats ([below](#industrialist-only-1200-minutes)). Held for all
Improved computers it passes without a gain in residents. The rest of this report, up to that section, describes
the version for all computers.

**For all computers.** Passes the gate: over 32 games no difference in collapses or residents is worse by two standard
errors, and the Industrialist's second city comes earlier in 7 of 16 games and later in none. Its residents
do not measurably rise (+133 ± 219). One warning: in the games without Industrialists more seats end in debt
(+0.50 ± 0.24 per game, about two standard errors). Pair 17/0 still founds at 581, because that game
made no plan before 575; from the middle of the base game's stall the candidate founds 58 minutes earlier.

## Cause

A planned colony calls its ship only once the home holds 20 t each of wood, tools and bricks. In the base game
of 17/0 a crop plan stood from minute 431 on and off, with up to 66,000 gold, tools and bricks in store and
0 to 2 t of wood until 581. Two things took each ton as it came, bought ones too:

1. **The smelter.** It runs until 60 t of iron. The home had 28 to 52 t nobody used, and nearly full tools.
2. **Ascents.** With only the smelter held (`d90223b4`), wood reached 9 t and the next houses to rise took it,
   together with a few new buildings. That build founded no colony at all by minute 600.

## Change

* `ai_settle.cpp:2550` `colony_lacks_wood`: the condition the woodcutter rule of [rich colony](rich-colony.md)
  had inline (home city, plan for a crop the home wants, no colony under way, less wood than the load), now shared.
* `ai_settle.cpp:2556` `saving_wood`: that, with the load's tools in store. Without them the smelter must run.
* `ai_planner.cpp:873` `production_switches`: while saving, every workshop that burns wood is off. It goes on
  again at the first look after the load is there, the plan ends or the ship is called.
* `ai_planner.cpp:544` `material_lock`: while saving, the ascents stop, as they do for a mine or a supply hold.

No new constant. New buildings are not held: woodcutters must stay possible. **Shared by all Improved computers**, as
the path is; Classic computers and pirates are excluded. No colony is planned that was not planned before, so
the decisions in force stand.

**Against [surplus shutdown](surplus-shutdown.md):** the same function, for another reason. That rule closed food
producers in debt to save running cost, and brought nothing. This one frees one named good for one waiting order
and ends with it.

Test: "ai colony plan: a home's smelter leaves the wood to the colony that waits for it"
(`test_ai_landing.cpp`). It fails without either half.

## From the middle of the stall, 160 minutes

The base game of 17/0 Industrialist to minute 440, then each build from that same save. The base branch ends
exactly as the uninterrupted game.

| Build | Crop colony | Capital at 600: residents, pioneers to aristocrats | Gold |
|---|---|---|---|
| base | 581 | 638: 2/6/630/0/0 | 53384 |
| smelter only | none | 678: 2/6/570/100/0 | 49468 |
| candidate | **523** | 638: 2/6/630/0/0 | 34865 |

The plan flips between crops and lapses in between, and the hold with it. That is why it still takes 80 minutes.

## Pairs, 600 minutes, logged

Seat 3. Base: `57180cfe` with extra log lines. [pairs-600.csv](../../measurements/wood-hold/pairs-600.csv) has the rest.

| Pair | Build | First crop plan | First crop colony | Largest city: residents, pioneers to aristocrats | All residents | Gold |
|---|---|---|---|---|---|---|
| 17/0 Industrialist | base | 431 | 581 | 638: 2/6/630/0/0 | 687 | 53384 |
| 17/0 Industrialist | smelter only | 378 | 393 | 736: 0/53/210/473/0 | 872 | 580 |
| 17/0 Industrialist | candidate | 575 | 581 | 593: 2/66/525/0/0 | 641 | 53104 |
| 18/0 Industrialist | base | 257 | 293 | 857: 0/47/210/600/0 | 1001 | 16288 |
| 18/0 Industrialist | smelter only | 257 | 276 | 842: 8/24/210/600/0 | 978 | 59366 |
| 18/0 Industrialist | candidate | 257 | 276 | 834: 12/12/210/600/0 | 978 | 17361 |
| 17/0 Settler | base | 269 | 321 | 854: 0/7/255/592/0 | 1478 | 37428 |
| 17/0 Settler | smelter only | 269 | 336 | 1045: 0/0/195/850/0 | 1643 | 7140 |
| 17/0 Settler | candidate | 274 | 323 | 586: 0/54/532/0/0 | 726 | 763 |
| 18/0 Settler | base | 33 | 358 | 914: 2/42/120/750/0 | 1058 | 5475 |
| 18/0 Settler | smelter only | 33 | 294 | 953: 2/36/90/825/0 | 1089 | 35772 |
| 18/0 Settler | candidate | 33 | 304 | 924: 0/36/88/800/0 | 1060 | 41486 |

* Each is a single game, and the other seats' holds make the games diverge before seat 3's first one. In
  "17/0 smelter only" the home was razed about 355, so that row says nothing about the stall.
* From plan to first colony: 150 → 6 minutes (17/0 Industrialist), 36 → 19 (18/0 Industrialist). The Settlers' plans
  come and go, so no such figure is given.
* The 17/0 Settler ended smaller with the candidate (854 → 586 in its largest city, 763 gold).

## Final, 1,200 minutes, seeds 17 and 18

32 games, all exit 0, minute 1,200, empty stderr. Base: `C:\tmp\rich-colony\cand\runs` (engine as `57180cfe`).
Cells: base → candidate (paired difference ± standard error).

| Arm, seed | Games | Residents | Gold | Collapses | In debt | Cities |
|---|---|---|---|---|---|---|
| on, 17 | 8 | 6522 → 6674 (+151 ± 422) | 1089685 → 1017101 (-72584 ± 155679) | 0.88 → 0.88 (+0.00 ± 0.38) | 0.62 → 0.25 (-0.38 ± 0.32) | 16.25 → 15.88 (-0.38 ± 0.73) |
| on, 18 | 8 | 7162 → 7131 (-31 ± 721) | 1055592 → 843292 (-212301 ± 166247) | 1.12 → 1.00 (-0.12 ± 0.52) | 1.12 → 0.75 (-0.38 ± 0.50) | 18.38 → 17.50 (-0.88 ± 1.09) |
| on, 17+18 | 16 | 6842 → 6902 (+60 ± 404) | 1072639 → 930196 (-142442 ± 111487) | 1.00 → 0.94 (-0.06 ± 0.31) | 0.88 → 0.50 (-0.38 ± 0.29) | 17.31 → 16.69 (-0.62 ± 0.64) |
| off, 17 | 8 | 6499 → 6608 (+109 ± 611) | 996329 → 1049412 (+53083 ± 187225) | 0.75 → 0.75 (+0.00 ± 0.46) | 0.50 → 0.75 (+0.25 ± 0.37) | 16.00 → 15.88 (-0.12 ± 0.69) |
| off, 18 | 8 | 7180 → 6321 (-858 ± 597) | 978574 → 710765 (-267809 ± 163282) | 1.12 → 1.50 (+0.38 ± 0.46) | 0.75 → 1.50 (+0.75 ± 0.31) | 18.25 → 16.75 (-1.50 ± 0.93) |
| off, 17+18 | 16 | 6839 → 6465 (-375 ± 431) | 987452 → 880088 (-107363 ± 126949) | 0.94 → 1.12 (+0.19 ± 0.32) | 0.62 → 1.12 (+0.50 ± 0.24) | 17.12 → 16.31 (-0.81 ± 0.59) |
| both, pooled | 32 | 6841 → 6684 (-157 ± 293) | 1030045 → 905142 (-124903 ± 83163) | 0.97 → 1.03 (+0.06 ± 0.22) | 0.75 → 0.81 (+0.06 ± 0.20) | 17.22 → 16.50 (-0.72 ± 0.43) |

Industrialist by seed, then all characters pooled ([all rows](../../measurements/wood-hold/tables.md)):

| Arm, character, seed | Games | Residents | Gold | Collapses | In debt | Cities |
|---|---|---|---|---|---|---|
| on, industrialist, 17 | 8 | 897 → 1255 (+358 ± 259) | 123234 → 219352 (+96118 ± 89645) | 0.25 → 0.12 (-0.12 ± 0.23) | 0.25 → 0.00 (-0.25 ± 0.16) | 2.62 → 3.00 (+0.38 ± 0.42) |
| on, industrialist, 18 | 8 | 980 → 888 (-91 ± 351) | 194249 → 82878 (-111371 ± 85774) | 0.38 → 0.38 (+0.00 ± 0.27) | 0.38 → 0.25 (-0.12 ± 0.30) | 2.75 → 2.62 (-0.12 ± 0.91) |
| on, aggressor, 17+18 | 16 | 1334 → 1408 (+74 ± 290) | 162482 → 159160 (-3322 ± 83763) | 0.44 → 0.31 (-0.12 ± 0.15) | 0.31 → 0.25 (-0.06 ± 0.11) | 3.06 → 3.19 (+0.12 ± 0.44) |
| on, conqueror, 17+18 | 16 | 1865 → 1683 (-181 ± 166) | 319975 → 262233 (-57742 ± 57047) | 0.12 → 0.12 (+0.00 ± 0.09) | 0.12 → 0.00 (-0.12 ± 0.09) | 3.94 → 3.38 (-0.56 ± 0.33) |
| on, industrialist, 17+18 | 16 | 938 → 1072 (+133 ± 219) | 158741 → 151115 (-7626 ± 65646) | 0.31 → 0.25 (-0.06 ± 0.17) | 0.31 → 0.12 (-0.19 ± 0.16) | 2.69 → 2.81 (+0.12 ± 0.49) |
| on, settler, 17+18 | 16 | 1515 → 1579 (+63 ± 170) | 192965 → 146154 (-46811 ± 38253) | 0.12 → 0.12 (+0.00 ± 0.09) | 0.06 → 0.00 (-0.06 ± 0.06) | 3.69 → 3.88 (+0.19 ± 0.26) |
| on, trader, 17+18 | 16 | 1190 → 1161 (-29 ± 129) | 238475 → 211533 (-26942 ± 49551) | 0.00 → 0.12 (+0.12 ± 0.09) | 0.06 → 0.12 (+0.06 ± 0.11) | 3.94 → 3.44 (-0.50 ± 0.24) |
| off, aggressor, 17+18 | 16 | 2096 → 1948 (-148 ± 272) | 230764 → 146266 (-84497 ± 61101) | 0.44 → 0.44 (+0.00 ± 0.16) | 0.31 → 0.44 (+0.12 ± 0.15) | 5.00 → 4.69 (-0.31 ± 0.50) |
| off, conqueror, 17+18 | 16 | 1578 → 1493 (-85 ± 214) | 205883 → 136463 (-69420 ± 55269) | 0.06 → 0.12 (+0.06 ± 0.11) | 0.00 → 0.12 (+0.12 ± 0.09) | 4.06 → 3.81 (-0.25 ± 0.38) |
| off, settler, 17+18 | 16 | 1823 → 1536 (-286 ± 197) | 369330 → 281512 (-87818 ± 57321) | 0.12 → 0.25 (+0.12 ± 0.12) | 0.00 → 0.25 (+0.25 ± 0.11) | 4.56 → 4.44 (-0.12 ± 0.52) |
| off, trader, 17+18 | 16 | 1343 → 1487 (+145 ± 299) | 181475 → 315847 (+134372 ± 99961) | 0.31 → 0.31 (+0.00 ± 0.16) | 0.31 → 0.31 (+0.00 ± 0.16) | 3.50 → 3.38 (-0.12 ± 0.46) |

* **Collapses and residents pass**, in either arm, by seed or pooled, and for every character pooled.
* **Industrialist colony earlier: yes.** First 30-minute sample with a second city: earlier in 7 games, later in 0, the
  same in 9, a game without one counting as latest ([first-colony.csv](../../measurements/wood-hold/first-colony.csv)).
  It counts any second city, as unlogged games do not name the crop.
* **Debt in the off arm is the weak spot:** 0.62 → 1.12 per game, mostly seed 18 (+0.75 ± 0.31), and off-arm Settlers
  +0.25 ± 0.11. Every seat newly in debt there also collapsed in the candidate game, and collapses are +0.19 ± 0.32, within noise. The on arm moves
  the other way (−0.38 ± 0.29) and both pooled give +0.06 ± 0.20. With this many rows one or two at two standard
  errors are expected by chance, but the games are unlogged, so a real cost is not ruled out.
* Pooled gold is lower (−124,903 ± 83,163) and so are cities (−0.72 ± 0.43), both short of two standard errors.

## Industrialist only, 1,200 minutes

`saving_wood` also asks for the character, so the other computers keep the base's behaviour. 16 games with
Industrialists, seeds 17 and 18, against the same base; all exit 0, minute 1,200, empty stderr. The two phase 0
games without Industrialists end in the base's save, byte for byte, so the other 14 were not run.

| Seats, 17+18 | Games | Residents | Gold | Collapses | In debt | Cities |
|---|---|---|---|---|---|---|
| all | 16 | 6842 → 6778 (-64 ± 256) | 1072639 → 1057728 (-14911 ± 82081) | 1.00 → 1.25 (+0.25 ± 0.19) | 0.88 → 0.88 (+0.00 ± 0.22) | 17.31 → 16.69 (-0.62 ± 0.35) |
| Industrialist | 16 | 938 → 711 (-228 ± 170) | 158741 → 114165 (-44577 ± 33904) | 0.31 → 0.62 (**+0.31 ± 0.12**) | 0.31 → 0.56 (**+0.25 ± 0.11**) | 2.69 → 2.12 (-0.56 ± 0.34) |
| Aggressor | 16 | 1334 → 1682 (+348 ± 196) | 162482 → 256998 (+94516 ± 66943) | 0.44 → 0.19 (-0.25 ± 0.11) | 0.31 → 0.12 (-0.19 ± 0.10) | 3.06 → 3.56 (+0.50 ± 0.30) |

* **Fails for the Industrialist:** collapses and debt are both worse by more than two standard errors. Five seats
  collapse that did not in the base (17/300, 17/900, 18/0, 18/600, 18/1050) and none the other way.
* **Little of the benefit is left:** the second city comes earlier in 3 games, later in 0
  ([first-colony-ind.csv](../../measurements/wood-hold/first-colony-ind.csv)); it was 7 with the hold for all.
* **Cause not established.** The new collapses begin at very different times, from before minute 480 (18/1050) to
  after 1,080 (18/0), and the Aggressor gains what the Industrialist loses. The games are unlogged, so neither a war nor
  the held ascents is shown to be the reason. In five games the Industrialist's seat is the same as in the base.

## Left open

1. The plan flips between crops and lapses (17/0, spices and tobacco, minutes 431 to 505), and the hold with it.
2. In 17/0 the candidate's home made no plan before 575 with 59,000 gold in hand, though it was short of
   spices and cocoa in the 501 sample.

## Commands and checks

```powershell
python -I measurements/wood-hold/run_pairs.py     # pairs, one at a time
python -I measurements/wood-hold/fork.py          # from minute 440; the base and smelter-only branches ran with the same function
python -I measurements/wood-hold/queue.py 17 cand # three games at once; again with 18
python -I measurements/industrialist-final/summarize.py C:\tmp\wood-hold\cand\runs measurements/wood-hold/seats-1200-cand.csv
python -I measurements/rich-colony/compare_seeds.py measurements/wood-hold/seats-1200-base.csv measurements/wood-hold/seats-1200-cand.csv
python -I measurements/wood-hold/first_colony.py measurements/wood-hold/first-colony.csv base=C:\tmp\rich-colony\cand\runs cand=C:\tmp\wood-hold\cand\runs
python -I measurements/rich-colony/pairs.py C:/tmp/wood-hold/pairall measurements/wood-hold/pairs-600.csv
```

Industrialist only (binary `876f5c9e7af0e37e02668c4d43202585f1cc1b6f00f63bdbae98231e334c8adc`):
`queue.py 17,18 ind`, then `compare_on.py` on the on-arm rows of `seats-1200-base.csv` and `seats-1200-ind.csv`.
12 games at once on a Ryzen 9 5950X: 18 games in 14 min 23 s. Full suite again 2,220 run with the 8 known failures,
clang-format clean; clang-tidy not rerun.

SHA-256: candidate `2c0bc32e301c1e113f56904320837bf523204919c85ba2b5a9e2727cd1609110` (pairs and finals), smelter only
`45d74528e8007803cd81b7e33acd7b0daaf7176eededbae7afb2e91a48746ade`.

Warnings-as-errors build clean; full suite 2,220 run, the 8 known failures; clang-format 18 clean; clang-tidy 18 only the
two findings that were there before (`world.hpp:595`, `ai_settle.cpp:1780`); both AI checks exit 0.
