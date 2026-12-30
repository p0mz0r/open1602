# More toolmakers, and what the first church waits for

2026-12-30. The toolmaker change is **merged** on `p0mz0r/industrialist-fidelity`. Two trials for the church are **not merged**.

## Why it bought so many tools

12 logged games of 600 minutes (seeds 1 to 7 and 17 to 21, phase 0) at `62c48800`:

- One toolmaker uses about two thirds of the iron of one mine and smelter. 80 to 150 t of iron stood idle for hours in nearly every game, and only 2 of 12 games built a second toolmaker.
- Near debt the toolmaker was switched off at 10 t of tools to save 25 gold a minute, while the city sells tools only above a larger reserve. On seed 17 it stood for about four hours over 133 t of iron while the colonies bought tools.

## The change

| Behaviour | Trigger | Exceptions |
|---|---|---|
| Another toolmaker (`smith_for_iron`, `iron_waits`) | The present ones made at least three quarters of their output over the last 15 minutes, and the iron that came in plus an eighth of the stock covers one more | No site, a full tool store, no gold or tools for the building |
| Toolmakers keep running near and in debt (`tools_pay`) | The computer may sell tools | Before that they stop at the old limit |
| Near debt the city sells tools down to its own need | As above | |

## Result

| 12 logged games, 600 minutes | Before | After |
|---|---|---|
| Tools made | 826 t | 2,101 t |
| Gold spent on tools | 39,734 | 29,622 |
| Gold from tools sold | 16,182 | 97,528 |
| Residents at the end | 1,159 | 960 (−199 ± 123) |

80 paired games of 1,200 minutes, ten seeds and eight timings (`measurements/bench/toolmakers.csv` against `alcohol-first-62c48800.csv`):

| Industrialist | Before | After |
|---|---|---|
| Collapsed, of 80 | 8 | 7 (5 new, 6 gone) |
| In debt | 7 | 7 |
| Without residents | 2 | 4 |
| Residents | 1,083 | 1,052 (−31 ± 58) |
| Mean gold | 319,807 | 298,964 |
| Median gold | 314,153 | 308,678 |

**Reading.** No gain and no clear loss in residents or collapses. It is merged because the player makes their own tools, not for the numbers. The lower residents at minute 600 are not explained. The five new collapses are not traced; two of them end at −460,380 and −719,905 gold (seed 18 phase 300, seed 2 phase 1050).

## What the first church waits for

Cities stand at content citizens for an hour or more before the first merchants. The first guess, no ground for the church, is wrong for most of them. The [reserved plots](town-plan.md) exist already.

Minutes with citizens but no church in reach, by what held the church back. Same 12 games with the toolmaker change; 388 minutes of seed 7, whose city had fallen, are left out of the bricks:

| Cause | Minutes, 12 games together |
|---|---|
| The planner had not asked for the church yet | 650 |
| Short of bricks | 409 |
| Short of wood | 346 |
| No site (nearly all on seed 3) | 255 |
| Too little gold | 243 |
| Short of tools | 52 |

On seed 3 the plot was given up at 6,663 s. From minute 360 on no site reached 16 houses, and the city stood at about 690 residents to the end.

| Trial, 12 games of 600 minutes against the toolmaker change | Residents | Result |
|---|---|---|
| Gold for the church kept from colonies, ships and other public buildings (`p0mz0r/church-savings`) | 960 to 856 (−104 ± 63) | Merchants no earlier. Not merged |
| First church and bath house may take the materials kept for rises | 960 to 924 (−36 ± 42), 9 of 12 games unchanged | Not merged, dropped |

The gold trial came before the causes were split, and gold is one of the smaller ones.

**Next step.** Find where the bricks and wood go while the church waits (`track flows` in the log, wares 24 and 23), then why the planner asks so late.
