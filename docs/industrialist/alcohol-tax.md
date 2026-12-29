# Early alcohol for its taxes

2026-12-29. **Merged** in its second form (`b4e5b49b`, `57dff571`, `62c48800`). The first form, below, was measured on 28 December and not merged.

## Second form: alcohol before the tools

The player's order (29 December): alcohol first, since its taxes pay for the tools; one vineyard, or two sugar plantations and a distillery, is usually enough early on. On top of the first form:

* The timber outpost does not count as the second city. Every game has one from about minute 7, so the old rule could not fire.
* A large island grows no town around the plantation. Foresters and food took its gold, and the city was given up after 8 minutes without a vineyard.
* The ship takes the materials of that chain (6 t of tools, not 20) and loads for the planned crop.
* The home city asks at every look (`alcohol_first`), ahead of its order, and keeps its materials for the load and its gold while the ship sails, for up to 20 minutes.
* The stonemason finds the quarry's new road. In six of eight games on seed 20 it had found no site, so the home bought its bricks.

Seed 20, eight start timings, first 200 minutes: the colony is founded at minute 54 to 66 in all eight, the first ore mine follows at minute 66 to 72, and the home makes about 30 t of bricks in ten minutes from about minute 40.

80 paired games of 1,200 minutes, ten seeds and eight timings (`measurements/bench/alcohol-first-62c48800.csv`), against `capital-new-69384b15.csv` and, for seeds 17, 18, 19 and 21, `combined-1cfd1184.csv`. The capital choice between those two commits left the four games checked on these seeds identical.

| Industrialist | Before | After |
|---|---|---|
| Collapsed, of 80 | 11 | 8 |
| In debt | 10 | 7 |
| Without residents | 5 | 2 |
| Residents | 963 | 1,083 (+120 ± 61) |
| Mean gold | 282,561 | 319,807 |
| Median gold | 261,541 | 314,153 |

| Seed | Collapsed | Residents |
|---|---|---|
| 20 | 3 to 1 | 486 to 1,064 (+578 ± 152) |
| 1 | 0 to 1 | 970 to 1,104 (+134 ± 182) |
| 2 | 0 to 0 | 1,183 to 1,135 (−48 ± 141) |
| 3 | 1 to 0 | 990 to 1,148 (+158 ± 190) |
| 4 | 2 to 1 | 773 to 859 (+85 ± 119) |
| 7 | 1 to 0 | 972 to 1,002 (+30 ± 178) |
| 17 | 0 to 2 | 1,196 to 942 (−254 ± 270) |
| 18 | 3 to 2 | 855 to 1,147 (+292 ± 308) |
| 19 | 0 to 0 | 1,258 to 1,474 (+216 ± 117) |
| 21 | 1 to 1 | 944 to 951 (+7 ± 153) |

**Reading.** The clear gain is on seed 20, the seed the change was made on. Without it the gain is +69 ± 64 residents and 8 to 7 collapses: no harm shown, no gain proven. The three changes were measured together, so the share of each is unknown. The other seats went from 1,140 to 1,100 residents (± 43) and from 54 to 60 collapses, within chance.

**Seed 17.** Of the two new collapses, phase 150 loses people for lack of goods and is in debt from minute 229, shortly after its alcohol colony adds tobacco for 90 gold a minute. Phase 900 stands at 384 residents and falls around minute 331. Neither is traced to its cause.

**Open.** The stonemason search with the old road list is shared by every improved computer; only the Industrialist's is changed. That change has no unit test.

## First form
2026-12-28. Measured, not merged in this form; code on the local branch `p0mz0r/alcohol-tax`. It misses the bar of 9 collapsed Industrialists by one (10 of 64), which is within chance.

### The idea

From the player's seed 20 game (seat 1): two sugar plantations and a distillery on a second island from about minute 45, built with 80 to 700 gold. The reason given: with alcohol the settlers pay 45 % tax instead of 33 %, which keeps the balance positive. The Industrialist's rule for such crops (`luxury_budget`) weighs only their running costs.

### What held the Industrialist back

* Seeds 17 to 19 (phase 0): the home grows alcohol itself. Not the gold rule but the order of the stage put it late (first alcohol at minute 80 to 160).
* Seed 20 (phases 525, 600, 675): the home grows neither wine nor sugar. A colony waited for 3,000 gold until minute 270 to 310, and the free wine islands 8 and 10 counted as too small for a first colony.

### The change

* `tax_gain`: what the home's people would pay more with the good fully supplied.
* `gain_crop`: the first field (two and a workshop for sugar and tobacco) ahead of the stage's order, when that gain exceeds the upkeep and the balance stays positive.
* `gain_colony`: a small second city for such a crop if the home grows none, on an island of any size, at the cost of its Kontor and first chain.
* `colony_stays_small`: that city builds no more until there are 3,000 gold. Without this stop its costs rose to 210 gold a minute, for an alcohol worth about 110.

### Result

64 games against `colony-load.csv` (`measurements/bench/alcohol-tax.csv`):

| | Base | Early alcohol |
|---|---|---|
| Collapsed Industrialists, of 64 | 9 | **10** (8 gone, 9 new) |
| Their residents | 1,044 | 1,062 (+18 ± 93) |
| Their median gold | 77,946 | 125,206 |
| Industrialists in debt | 6 | 7 |
| Collapsed seats, of 320 | 46 | 42 |
| Residents of all seats | 1,247 | 1,250 (+3 ± 40) |

Industrialist's residents over time, change ± standard error of the paired games:

| Minute | 60 | 120 | 180 | 240 | 300 | 420 | 600 | 900 | 1,200 |
|---|---|---|---|---|---|---|---|---|---|
| Change | −1 ± 0 | +5 ± 2 | +18 ± 8 | +26 ± 16 | +30 ± 25 | +71 ± 43 | +66 ± 62 | +41 ± 86 | +18 ± 93 |

By seed, collapsed and residents: 17: 4 to 1, +263 ± 183; 18: 1 to 3, −82 ± 275; 19: 2 to 4, −176 ± 142; 20: 2 to 2, +66 ± 100. No seed's change is clear.

**Reading.** A small gain in the first three hours, no proven gain or loss later. The new collapses are not traced. In six logged games alcohol came 20 to 250 minutes earlier (one of them made none before), but residents still stood near 170 to 190 until about minute 180 on seed 20: more tax alone does not start the citizens.
