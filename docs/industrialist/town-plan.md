# Town plan, farms and redevelopment

2026-12-28, on `43b41e2b`. Industrialist only. Everything is derived from the map and nothing is saved. Unit-tested; the games below are a mechanism check (up to six seeds, one phase) and show no gain.

| Behaviour | Trigger | Action | Exceptions |
|---|---|---|---|
| Reserved plots (`service_areas`) | The growth capital has a chapel or church, and its centre lacks a service. Corners join from 48 houses and the citizens' stage on | Keeps 8 × 6 tiles for church, bath house and theatre, 10 tiles from the middle of the market built first; later up to four corners of 5 × 6 for the small services. Roads stop before them. Houses, workshops, markets and other buildings take them only on the last search before their slot is given up, and a workshop then still takes any other site by a road and a market first, even one that scores nothing; farms also avoid them with their fields. Services prefer their plot unless a site elsewhere reaches more than a quarter more houses | Fewer than 336 tiles of town land about the market, or no open ground outside the work circles: no plot, and the usual search along the roads. A service the centre has releases its plot |
| Open blocks (`shuts_in`) | Any Industrialist town with 48 houses and the citizens' stage | Roads seven tiles apart (6 × 6 between them). No house where it would shut in itself, a neighbour or a free lot, so a full block has eight houses and an opening | The opening stays open ground, or takes a doctor or fire station found by the normal search. No road is laid into it |
| Farm sites (`FieldFit`) | Every pasture, plantation and grain search | Adds the ground of the farm's reach that no other producer works, up to 11 grain or 26 plantation fields, and a processor whose reach covers the site | The minimum fields are unchanged, so marginal sites still count |
| Replaced services (`drop_replaced_service`) | Every house a chapel or school serves has the church or college. A fire station qualifies only when fires are disabled. | Removes the building and reopens the house search. The planner orders no other while that holds. | One uncovered house keeps its service. New pioneers on the reclaimed site would need fire protection even if every current house had reached citizens. |
| Industry for housing (`reclaim_industry`) | The mature capital has no house site left, is not heading for debt, and a consumer good's store is full although the capital makes less than it uses, with the other cities' surplus above its coming demand and proof of supply (below) | Pulls down that good's producer on house land | Never food. Raw materials and building materials have no consumer demand, so they stay too |

## Proof of supply

`made_elsewhere` keeps the capital from building a producer, and `reclaim_industry` pulls one down. A full store and a surplus in other cities no longer suffice. By the city's goods ledger, own ships must have landed at least the inhabitants' whole demand over the last hour, less what ships took away, with a landing in each half hour. Stranded stock, one big load, a route that stopped, or less than an hour of records all fail (unit test). Local output does not count towards it, so a workshop that covers part of the demand usually stays: cautious on purpose.

## When to reserve

The interview reserves the service sites before the first houses. **The code departs from it and waits for the first chapel**, because a plot kept from the founding delayed the chapel. Six games of 60 minutes, 2026-12-28 (five computers, level 2, phase 0, one game each). Until its chapel the later variant is the town without a plot, so it is also the control:

| Seed | Variant | Chapel ordered | House distance to nearest market, first 24 | Residents, 60 min | Plot |
|---|---|---|---|---|---|
| 17 | founding | 1705 s | 7.6 | 137 | moved at 783 s, lost at 814 s |
| 17 | after chapel | 1490 s | 8.1 | 152 | none fitted |
| 19 | founding | 3020 s | 7.4 | 92 | moved at 1283 s |
| 19 | after chapel | 2064 s | 7.5 | 175 | kept from 2075 s, shifted by one tile at 3191 s |
| 21 | founding | 881 s | 7.2 | 138 | moved at 1027 s |
| 21 | after chapel | 881 s | 6.2 | 134 | kept from 903 s to the end |

- No town had a church after an hour, so "kept" means the plot was still free, not that it was used. Only the unit test shows a church built on it.
- The founding plot moved in all three games because it lay about the market nearest the Kontor, and a second market was built nearer. It now lies about the market built first. That change came after these games and has a unit test only. In the later variant no such move happened within the hour.
- Two earlier games of 240 minutes with a founding plot (seeds 17 and 19) also had later chapels: 2125 s and 3020 s, against 1490 s and 1969 s on `43b41e2b`.

