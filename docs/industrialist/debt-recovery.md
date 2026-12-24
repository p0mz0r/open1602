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
