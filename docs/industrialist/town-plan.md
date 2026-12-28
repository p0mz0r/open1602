# Town plan, farms and redevelopment

2026-12-28, on `43b41e2b`. Industrialist only. Everything is derived from the map and nothing is saved. Unit-tested; the games below are a mechanism check (six seeds, one phase) and prove no gain.

| Behaviour | Trigger | Action | Exceptions |
|---|---|---|---|
| Reserved plots (`service_areas`) | The growth capital has 48 houses and the citizens' stage, and its centre lacks a service | Keeps 8 × 6 tiles for church, bath house and theatre and up to four corners of 5 × 6 for the small services, near the growing district. Roads stop before them; houses, workshops and farms go there last. Services prefer their plot unless a site elsewhere reaches more than a quarter more houses | No open ground outside the work circles: fewer plots or none, and the usual search along the roads. A service the centre has releases its plot |
| Open blocks (`shuts_in`) | Any Industrialist town with 48 houses and the citizens' stage | Roads seven tiles apart (6 × 6 between them). No house where it would shut in itself, a neighbour or a free lot, so a full block has eight houses and an opening | The opening stays open ground, or takes a doctor or fire station found by the normal search. No road is laid into it |
| Farm sites (`FieldFit`) | Every pasture, plantation and grain search | Adds the ground of the farm's reach that no other producer works, up to 11 grain or 26 plantation fields, and a processor whose reach covers the site | The minimum fields are unchanged, so marginal sites still count |
| Replaced services (`drop_replaced_service`) | Every house a chapel or school serves has the church or college; no house of the city can catch fire (no pioneers or settlers, or fires off) | Pulls the building down and reopens the house search. The planner orders no other while that holds | One house without the better building keeps it |
| Industry for housing (`reclaim_industry`) | The mature capital has no house site left, is not heading for debt, and a consumer good's store is full although the capital makes less than it uses, with the other cities' surplus above its coming demand | Pulls down that good's producer on house land | Never food. Raw materials and building materials have no consumer demand, so they stay too |

## What the games changed

Planned from the founding, as the interview describes, the first houses spread over more markets, the first chapel came later and the Industrialist grew far less. The plan therefore waits for the first full district. Residents of the Industrialist's seat, five computers, level 2, phase 0, seeds 15, 16, 17, 18, 19 and 21:

| Arm, 240 minutes | Residents by seed | Sum |
|---|---|---|
| Base | 246, 648, 662, 175, 690, 439 | 2,860 |
| Whole plan from the founding | 481, 214, 481, 269, 231, 346 | 2,022 |
| Farm sites and redevelopment, no plan | 203, 518, 633, 358, 703, 394 | 2,809 |
| Open blocks and redevelopment alone | 457, 409, 520, 355, 190, 319 | 2,250 |
| Seven-tile roads and redevelopment alone | 236, 608, 440, 425, 329, 318 | 2,356 |
| **Committed** (plan from 48 houses) | 203, 518, 633, 358, 703, 394 | 2,809 |

At 600 minutes: base 16, 1,356, 1,715, 1,237, 742, 670 (5,736), committed 168, 876, 1,723, 1,252, 1,428, 0 (5,447). Seed 15 fell in both arms. On seed 21 a rival holds the capital's island at the end; the log was not traced further. Six chapels and fire stations were pulled down in three games.

## Left open

- Only two of the six games reached 48 houses (60 and 51), so the plots and blocks hardly ran. They need a start on a large island, and the whole change needs the 64-game bench against the bar of 9.
- `reclaim_industry` never triggered in these games. It is covered by its test alone.
- Not built: a road into a block's opening, moving a church out of the way of a cathedral (the AI builds none), ornaments, a doctor put directly in a removed fire station's place, and rebuilding an established district in sections.
- The processor bonus measures distance, not the walk along the roads.
