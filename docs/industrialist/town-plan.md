# Town plan, farms and redevelopment

2026-12-28, on `43b41e2b`. Industrialist only. The early games checked how the rules worked. The paired games show no growth gain. **The plots and the roads to houses changed on 31 December ([below](#the-district-from-the-first-market-31-december)); the [paired games](#blocks-begun-come-first-31-december) include the final version.** The table describes the current code. The plots are saved, the rest is derived from the map.

| Behaviour | Trigger | Action | Exceptions |
|---|---|---|---|
| Reserved plots (`service_areas`) | The growth capital has a market | Plans 8 × 6 tiles for church, bath house and theatre and up to four blocks of 5 × 6 for the small services, about the market built first, and keeps to that plan. Other roads stop before them. Houses, workshops, markets and other buildings take them only on the last search before their slot is given up, and a workshop then still takes any other site by a road and a market first, even one that scores nothing; farms also avoid them with their fields until that same last search, except that a forester may plant trees there while its hut stays off the plots ([30 December](#farm-fields-and-block-openings-30-december)). Services prefer their plot unless a site elsewhere reaches more than a quarter more houses | Fewer than 336 tiles of town land about the market, or no open ground outside the work circles: no plot, and the usual search along the roads. Little more land: fewer blocks. A service that reaches the whole plot releases its place |
| Blocks begun (`house_block`) | An Industrialist town of any size has a house on a lot of a 6 × 6 block whose road lies but for seven tiles at most | [Completes the block](#blocks-begun-come-first-31-december) before any other house site: the missing road, the way through the opening and the middle house | Water, a building, a plot or a farm's ground on the missing road, or too little gold: the usual search |
| Open blocks (`shuts_in`) | Any Industrialist town with 48 houses and the citizens' stage | Roads seven tiles apart (6 × 6 between them). No house where it would shut in itself, a neighbour or a free lot, so a full block has eight houses and an opening | The opening stays open ground. Another building takes it only on the last search before its slot is given up. The road to the middle house runs through it |
| Road to every house (`join_town`) | Any Industrialist town, from its first house on | No house without a road of the town's network at one of its sides. A lot off the roads, except in a [block begun](#blocks-begun-come-first-31-december), comes after the lots beside a road and gets its own way first; in a town without room for the plots it waits until no other lot is left. The survey completes missing ways to standing houses and public buildings, one a look, then those by which the fire crew and the doctor get to houses in their circle | A way is at most seven tiles. A house shut in on every side stays as it is |
| Farm sites (`FieldFit`) | Every pasture, plantation and grain search | Adds the ground of the farm's reach that no other producer works, up to 11 grain or 26 plantation fields, and a processor whose reach covers the site | The minimum fields are unchanged, so marginal sites still count |
| Replaced services (`drop_replaced_service`) | Every house a chapel or school serves has the church or college. A fire station qualifies only when fires are disabled. | Removes the building and reopens the house search. The planner orders no other while that holds. | One uncovered house keeps its service. New pioneers on the reclaimed site would need fire protection even if every current house had reached citizens. |
| Industry for housing (`reclaim_industry`) | The mature capital has no house site left, is not heading for debt, and a consumer good's store is full although the capital makes less than it uses, with the other cities' surplus above its coming demand and proof of supply (below) | Pulls down that good's producer on house land | Never food. Raw materials and building materials have no consumer demand, so they stay too |

## Proof of supply

`made_elsewhere` keeps the capital from building a producer, and `reclaim_industry` pulls one down. A full store and a surplus in other cities no longer suffice. By the city's goods ledger, own ships must have landed at least the inhabitants' whole demand over the last hour, less what ships took away, with a landing in each half hour. Stranded stock, one big load, a route that stopped, or less than an hour of records all fail (unit test). Local output does not count towards it, so a workshop that covers part of the demand usually stays: cautious on purpose.

## The district from the first market, 31 December

The player confirmed the layout and its timing, and it replaces the rules below that waited for the chapel and for 48 houses. **What follows is the intended layout and what unit tests show.** Two games of `101e8b73` and two of `c7114ff9` ran with the early layout. The paired games below cover the whole final version. An earlier, simpler plan from the founding delayed the chapel ([next section](#when-to-reserve)); the effect of this layout alone on the chapel's date is unknown.

**Layout.** A centre of 8 × 6 and up to four blocks of 5 × 6, one across each of the four road crossings at its corners. Each can be turned. The planner compares the places about the first market by the roads and services already there, the ground its roads need and the number of blocks that fit.

| Plot | Places, unturned |
|---|---|
| 8 × 6 | Church at 0,0, the room below it for a cathedral (with the church's own ground, 4 × 6 tiles), bath house at 4,0, theatre at 4,3 |
| 5 × 6 | Chapel at 0,0, gallows at 2,0, fire station at 3,0, university at 0,1, doctor at 3,2, school at 0,4, tavern at 2,4 |

- **Every building of a plot has a side at the plot's edge**, whatever is built first. Nothing is built for the plan's sake: each service is ordered as before, when the town needs it.
- **The plan stays.** It is saved with the city (AIST version 34, [format](../formats/o1602-chunk.md)). Buildings that come and go do not move it, nor does the computer's hourly new start. A town that is lost or founded anew plans afresh. A town of an older save plans once, on the ground it finds. An older Open1602 skips the computers' state of a save that holds a plan.
- **Roads.** The four lines around a plot stay free of buildings. They are laid a side at a time when the town asks for roads, and beside a service when it is built. Not all at once: the opening gold goes to houses.
- **Spare ground.** A place whose service reaches the whole plot from elsewhere is free for houses. The cathedral's room is kept in the first centre only. The AI builds no cathedral.
- **Sprawl.** When the search for a service finds no site that reaches enough houses without it, the town adds a block, or a centre for church, bath house and theatre, where it does. It prefers a crossing of a standing plot, so that they share roads. This starts with the first full district (48 houses, citizens) and does not wait for the first centre to be finished. A chapel adds nothing.
- **Other buildings.** A plot's ground, the cathedral's room included, goes to another building only on the last search before its slot is given up, and only if that search finds no site off the plots. A forester then takes open ground and plants its trees there before it takes a plot with trees. Its hut keeps off the plots, but the trees it works may stand on one until something is built there: kept off with their whole circle, the foresters made about half the wood in the first 20 minutes.
- **Cramped land.** The plan takes fewer blocks or none, and houses, farms and workshops use the plots on that last search, as before.

**Roads to houses.** The player: "all houses should be connected by road so the fire brigade and doctor can reach them". The fire crew walks on roads alone and enters a building over its sides, never a corner. The doctor also crosses open ground. The second row of houses, one lot behind the road, had no road by design, so the crew never reached it. In the unit test's 40-house town, 17 houses of the Settler stand that way and none of the Industrialist's.

- A road counts only if it leads to a market or the Kontor.
- Where the best road end leads onto land the city does not hold, the town goes on to its next best end. Before, such an end used up every try and laid nothing.
- New roads come first. A lot that needs its own way, outside a [block begun](#blocks-begun-come-first-31-december), comes after those beside a road, and the way is laid before the house. A town without room for the plots takes it only on the last search, as such ways use up its few lots (13 houses instead of 19 in the test's narrow town). If that fails, no house is built and the town tries again.
- In the tests' cramped towns this costs a few houses against the Settler, which builds without roads: 38 for 41 and 19 for 21.

**Seen in two games of `101e8b73`** (seed 17 for 180 minutes, one giant island), from their logs and town listings:

- The plan was lost at each hourly new start: seed 17 planned another one at 3,789, 7,204 and 10,803 s. Fixed after that commit. The game of `c7114ff9` on seed 17 planned once, at 219 s, and kept that plan for its 180 minutes.
- On the giant island foresters took a block at 122 and 775 s and the centre at 1,206 s, each on a last search. In the three searches before the first one, no road was laid. Fixed after that commit.
- Every house stood at the road network of a market. That does not mean the crew or the doctor got there. This page said so at first (32 of 32 and 19 of 19 for the crew, 50 of 50 for the doctor), from a script that only compared road networks. The probe below shows it was wrong for seed 17.

**Who the crew and the doctor get to: `101e8b73` and `c7114ff9`.** Neither ever leaves the circle about its own station, so a house at a road of the town and inside the circle can still be out of reach. A probe of the saved towns ran the engine's own `PathFinder` from each station to each house, one house at a time, by the same rules as `Logistics::find_disaster`. "In the circle" counts a house if one tile of it lies there, "reached" if a way exists that stays inside.

| Town | Houses | Fire: in the circle / reached | Doctor: in the circle / reached |
|---|---|---|---|
| Seed 17, 180 min, `101e8b73` | 67 | 21 / 12 | 51 / 37 (two doctors) |
| Seed 17, 180 min, `c7114ff9` | 50 | 24 / 24 | 24 / 24 |
| Giant island (7/0), 120 min, `101e8b73` | 40 | 38 / 38 | 40 / 40 |
| Giant island (7/0), 120 min, `c7114ff9` | 40 | 34 / 33 | 34 / 32 |

- Seed 17, `c7114ff9`: 26 houses had no station at all. The second fire station was ordered at 10,801 s, right after an hourly new start, on an island with 1,763 tiles of land.
- Giant island, house at 440,66 (pioneers): neither gets there. The road at its side lies outside both circles. One tile of forest, 441,68, parts it from the street inside.
- Giant island, house at 463,56 (citizens): the doctor does not get there. Its road is outside the circle, and on the inner side stands a closed block of houses. No road can help, only a nearer doctor.
- The probe covers one moment and one trip to one house. It says nothing about how long the way takes, or about a crew already out that goes on from one fire to the next.

**Changed since, after `c7114ff9`.** The table above predates these changes. The paired games below include them. A script that repeats the search on the listing of the giant island's town gets the probe's numbers and finds the one tile at 441,68 for both the crew and the doctor, and no way to 463,56.

- *More fire stations (`fire_gaps`).* While at least six houses (the slot's `min_houses`) lack a station, the town may order another, also below 2,000 tiles of land and without waiting for the hourly new start. The stage orders, costs, the guard after failed searches and switched-off fires decide as before.
- *A road for the crew and the doctor (`response_road`).* The town's survey lays the fewest road tiles, at most seven, that bring a station's figure to one more house in its circle. They stay inside the circle and off the plots, and the town must be able to pay for all of them. Where the figure already gets there, nothing is laid.
- *Houses nobody gets to.* Where no such road helps, a house counts as one without a station: for the fire crew every house, for the doctor only those the plague can break out in, from eight on as before. Another station counts it only at a site whose own figure gets there.

Tests: "orders another fire station once enough houses lack one", "lays the short road by which its fire crew and doctor get to a house", "counts a house its crew cannot get to as one without a station" and "the middle house of the Industrialist's block counts as served only where the crew gets through". Each failed before its change. Controls: five houses, seven for the doctor, no gold, a failed slot, no fires, water or a plot in the way, no site, the other characters, and for the order of stations the original's computers.

**Limits.**

- A few unreached houses alone, like the one at 463,56, still bring no second station: the thresholds decide.
- A plot's place without a road yet does not count towards unreached houses, and the town adds no plot for them. Only a site beside the roads helps there.
- The way is at most seven tiles. Farther houses of older saves stay without one.
- Shut-in houses of older saves stay shut in: nothing is pulled down.
- Two markets with separate road networks both count, so a station at one need not reach houses at the other.

## Blocks begun come first, 31 December

The player asked why the town at minute 120 of a Gigantes game (island 7, 39 houses) did not close the road round a block and build its eighth house.

**Paired games, 600 minutes.** The final version `c1b3bd3e` includes the blocks, fire stations, roads and the change to where foresters can plant trees. On 15 fresh starts it averaged 1,041 residents against 1,012 for `75fbe100`. No town lost over 30% of its peak, against two. On the 20 starts used while tuning, it averaged 1,053 against 1,177, a difference that was not significant. One town lost over 30% of its peak, against none. These games show no growth gain.

**The case.** Block 459,70 to 464,75: seven houses, the middle lot free, the lot below it open, and the road missing along that side. A trial on a copy laid six tiles for the side and two through the opening for 40 gold. The engine then took the house, once the town had the wood, and its pathfinder reached all eight houses from the fire station and the doctor.

**Why the town left it.**

- `search_houses` scored a lot that needs its own way 0 until the last search, and then divided the score by the length of the way. Any lot beside a road came first.
- The rules for blocks started at 48 houses and the citizens' stage. Below that nothing kept the opening, and a house could go into it.
- The town also lacked wood: 1 t in store, 3 t for a house. That limit stays.

**The rule now** (`house_block`), from the first house of a block on:

- A block counts if a house stands on one of its nine lots and at most seven tiles of the road around it are missing, which is one side. It is read from the tiles about a site each time and nothing is saved.
- Its open lots come before every other site, the fullest block first. The first house there brings the missing road, and the middle house the way through the opening.
- Houses stand on the lots, not across them, and none takes the last way to the middle.
- Other buildings leave the middle lot, the missing road and the last opening alone until the last search before their slot is given up. A farm's fields count too.
- No road is laid unless the town has the goods for the house, and its gold pays road and house and stays above what houses leave in hand (`stage_gold(1000)`).

**Tests.** "completes its block of houses before it builds elsewhere" (the block above in a town of seven houses, a street with free lots nearby, the opening on each of the four sides), "fills a block it has begun to eight houses, each at a road", "keeps the opening of its block free". All three fail on `7ded4001`. "lays no road for a block it cannot complete and builds elsewhere" holds the controls: 1 t of wood, 200 gold, water, a building, a plot or a farm's ground on the missing road, and the other four characters.

**A block can still stay unfinished** where

- more than seven tiles of its road are missing, or one of them cannot be laid. This holds even if the middle could be reached from another side;
- its houses do not stand on the 3 × 3 lots, or its roads lie further apart. Below 48 houses the town's style sets that distance;
- a lot lies out of a market's reach, on a farm's ground or on a plot, or from the district stage on has no room for a chapel near it;
- another building took the opening on its last search, or stood there before;
- wood, tools, food or gold are short, or the town wants no more houses;
- all its lots are taken and only a side of its road is missing: no house needs that road, so it is not laid.

A town keeps its farms' ground only from its twelfth house on, as before, so a smaller one may lay a block's road there.

## When to reserve

**History, replaced on 31 December.** The interview reserves the service sites before the first houses. The code departed from it and waited for the first chapel, because a plot kept from the founding delayed the chapel. Six games of 60 minutes, 2026-12-28 (five computers, level 2, phase 0, one game each). Until its chapel the later variant is the town without a plot, so it is also the control:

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

## Farm fields and block openings, 30 December

Two defects against the rules above, both fixed, on base `505809b4`. Evidence: 600-minute replays of seeds 3 and 19 (phase 0, five computers, level 2) with added log lines, and the existing 600-minute saves of seeds 1 to 6, 17 to 19 and 21 (seed 7 had fallen). **One game per seed and version shows the mechanism, not a gain.** The [paired comparison](#paired-comparison-on-ad3b1b03) came out neutral.

### Farm fields took the plot on the first search

- **Seed 3.** The woodcutter at 7,32 took the plot 11,25 to 16,32 (built 6,592 s, loss logged 6,662 s). Its reach is 3 tiles and covers 11,31 and 11,32. The chapel ordered in the same second is not the cause: it stands at 19,30, off the plot. This confirms the trace in `selling-trips.md` (commit `881ee601`) and adds that it was the slot's **first** search, not its last.
- **Cause.** `spare_service_land` lowered the score of a farm whose fields reach into a plot, but asked `keeps_for_services` about the building's own tiles only. Such a site scored 1 instead of 0 and won wherever nothing else scored, before any new road was tried. Of five such sites in the two replays, three were taken on a first search.
- **Fix.** The fields count too. The last search before the slot is given up still takes the site. So does a farm that is being moved, because it has one search only and is pulled down without a site.

### A workshop filled a block's opening

- **Seed 19.** The block 31,39 to 36,44 had eight houses. At 30,442 s an ore smelter went into its opening at 35,41 and shut in the middle house at 33,41. `shuts_in` was asked for houses only.
- **Fix.** `search_workshop` asks it too, for workshops of 2 x 2 tiles. A site that shuts in a house or a free lot is left for the last search.

A doctor or fire station in the opening was left allowed then, as its own figure starts from the building and reaches the house beside it. Since 31 December it waits for the last search too, because the middle house needs its road.

### Replays with both fixes

| Seed | Version | First core plot lost | Church | Houses, residents of the capital at 600 min |
|---|---|---|---|---|
| 3 | before | 6,662 s | none | 44, 633 |
| 3 | after | 8,195 s, to a tobacco plantation at 14,30 on its last search | none | 44, 606 |
| 19 | before | 9,387 s | 16,097 s, off the plot | 66, 1,189 |
| 19 | after | 11,272 s, after a spice plantation at 37,26 on its last search | 20,807 s, off the plot | 52, 1,096 |

The plots last longer (about 25 and 31 minutes), but **no church came onto one, and both games ended with fewer residents**. Two games cannot tell that from noise. No building shut in a house after the 48th house in the later replays, against two before.

### Paired comparison on `ad3b1b03`

**Neutral. No regression is shown, and neither is the intended benefit.** Keep the change as a correction of the rule, not for its numbers.

Control `ad3b1b03`, candidate `cd0aaa83` (the same change cherry-picked, nothing else), built separately. Seeds 3, 17, 18 and 19 at phases 0, 300, 600 and 900, five computers, level 2, one Industrialist, 600 minutes. All 32 games ended normally with the same seats in each pair. In 5 of the 16 pairs the change never mattered and the savegames are identical. Data: `measurements/bench/town-plan-pairs.csv`.

| Industrialist, 16 games | Control | Candidate |
|---|---|---|
| Residents, mean | 1,012 | 1,092 (+80 ± 79) |
| Gold, mean | 75,101 | 87,872 (+12,770 ± 19,400) |
| Collapsed (residents below 70% of their peak) | 1 | 1 (the same game, identical save) |
| In debt | 1 | 1 |
| Games with a church at the end | 14 | 13 |
| Churches that touch ground once kept for one | 5 | 3 |
| Houses with a building on every side, of all houses | 47 of 1,130 | 46 of 1,150 |
| Blocks with seven or more houses, and those with a shut-in house | 13, 11 | 12, 8 |

- **Residents.** Six pairs went up and five down. Without seed 3 phase 0 (+1,023) the mean is +17 ± 52. The largest loss is seed 19 phase 300 (−465).
- **Plot.** Of the 11 pairs that differ, the first core plot lasted longer in six, shorter in two (seed 3, phases 0 and 600) and as long in three.
- **Church.** First ordered earlier in six pairs and later in five. No more churches came onto a plot.
- **Openings.** Three blocks with a shut-in house hold a workshop in the candidate, two in the control. Whether those workshops came before the 48th house or on a last search was not traced, so the games do not show that the opening rule helps.
- **Worst case.** Seed 18 phase 900 has two churches in the control and none in the candidate, which ordered one 38 times from 19,339 s on without building it, with 107,429 gold in hand. Traced and fixed [below](#38-church-orders-without-a-church).
- **Other computers.** 9 of 64 collapsed in the control, 11 in the candidate (6 new, 4 gone).

Sixteen pairs on four seeds cannot rule out an effect of about 150 residents either way.

### 38 church orders without a church

**The search missed the places that were there. Fixed for the church.** Seed 18 phase 900, candidate `cd0aaa83`, replayed with log lines only (identical savegame).

- **Not a missing resource.** Gold, wood, bricks and tools were there at every order. The orders are seven attempts between 19,339 and 34,367 s; in each the search ran two or six times and found nothing.
- **What was rejected.** Nothing: every search ended without a single candidate. Yet a church fitted beside a road at 28,40 with 25 houses in reach all along (16 are needed), and from 30,647 s at 20,10 with 48.
- **Why.** `gen_sized` offers only places whose whole side lies along one straight run of road. The place at 28,40 spans the bend at 31,43, the one at 20,10 reaches past the road's end at 19,11.
- **Control.** It could pay at 13,441 and 14,651 s and found a place along a run both times (55,12 and 14,26). The candidate was held back, mostly by gold, materials and the merchants' goods, until 19,339 s. By then no such place was left, and 68 houses of content citizens waited to the end.

**Fix.** On its last search before the slot is given up, the Industrialist's church takes any place with a road along part of a side, if the runs offered none with enough houses. A road that meets only its corner does not count: figures never enter a building over a corner (`kEntrySteps`), and `join_path` lays roads by the same rule. The 16 houses still count, more roads are still tried first, and the plot of another service still comes last. This follows the player's rule to place services individually where terrain forces it ([playbook](playbook.md#residential-growth)).

**Cost.** The first version (`25fae5c2`) looked at the whole island in one call and accepted a corner. Now the search goes on where the last step stopped, as the wide mine search does: a step looks at no more than 1,024 tiles and stops once 32 places were tried. It covers only the land from which a church reaches a house without one, and ends at once where fewer than 16 such houses are left in the city.

| Seed 18 phase 900 | Control | Candidate | First version | Bounded search |
|---|---|---|---|---|
| Churches at the end | 2 | 0 | 1, at 28,40 | 2, at 28,40 and 20,10 |
| Church orders | 2 | 38 | 32 | 16 |
| Merchants' houses in the capital | 12 | 0 | 25 | 37 |
| Residents | 1,176 | 1,160 | 1,414 | 1,534 |
| Gold | 25,646 | 112,642 | 78,406 | 74,524 |

The first church is ordered at 19,340 s in both versions. The search now takes a few steps longer, so the games part after it, and the difference between the last two columns is chance, not a gain. In the first version's game no place reached 16 more houses (at most 11); in the bounded one 20,10 did, and the last order, at 23,463 s, built the second church.

One game shows that the rule works, not how much it brings. The paired games of the final version do not isolate this change. Two unit tests cover it: "the Industrialist's last search puts a church at a bend of the road" (controls: Settler, an earlier search, 15 houses, a road that meets only corners) and "the church's search beside the roads goes a few tiles a step and ends without a site" (two groups of houses too far apart, and too few houses). Both fail with the first version.

**Left open.** Bath house, theatre, tavern, school and college use the same search and may miss places the same way; that was not seen in a game, so they are unchanged. The other computers' churches are unchanged too.

### Finished blocks in the ten saves

- Strict blocks (6 x 6 tiles, road on all four sides) are rare: two with eight houses, on seeds 5 and 19. None has nine.
- Seed 5, block 40,28: the free lot is the middle one, so every house stands at a road.
- Seed 19, block 31,39: a chapel and the monument stand in the opening in this older save. One tile is left, with no way to the road.
- Every house of both blocks has a chapel or church, a doctor and a fire station in reach.
- Of 601 houses in the ten capitals, 18 have a building on every side and 5 more only a closed-off patch. No house lacks a chapel or church, 22 are out of a doctor's reach and 15 out of a fire station's.
- In the two replays before the fix, 20 of the 22 logged shut-ins happened while the rule did not apply: before the 48th house or in a smaller town.

### Tests

"a farm's fields reach into the Industrialist's reserved centre only on the last search or a move" and "a workshop takes the opening of the Industrialist's block only on its last search". Both fail without their fix, both have the Settler as control.

### Gaps

- A chapel, the monument or a castle could still fill an opening (seed 19: castle at 45,25, house at 45,27, 15,180 s). Only the workshop was changed. Since 31 December a [block begun](#blocks-begun-come-first-31-december) keeps its opening from the chapel and the monument too.
- Seed 3's capital stays at 44 to 47 houses, so the block rule hardly ever applies there.
- A field's reach is tested as a square, so a site whose round reach just misses the plot also waits for the last search.

## Left open

- One church on its plot in three whole bench games. How often it happens over all 64 is not known.
- Houses, workshops, farms and markets may still take the plot on their last search, on seed 18 within twenty minutes of the 48th house, on seed 3 at 8,192 s.
- The paired games include the monument change. Its separate effect is unknown.
- The [64-game comparison](behaviour.md#final-integrated-run-at-b1ec3c23) tests the whole candidate, not the town plan alone.
- Two of the six 600-minute games of `010c09d3` reached 48 houses (60 and 55), so corners, seven-tile roads and open blocks hardly ran.
- `reclaim_industry` never triggered in a replayed game. It is covered by its test alone.
- The paired games include the fire stations, roads and counting added after `c7114ff9`. Their separate effects are unknown.
- Not built: moving a church out of the way of a cathedral (the AI builds none), ornaments, a doctor put directly in a removed fire station's place, and rebuilding an established district in sections.
- The processor bonus measures distance, not the walk along the roads.
