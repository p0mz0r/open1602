# Later supply colonies that start small

2026-12-30. **Measured, not merged.** Code on the local branch `p0mz0r/small-suppliers` (`52db3a61`).

## The question

Every later colony is weighed at a flat 3,000 gold (`colony_money`). The player founds with far less. Does the flat sum hold back the Industrialist's tobacco, spices and cocoa?

## What holds them back

12 logged games of 600 minutes (seeds 1 to 7 and 17 to 21, phase 0), each game minute in which the home city was short of a crop's good or would soon want it, by the first thing that refused the colony:

| | Minute 0 to 120 | 120 to 300 | 300 to 600 |
|---|---|---|---|
| Less gold than the usual colony's own bill | 88 % | 54 % | 13 % |
| No free island known that grows the crop | 3 % | 21 % | 68 % |
| Only the flat 3,000 | 3 % | 8 % | 2 % |

The bill of a usual colony (Kontor, 4 to 6 plantations, workshop) is mostly 1,300 to 2,100 gold, and the median cash in the first row is about 1,100. So the flat sum alone rarely decides.

## The change

`gain_colony`, the small second city for alcohol, for later colonies too: below 3,000 gold a colony costs its Kontor and first chain, if the taxes its good adds carry the upkeep and the balance stays positive. With 3,000 gold it is a usual colony. Missing ore goes before every good but alcohol.

## Result

80 paired games of 1,200 minutes, ten seeds and eight timings (`measurements/bench/small-suppliers.csv` against `alcohol-first-62c48800.csv`):

| Industrialist | Before | After |
|---|---|---|
| Collapsed, of 80 | 8 | 12 (6 new, 2 gone) |
| In debt | 7 | 10 |
| Without residents | 2 | 1 |
| Residents | 1,083 | 1,052 (−30 ± 31) |
| Mean gold | 319,807 | 263,153 |
| Median gold | 314,153 | 255,200 |

42 of the 80 games are identical. Of the other 38, collapses went from 3 to 7 and residents from 1,070 to 1,007 (−63 ± 66). Colonies came a little earlier (3.17 to 3.34 cities at minute 360) and residents did not follow at any time measured.

**Reading.** The losses are within chance, but there is no gain to set against them. The new collapses are not traced.