## Games of the first version (`010c09d3`)

**Corrected:** the first edition of this table read player 3 on every seed. The Industrialist is player 7 on seed 15, player 0 on seed 18 and player 1 on seed 21. Residents of its seat, five computers, level 2, phase 0, seeds 15, 16, 17, 18, 19 and 21:

| Arm, 240 minutes | Residents by seed | Sum |
|---|---|---|
| Base | 187, 648, 662, 264, 690, 346 | 2,797 |
| Whole plan from the founding | 2, 214, 481, 333, 231, 313 | 1,574 |
| Open blocks and redevelopment alone | 184, 409, 520, 246, 190, 293 | 1,842 |
| Seven-tile roads and redevelopment alone | 173, 608, 440, 300, 329, 385 | 2,235 |
| `010c09d3` (plan from 48 houses) | 118, 518, 633, 281, 703, 340 | 2,593 |

At 600 minutes: base 32, 1,356, 1,715, 682, 742, 945 (5,472), `010c09d3` 0, 876, 1,723, 0, 1,428, 168 (4,195). **The first version ended a quarter lower, with no residents left on seeds 15 and 18.** One game a seed proves neither a loss nor a gain, and the falls were not traced. Six chapels and fire stations were pulled down in three games.

## Seen in use: replays of the 64-game bench (`b1ec3c23`)

2026-12-29. **A church on its plot, an open block and houses on freed ground have each been seen in a bench game.** Industry making room for houses (`reclaim_industry`) has not. Whole games of 1,200 minutes were replayed from the start with added log lines. The three below end with the same savegame hash as their game in `combined-b1ec3c23.csv`, so the log lines changed nothing in them. The Industrialist is seat 0 on seed 17 and seat 7 on seed 18 (`o1602-tool aggressor`).

| Game | Residents, gold at the end | Church | Open lots | Redevelopment |
|---|---|---|---|---|
| Seed 17, phase 1050 | 1,403, 345,937 | **On its plot** at 52,31 (19,171 s), because it reached over a quarter more houses there than by a road. A second one at 14,9 by a road (26,594 s) | 29 lots refused | 6 chapels replaced. **House at 39,40** (27,850 s) on the ground of the chapel at 39,41 |
| Seed 17, phase 825 | 1,265, 437,126 | By a road at 21,11 (23,323 s); the plot was lost at 16,313 s | 24 lots refused. **Block 14,28 to 19,33:** eight houses, the lot at 14,30 refused 76 times from 9,399 to 25,257 s and still open at the end | 2 chapels replaced. **House at 23,19** (24,813 s) on the ground of the chapel at 24,19 |
| Seed 18, phase 975 | 1,643, 480,001 | By a road at 12,19 and 55,26 (22,694 s, 22,832 s); the plot was lost at 11,485 s | 51 lots refused | 6 chapels replaced, no house on their ground |

- On phase 825 four small services also went to a corner plot, at 25,30 to 28,34.
- Full blocks of nine houses at the end date from before the 48th house, when the rule does not apply yet.
- `reclaim_industry` pulled nothing down in these games.
- Not counted: a replay of seed 18, phase 0 ended differently from its bench game (559 residents, not 1,569). The cause was not found; the added log lines may have asked for the plots at another moment. Two runs with a trial change (seed 18 phase 1125, seed 19 phase 975) were stopped after about three hours of game time and have no final save.

### What takes the plot

| Game | Taken by | How |
|---|---|---|
| Seed 17, phase 825 | the monument at 37,17 (15,893 s) | **Defect, fixed:** its search ignored the plots |
| Seed 18, phase 975 | a sheep farm at 43,16 (11,485 s) | last search before its slot is given up |
| Seed 17, phase 1050 | a cotton plantation at 56,38 (21,253 s), after the church stood; it took the half for bath house and theatre | the same |

**Monument.** `search_denkmal` now skips reserved ground; the unit test "the Industrialist's monument stays off the ground kept for the church" fails without that. Two replays of 180 minutes from the same save at minute 255 (phase 825): before, the monument takes 37,17 and the plot is lost; after, it stands at 43,17 and the plot stays free until a cocoa plantation takes it at 34,16 on its last search (18,658 s). The church was built at 21,11 in both, so the change does not bring it onto its plot in this game. Residents at the end were 1,086 before and 1,068 after.

