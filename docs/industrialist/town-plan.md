# Town plan, farms and redevelopment

2026-12-28, on `43b41e2b`. Industrialist only. Everything is derived from the map and nothing is saved. Unit-tested; the games below are a mechanism check (up to six seeds, one phase) and show no gain.

| Behaviour | Trigger | Action | Exceptions |
|---|---|---|---|
| Reserved plots (`service_areas`) | The growth capital has a chapel or church, and its centre lacks a service. Corners join from 48 houses and the citizens' stage on | Keeps 8 × 6 tiles for church, bath house and theatre, 10 tiles from the middle of the market built first; later up to four corners of 5 × 6 for the small services. Roads stop before them. Houses, workshops, markets and other buildings take them only on the last search before their slot is given up; farms also avoid them with their fields. Services prefer their plot unless a site elsewhere reaches more than a quarter more houses | Fewer than 336 tiles of town land about the market, or no open ground outside the work circles: no plot, and the usual search along the roads. A service the centre has releases its plot |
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

## Left open

- The integrated candidate needs a 64-game comparison with matching character assignments. The earlier 9 collapses in 64 games used different seats.
- No game shows a service built on its plot. On seed 17 no plot fitted once the chapel stood.
- Two of the six 600-minute games of `010c09d3` reached 48 houses (60 and 55), so corners, seven-tile roads and open blocks hardly ran.
- `reclaim_industry` never triggered in a game. It is covered by its test alone.
- Not built: a road into a block's opening, moving a church out of the way of a cathedral (the AI builds none), ornaments, a doctor put directly in a removed fire station's place, and rebuilding an established district in sections.
- The processor bonus measures distance, not the walk along the roads.
