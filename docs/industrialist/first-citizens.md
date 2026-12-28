# First citizens once their goods are there

2026-12-28. Measured, **not merged**; code on the local branch `p0mz0r/citizens-early`, on top of [early alcohol](alcohol-tax.md). 16 of 64 Industrialists collapse; the bar is 9.

## The idea

The player's rule: move up with enough food and goods for the present class and some for the next. Bought stock may cover the gap, but own production has to follow, since buying depends on what others have to spare.

## What held the Industrialist back

Six logged games with early alcohol (seeds 17 to 19 phase 0, seed 20 phases 525, 600, 675): the goods sufficed at minute 80 to 180, the first citizens came 35 to 140 minutes later. The stages order the tavern and the school only with about 2,000 gold and 170 settlers, or 3,750 gold; the city stood near 1,000 gold.

## The change

* `first_rise`: tavern and school (550 gold, 45 a minute) ahead of the stage's order, once `ascent_ready` holds for the citizens (bought goods count) and `rise_gain` exceeds their upkeep. No gold is set aside: being asked first is enough at about 1,000 gold.
* `rise_gain`: half the settlers risen fill larger houses; their taxes, less the goods to buy.
* `shed_public` leaves both standing until the first houses rise. Before that they were torn down within seconds.
* `tax_gain(..., lasting)`: a good that is only bought counts as missing when a field or a small colony for it is weighed.

## Result

64 games (`measurements/bench/first-citizens.csv`):

| | Base | Early alcohol | With first citizens |
|---|---|---|---|
| Collapsed Industrialists, of 64 | 9 | 10 | **16** |
| Their residents at the end | 1,044 | 1,062 | 945 |
| Industrialists in debt | 6 | 7 | 14 |
| Collapsed seats, of 320 | 46 | 42 | 53 |

Industrialist's residents, change ± standard error of the paired games:

| Minute | 120 | 150 | 180 | 240 | 300 | 420 | 600 | 1,200 |
|---|---|---|---|---|---|---|---|---|
| Against the base | +8 ± 3 | +14 ± 5 | +14 ± 8 | +16 ± 13 | −2 ± 25 | −57 ± 50 | −66 ± 73 | −99 ± 99 |
| Against early alcohol | +3 ± 2 | +3 ± 4 | −4 ± 5 | −10 ± 12 | −32 ± 24 | −129 ± 45 | −132 ± 66 | −117 ± 88 |

**Reading.**

* No growth from it. In the logged games citizens came 30 minutes earlier on seeds 17 and 19 and 120 on seed 18, hardly on seed 20, where alcohol and tobacco goods themselves come late. Over 64 games that is 3 residents at minute 150.
* The rise in collapses is not proven (against the base 16 new, 9 gone; against early alcohol 11 new, 5 gone), but nothing speaks for the change either.
* Ten of the collapsed games were run again with the log for 600 minutes. In nine an enemy landed in the hour before the largest fall (minute 224 to 401), with no tower in reach of the first landing and, in nearly all, no soldier seen. Whether the change makes such attacks more likely or the city less able to stand them is not traced.
* Own tobacco goods did not come earlier in the six logged games. Seed 20 has no island for it that the colony rules accept early; on seed 18 a cocoa colony went first.
