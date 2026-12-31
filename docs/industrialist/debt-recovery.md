# Debt recovery (slice C item 1, parts a and b)

24 December 2026, `p0mz0r/debt-recovery` from `85da1bd6`. Improved computers only.
**Verdict: passes the rule.** On both arms there are fewer collapses and fewer seats deep in
debt, and residents are not worse. One seed, so no balance claim. Part (a) does the work seen in
the logged game; part (b) never fired there.

## Cause

* **Idle army.** The threat goal kept `war_economy` true, so `recruit` could not disband until
  the goal ended at minute 806, with the gold already gone. The threat was no stale sighting. In
  the old phase 750 log, seat 1 at first overrated player 2: it guesses the cannons on a rival's
  ships from its own, 82 against a true 43 to 66, which gave strength 123 against 83 to 107. From
  about minute 651 the true strength was a threat as well. It counts armies and ships' cannons
  together. The guess was left alone.
* **Empty colony.** The quarter rule does refuse a small loss, but it is **not what kept colony
  19/1**. On the old end save (deficit 1,197, 19/1 at 260 a minute, 14/0 at 62) a debug build shows
  `supplies` true for both: each makes a ware an inhabited city lacks. They stay, by the task's own
  condition. This corrects the reading in [final](final.md#phase-750-the-industrialists-debt-spiral).

## Change

* `engine/sim/src/ai/ai_military.cpp:855` (`recruit`): with no war target of its own, upkeep above
  `army_budget` and net income negative, it disbands through the existing loop (payback check, keep
  floor of half its inhabitants' army, fixed scenario armies whole). Two guards were added: the
  income must also be negative with trade counted, and no enemy soldier may stand in its cities. At
  the floor and not in debt, `recruit` goes on, so towers are still built.
* Since the [merge of #1282](merge-1282.md): under a threat the army also stays while the debt is no larger
  than the 2,000 gold upstream allows for one. Not measured in games.
* `engine/sim/src/ai/ai_strategy.cpp:483` (`restructure`): a city without inhabitants needs a loss
  of `kRestructureSaving` only. Home, largest, `supplies`, one at a time and the pause are unchanged.
* No new constants. Tests: `tests/unit/test_ai_landing.cpp:3365` and `:3413`, beside the existing
  disband test because they need its fixture. Both fail on the old engine.

## Mechanism: seed 17, phase 750, on arm, seat 1 (logged)

| Minute | Base: residents / gold / soldiers | Candidate |
|---|---|---|
| 660 | 1331 / 83849 / 58 | 1643 / 26850 / 39 |
| 810 | 961 / -7495 / 25 | 1260 / 13924 / 14 |
| 1200 | 124 / -373616 / 1 | 487 / -23337 / 6 |

Disbanding starts at minute 599 with 58,030 gold instead of 806 with -2,728. The gold stays
positive through the old crash, but the seat is in debt again from about 1,126 and still counts as
a collapse. No city was given up. The unlogged run wrote the same save.

## Final set: seed 17, 1,200 minutes, 8 phases, both arms (32 games)

Residents and gold are per game (five seats); the other columns count or name seats.

| Arm, build | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|
| off, base | 40 | 6174 | 659640 | 12 | 6 | 4 | -379578 |
| off, candidate | 40 | 6466 | 959226 | 7 | 3 | 1 | -286500 |
| on, base | 40 | 6147 | 722985 | 10 | 8 | 5 | -373616 |
| on, candidate | 40 | 6608 | 1107338 | 5 | 4 | 2 | -248523 |

Candidate minus base, paired by phase, mean ± standard error:

| Arm | Residents | Gold | Collapses |
|---|---|---|---|
| off | +292 ± 202 | +299,587 ± 137,163 | -0.6 ± 0.3 |
| on | +461 ± 301 | +384,353 ± 95,018 | -0.6 ± 0.3 |

By character, off arm (means per seat):

| Character, build | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|
| aggressor, base | 10 | 1623 | 210019 | 2 | 0 | 0 | 61 |
| aggressor, candidate | 10 | 1523 | 193700 | 3 | 0 | 0 | 61 |
| conqueror, base | 9 | 969 | 70649 | 3 | 3 | 2 | -379578 |
| conqueror, candidate | 9 | 1004 | 139032 | 2 | 1 | 1 | -286500 |
| settler, base | 10 | 984 | 12826 | 3 | 3 | 2 | -221509 |
| settler, candidate | 10 | 1175 | 188809 | 1 | 1 | 0 | -6695 |
| trader, base | 11 | 1328 | 219348 | 4 | 0 | 0 | 556 |
| trader, candidate | 11 | 1429 | 236130 | 1 | 1 | 0 | -3811 |

By character, on arm:

| Character, build | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|
| aggressor, base | 8 | 1866 | 269802 | 0 | 0 | 0 | 803 |
| aggressor, candidate | 8 | 1910 | 314980 | 0 | 0 | 0 | 38427 |
| conqueror, base | 8 | 1537 | 226574 | 1 | 1 | 0 | -42373 |
| conqueror, candidate | 8 | 1699 | 361866 | 0 | 0 | 0 | 92055 |
| industrialist, base | 8 | 1367 | 108613 | 1 | 1 | 1 | -373616 |
| industrialist, candidate | 8 | 1153 | 199930 | 1 | 1 | 0 | -23337 |
| settler, base | 8 | 579 | 59008 | 5 | 3 | 3 | -234235 |
| settler, candidate | 8 | 790 | 97873 | 3 | 2 | 2 | -248523 |
| trader, base | 8 | 798 | 58987 | 3 | 3 | 1 | -126254 |
| trader, candidate | 8 | 1056 | 132691 | 1 | 1 | 0 | -265 |

## Watch

* The Industrialist has fewer residents (1,367 to 1,153 a seat; paired -214 ± 167, within two
  standard errors) though more gold. Worst are phases 150 (1,758 to 835) and 1050 (1,826 to 1,037).
  Not traced.
* The rule also trims rich seats at peace: in the logged game seat 3 disbanded with 240,000 to
  344,000 gold, as the peace budget counts only a small share of savings.
* Three seats still end below -50,000: off 1050 seat 2 (-286,500), on 300 seat 2 (-248,523, worse
  than the base's -140,555) and on 150 seat 2 (-50,523).

## Commands and checks

```powershell
powershell -File C:\tmp\debt-recovery\run.ps1 -Root C:\tmp\debt-recovery\cand -Log -Arm 1 -Phase 750 -Minutes 1200
python -I C:\tmp\debt-recovery\queue.py    # the 32 games, three at a time
python -I measurements/industrialist-final/summarize.py C:\tmp\debt-recovery\cand\runs measurements/debt-recovery/seats-1200-cand.csv   # same for base
python -I measurements/debt-recovery/compare.py measurements/debt-recovery/seats-1200-base.csv measurements/debt-recovery/seats-1200-cand.csv
```

Builds as in [final](final.md). `o1602-tool.exe` SHA-256: base `877a97dd…2267cc`, candidate
`2110939e…213b55`. All 32 games exited 0. Data and scripts: `measurements/debt-recovery/`.

Warnings-as-errors build clean; full suite 2,218 run, the 8 known failures; clang-format 18 clean;
clang-tidy 18 only the known `set_balance` finding in `world.hpp`; both AI checks exit 0.

## Runway follow-up

24 December 2026, `p0mz0r/debt-runway` from `f67c01fd`. **Verdict: fails the rule against the merged
candidate; archived, code only on `p0mz0r/debt-runway`.** The Industrialist is not worse (1,153 to 1,368 residents a seat) and phase 750 is
better, but over both arms collapses rise from 12 to 19 and seats below -50,000 from 3 to 5, and on
the on arm residents and gold are worse by more than two standard errors. "Merged" below is the
candidate measured above; one seed.

### Trace (on arm, seat 1, logged; the four logged runs wrote the unlogged saves)

* **Phase 150: not its own disbanding.** The seat disbanded no soldier in the whole game. The split
  is a second town. In the base player 3's empty city 21/0 leaves the island after minute 398, the
  land of the seat's city 21/1 jumps from 1,112 to 1,713, above the home city's 1,426, and at minute
  462 it becomes a main city (144 to 888 people). In the merged build 21/0 stays, 21/1 stays a second
  city at 144, and it is lost in player 3's attack at 711 to 724. The first disbanding in the game is
  player 7's at minute 375, so the rule reaches this seat only through other seats' changed games.
* **Phase 1050: not its own disbanding.** It disbands 32 soldiers, the first at minute 589, but the
  split is older. In the base it founds its second town on island 17 at minute 484 (land 1,744; 1,282
  people by 730). In the merged build player 0 holds island 17 by 455, and the seat settled island 9
  at 452 (land 763), which stays a second city at 144. No city fell after its disbanding. Player 3 had
  been disbanding since minute 370. As far as traced, both losses are chance in who gets which land.

### Change

* `engine/sim/src/ai/ai_strategy.cpp:559` (`gold_lasts`): the gold plus six hours
  (`kArmingRunwayMinutes`) of the income with trade stays above `kWarReserve`.
* `engine/sim/src/ai/ai_military.cpp:856` (`recruit`): the over-budget disband needs `!gold_lasts`
  in place of a negative income with trade. No new constant.
* Why six hours: at minute 599 of phase 750 the gold lasted about 300 minutes, so 90 or 180 would
  have started later; seat 3's 240,000 lasted about 600, so twelve hours would still have cut it.
* Test: `tests/unit/test_ai_landing.cpp:3365`, two peace cases (50,000 disbands, 100,000 keeps).

Phase 750, seat 1 (logged): disbanding starts at minute 607 with 46,216 gold (merged: 599 with
58,030). The seat is never in debt at a sample and ends with 1,898 residents and 309,471 gold (merged:
487 and -23,337). Seat 3 disbands 33 soldiers instead of 65. Rich seats are trimmed less, not never:
seat 3 still disbands at about 250,000 gold when the loss of the moment would eat it in six hours.

### Final set: seed 17, 1,200 minutes, 8 phases, both arms (16 new games)

| Arm, build | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|
| off, base | 40 | 6174 | 659640 | 12 | 6 | 4 | -379578 |
| off, merged | 40 | 6466 | 959226 | 7 | 3 | 1 | -286500 |
| off, runway | 40 | 6032 | 935745 | 9 | 7 | 4 | -319405 |
| on, base | 40 | 6147 | 722985 | 10 | 8 | 5 | -373616 |
| on, merged | 40 | 6608 | 1107338 | 5 | 4 | 2 | -248523 |
| on, runway | 40 | 6249 | 788343 | 10 | 4 | 1 | -232530 |

Runway minus the older build, paired by phase, mean ± standard error:

| Against | Arm | Residents | Gold | Collapses |
|---|---|---|---|---|
| merged | off | -434 ± 276 | -23,481 ± 130,400 | +0.2 ± 0.4 |
| merged | on | -359 ± 163 | -318,995 ± 120,729 | +0.6 ± 0.2 |
| base | off | -142 ± 279 | +276,106 ± 162,565 | -0.4 ± 0.3 |
| base | on | +102 ± 299 | +65,358 ± 156,743 | 0.0 ± 0.3 |

Industrialist seat, paired: +215 ± 191 residents against merged, +1 ± 309 against base. The gain is
phase 750 (+1,411) and 900 (+583); phases 150 (723) and 1050 (970) stay low.

By character, off arm:

| Character, build | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|
| aggressor, base | 10 | 1623 | 210019 | 2 | 0 | 0 | 61 |
| aggressor, merged | 10 | 1523 | 193700 | 3 | 0 | 0 | 61 |
| aggressor, runway | 10 | 1321 | 192765 | 2 | 1 | 1 | -319402 |
| conqueror, base | 9 | 969 | 70649 | 3 | 3 | 2 | -379578 |
| conqueror, merged | 9 | 1004 | 139032 | 2 | 1 | 1 | -286500 |
| conqueror, runway | 9 | 940 | 122735 | 3 | 2 | 1 | -243966 |
| settler, base | 10 | 984 | 12826 | 3 | 3 | 2 | -221509 |
| settler, merged | 10 | 1175 | 188809 | 1 | 1 | 0 | -6695 |
| settler, runway | 10 | 995 | 156593 | 3 | 3 | 1 | -319405 |
| trader, base | 11 | 1328 | 219348 | 4 | 0 | 0 | 556 |
| trader, merged | 11 | 1429 | 236130 | 1 | 1 | 0 | -3811 |
| trader, runway | 11 | 1512 | 262525 | 1 | 1 | 1 | -103014 |

By character, on arm:

| Character, build | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |
|---|---|---|---|---|---|---|---|
| aggressor, base | 8 | 1866 | 269802 | 0 | 0 | 0 | 803 |
| aggressor, merged | 8 | 1910 | 314980 | 0 | 0 | 0 | 38427 |
| aggressor, runway | 8 | 1943 | 259538 | 1 | 0 | 0 | 15643 |
| conqueror, base | 8 | 1537 | 226574 | 1 | 1 | 0 | -42373 |
| conqueror, merged | 8 | 1699 | 361866 | 0 | 0 | 0 | 92055 |
| conqueror, runway | 8 | 1222 | 186484 | 2 | 0 | 0 | 925 |
| industrialist, base | 8 | 1367 | 108613 | 1 | 1 | 1 | -373616 |
| industrialist, merged | 8 | 1153 | 199930 | 1 | 1 | 0 | -23337 |
| industrialist, runway | 8 | 1368 | 216027 | 1 | 0 | 0 | 23875 |
| settler, base | 8 | 579 | 59008 | 5 | 3 | 3 | -234235 |
| settler, merged | 8 | 790 | 97873 | 3 | 2 | 2 | -248523 |
| settler, runway | 8 | 672 | 55498 | 5 | 3 | 1 | -232530 |
| trader, base | 8 | 798 | 58987 | 3 | 3 | 1 | -126254 |
| trader, merged | 8 | 1056 | 132691 | 1 | 1 | 0 | -265 |
| trader, runway | 8 | 1045 | 70794 | 1 | 1 | 0 | -265 |

### Reading

The five seats below -50,000 fell into debt from samples of 400 to 2,800 gold, except off 900 seat 0,
which fell from 57,970 in 90 minutes. At such low gold and a real loss the two rules are the same, so
most of the extra collapses may be chance, but that is not shown: these games were not logged. On
1050 seat 0 is the case that speaks against the rule: 54 soldiers at 66,656 gold, 806 an hour later.
Do not merge on this set; more seeds, for both builds, would have to decide.

### Commands and checks

`run.ps1 -Root C:\tmp\debt-runway` for phases 0 to 1050 and arms 0 and 1, three at a time, then
`summarize.py` into `measurements/debt-recovery/seats-1200-runway.csv` and `compare.py`. Frozen
`C:\tmp\debt-runway\bin\o1602-tool.exe`, SHA-256 `ede6dd56…e21daf`, built just before the commit; the
commit differs from it only in the wrapping of a comment. All 16 games exited 0 with empty stderr.

Warnings-as-errors build clean for the project (one warning in the fetched `stb_vorbis.c`); full suite
2,218 run, the 8 known failures; clang-format 18 clean; clang-tidy 18 no finding in the changed code
(the known `set_balance` one, and a compiler-version error from the MSVC headers); both AI checks exit 0.
