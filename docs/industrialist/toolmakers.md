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

## Where the bricks and wood go

30 December, later. The table above overstates bricks and wood: the log writes a "held" line only when the reason changes, so an old "materials" line counted for hours in which the planner did not ask at all. Counted again by the stock in the warehouse, in ten-minute windows with citizens and no church in reach (it costs 7 t of wood, 7 t of tools and 25 t of bricks). Same 12 games, every spend logged with its building; the sums match the city's ledger, except on seed 7, whose city fell.

| Stock at the end of the window | Minutes, 12 games together |
|---|---|
| Enough of all three | 1,010 |
| Short of bricks (some also of wood or tools) | 640 |
| Short of wood (some also of bricks) | 340 |
| Short of tools only | 110 |

**Bricks.** In the windows short of bricks 3,042 t went into buildings. Houses rising to citizens took 1,902 t of them (63%). The rest is spread out: orders that begin with a road 141, cannon foundries 135, walls 132, watchtowers 120, bath houses 95, doctors 90. The citizens are what the city grows by, so there is no waste to cut here.

**Wood.** In the windows short of wood workshops burned 955 t and buildings took 549 t. The smelters burn it. Seed 18 is the clear case with 220 of the minutes: up to seven toolmakers, next to no wood in the warehouse for hours, and 40 t of tools or more beside it in 19 of the 27 windows short of wood. The additional toolmakers made this worse.

**Enough of everything.** 246 minutes are seed 3, which found no site. For about 250 minutes the list of the merchants' stage did not ask, because fewer than three of the merchants' goods were in stock (`luxury_in_stock`). Asking anyway changed one game of 12 and brought no church earlier: `need_public` then refuses for the same missing goods. That trial is dropped. The church waits for the merchants' goods there, not for materials.

### Smelters leave the last wood to buildings

**Merged.** The Industrialist's smelters stand while the city has less than 10 t of wood and at least 40 t of tools (`burns_last` in `production_switches`).

In 12 logged games of 600 minutes the church came earlier in 4 (by 17, 42, 74 and 76 minutes) and later in none. Residents 960 to 969 (+9 ± 78), tools made 2,101 to 1,927 t (−173 ± 157).

80 paired games of 1,200 minutes (`measurements/bench/last-wood.csv` against `toolmakers.csv`):

| Industrialist | Before | After |
|---|---|---|
| Collapsed, of 80 | 7 | 7 (3 new, 3 gone) |
| In debt | 7 | 7 |
| Without residents | 4 | 3 |
| Residents | 1,052 | 1,073 (+21 ± 38) |
| Mean gold | 298,964 | 315,859 |
| Median gold | 308,678 | 304,772 |

**Reading.** Neutral in residents, collapses and gold. Merged because the church comes earlier. The three new collapses (seed 17 phase 1050, seed 4 phases 1050 and 150) are not traced.