**Farms, tried and dropped.** Ranking a corner plot below the centre on the last search kept the centre on seed 18 for 18 more minutes, until a cattle farm took it at 12,546 s. The church did not come onto its plot, and that one game ended with 974 residents instead of 1,643. Claiming open land first changed nothing there: the island had none. The land is short, and giving it to food and cloth is the intended fallback.

**The plot can jump.** On phase 1050 it moved from 22,29 to 52,31 in the second a fourth market was built, although the old ground was still free. "The market built first" is the first in the list of production records, and a new building can take over the record of a demolished one. That is the likely cause, not a traced one. It did not stop the church, so it was left alone. A fix needs a stable mark for the first market, which the savegame does not hold.

## Use in games of the integrated candidate (`f37ff70b`)

2026-12-29. None of these three shows a church on its plot, an open block or a rebuilt block; the replays above do. Three games of 400 minutes with log-only diagnostics that change no decision. Seeds 17 and 19 were new worlds with five computers, level 2, phase 0. Game 3 continued game 2 from its save at minute 77. `o1602-tool aggressor` names seat 0 on seed 17 and seat 7 on seed 19 as the Industrialist.

| Game | Capital's island | Core plot | Most houses / end | Residents at the end, all towns | Church | Bath house |
|---|---|---|---|---|---|---|
| 1, seed 17 | 70 × 60 | 30,12 to 37,17, kept from 460 s to the end | 45 / 42 | 214, in debt (−9,768 gold) | never searched: no citizens left | never searched |
| 2, seed 19 | 50 × 52 | 24,18 to 31,23, kept from 1043 s, lost at 8709 s | 40 / 40 | 425 | refused by the value of the rise | refused likewise |
| 3, seed 19 from minute 77 | 50 × 52 | lost at 8709 s | 40 / 40 | 652 | refused likewise up to 28,564 s | built at 25,834 s at 32,26, off the lost plot, reaching 37 houses |

Game 3 also ran a trial change that kept farm fields off the plot. It did not save the plot and was dropped.

- **Church:** the search for a site never started. The value of the rise refused it each time (cost 1600, upkeep 50, "not positive"). That is an economic decision and was left alone.
- **Open blocks:** neither town reached 48 houses, so the rule never ran.
- **Redevelopment:** three-minute runs from existing bench saves at minute 1200 (computers only) show chapels pulled down as replaced on seed 19: at 22,21 and 21,30 in one save, at 24,24 in another. No house was seen on the freed ground within the three minutes.
- **A grown town without a plot:** in a seed 17 save at minute 1200 (58 houses, 97,753 gold) the church was searched and given up. No plot fitted, and the best site by a road reached 11 houses of the 16 required.

### Fixed: a workshop took the plot

On seed 19 the plot was lost to a tobacco workshop (20525) at 29,17. Its search failed three times between 8000 s and 8008 s: about 100 free sites by a road and in market reach, all scoring nothing. The next search was the last before the slot is given up, which may use the plot, and the plot then outranked every other site.

`search_workshop` now ranks any site off the plot above it on that last search. The plot is still used when there is no other, so no workshop is lost.

| 72 minutes from the same save | Plot | Tobacco goods made |
|---|---|---|
| Before | lost at 8709 s | yes |
| After | kept to the end (about 8,940 s) | yes |

The unit test "a workshop's last search takes a poor site before the Industrialist's reserved centre" fails without the change. One replay shows the mechanism, not a gain in residents, and no long game has run with it.

## Left open

- One church on its plot in three whole bench games. How often it happens over all 64 is not known.
- Houses, workshops, farms and markets may still take the plot on their last search, on seed 18 within twenty minutes of the 48th house.
- No whole game has run with the monument change.
- The [64-game comparison](behaviour.md#final-integrated-run-at-b1ec3c23) tests the whole candidate, not the town plan alone.
- Two of the six 600-minute games of `010c09d3` reached 48 houses (60 and 55), so corners, seven-tile roads and open blocks hardly ran.
- `reclaim_industry` never triggered in a replayed game. It is covered by its test alone.
- Not built: a road into a block's opening, moving a church out of the way of a cathedral (the AI builds none), ornaments, a doctor put directly in a removed fire station's place, and rebuilding an established district in sections.
- The processor bonus measures distance, not the walk along the roads.
