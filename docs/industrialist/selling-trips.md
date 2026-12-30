# Selling trips, and public buildings built and torn down in a loop

2026-12-30. Both changes are **merged** on `p0mz0r/industrialist-fidelity`. They apply to the Industrialist only.

## The church plot on seed 3

A forester at 7,32 (ordered at 6,592 s) stands so close to the reserved plot 11,25 to 16,32 that its work circle and trees reach into it. The loss was logged at 6,663 s, when a chapel was planned. This is inferred from the positions; the forester's radius was not checked. The island is crowded, giving land to wood and food is the documented fallback, and protecting plots from farm fields was dropped earlier. No code was changed.

## Build and tear-down loop

In 12 logged games of 600 minutes the Industrialist tore down 72 of its own public buildings, among them one bath house 24 times (seed 5) and one tavern 16 times (seed 2). The budget that buys a building counts trade income; the tear-down (`shed_public`) looked at taxes minus costs only. A computer that lives on tools sold bought a building and tore it down again.

**Change.** The Industrialist's tear-down now counts the same earned income as the purchase.

| Variant, 12 games | Tear-downs | Result |
|---|---|---|
| Before | 72 | |
| Buy only what taxes carry | 18 | Residents −97 ± 88, church later or never on some seeds. Dropped |
| Look 30 minutes ahead | about 94 | Dropped |
| **Count earned income** | **12** | Residents −6 ± 25. Gold at minute 600 −28,291 ± 16,761. Kept |

80 paired games of 1,200 minutes (`measurements/bench/teardown-income.csv` against `last-wood.csv`):

| Industrialist | Before | After |
|---|---|---|
| Collapsed, of 80 | 7 | 5 (1 new, 3 gone) |
| In debt | 7 | 5 |
| Without residents | 3 | 2 |
| Residents | 1,073 | 1,097 (+24 ± 31) |
| Median gold | 304,772 | 312,689 |

Neutral within noise. The new collapse (seed 17 phase 750) is not traced. The other computers use the same tear-down rule and probably share the loop; that was not checked.

## Selling trips

The player sells alcohol, tools and bricks by ship at other players' Kontors, and never ships.

| Behaviour | Trigger | Exceptions |
|---|---|---|
| An idle ship takes surplus tools, alcohol and bricks to another player's Kontor (`selling_trip`) | At least 10 t that the home city can spare; the buyer asks for the ware at no less than the home price, has room and gold, and a trade treaty is signed | Supply runs go first. No warships, ships for sale, damaged ships, unsafe routes or ports, natives, or enemies. One own ship per buyer |

It takes the trip with the most gold per second.

12 logged games of 600 minutes: 19 to 104 trips a game, the first at minute 46 to 141. Gold at minute 600 38,131 to 99,379 (+61,248 ± 14,015), residents 963 to 1,083 (+120 ± 83), tools made +630 ± 235 t.

80 paired games of 1,200 minutes (`measurements/bench/selling-trips.csv` against `teardown-income.csv`):

| Industrialist | Before | After |
|---|---|---|
| Collapsed, of 80 | 5 | 8 (7 new, 4 gone) |
| In debt | 5 | 6 |
| Without residents | 2 | 2 |
| Residents | 1,097 | 1,055 (−42 ± 48) |
| Mean gold | 328,292 | 397,559 |
| Median gold | 312,689 | 400,670 |

The four other computers collapse less often (67 to 49 of 320). The cause was not looked into.

### The seven new collapses

Replayed with the log:

| Game | What happened | Trips during the decline |
|---|---|---|
| Seed 17 phase 150, seed 4 phase 300 | Sudden fall with enemy forces off the island. Seed 4 had soldiers in the city and 50,000 gold unspent; on seed 17 a landing is likely, not confirmed | |
| Seed 17 phase 300 | Alcohol, tobacco and spices gone, then food | 0 |
| Seed 20 phase 900 | No alcohol or tobacco; supply ships wait for dangers at sea | 4 |
| Seed 4 phase 450 | Debt, goods run out, supply ships wait for dangers at sea | 0 |
| Seed 7 phase 150 | No cloth, cargo finds no ship, enemy fleets | 0 |
| Seed 7 phase 900 | Food and goods run short, enemy fleets | 1 |

Trips had nearly stopped before every slow decline, so they are not its direct cause. Over the whole game 5 to 13% of the "no ship" lines of four of these games fell while a ship was out selling, but 84 of 189 on seed 20 phase 900, which made 148 trips. An indirect effect is not excluded.

**Reading.** More gold, no gain in residents, and three more collapses, which is within noise but in the wrong direction. Merged because the player sells this way, not for the numbers. If collapses stay high in the next comparison, look first at trips that keep the last free ship from a supply run.
