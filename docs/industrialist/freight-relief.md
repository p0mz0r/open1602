# Emergency freight

2026-12-28, on `43b41e2b`. **Status: built and unit tested, no games run.** Whether it lowers the collapses (bar: 9 of 64) is not measured. Improved Industrialist only; no new saved state or rule; the 5 t reserve and the ten minutes are the existing values. Code: `ai_logistics.cpp`.

A good is **critical** for a city when its people use it and it lasts less than ten minutes (`cargo_critical`, the existing `kHomeFirstMinutes`). Building and raw materials never are.

| Decision | Before | Industrialist now | Exceptions |
|---|---|---|---|
| Small free cargo | A donor with people kept 20 t and more, and a run needed 10 t beyond that: 15 to 29 t of alcohol could lie in a colony while the capital had none | With no full run to be had, a run from 3 t. The donor keeps 20 minutes of its own use, at least 5 t (`relief_spare`) | A home city that makes too little gives nothing |
| Size of the run | At most half the holds per good | All free holds, still only up to what the city needs | Half while another own city is critical and nothing sails for it |
| Way round for a second good | Skipped for urgent food only | Skipped for every critical good whose stock would not last | A supplier on the way, or stock that lasts |
| Failed pickup | An empty ship on its way back counted as a delivery, except for food | Does not count for any critical good | |
| Danger off a city that is not the home | The ship loaded, sailed and turned back | It does not load; the strongest free armed ship that outguns the danger goes (`relief_ship`) | A guard stays while a danger is near it; not for materials alone |
| Most urgent city closed off, or without a run for another reason | The ship tried the home city only | It tries the next needy city, most urgent first, each once at most, the home city too (`supply_destination` with the refused ones, `relief_route`) | One run per pass, as before. A city that lacks nothing gets none |
| Cargo of a ship that turned back | Went home with the ship | Urgent goods are left at the safe port once a `relief_ship`'s run has booked them there: what that run and other runs load, and the port's own reserve, less what the port holds. The rest stays aboard, counted over all holds of the ware (`relay_cargo`, `hand_over`) | Stays aboard when nobody can go on, the way is clear again, the port would eat it or the run loads elsewhere. Other goods always stay aboard |

**Planned relays are not built.** They need more ship time for the same goods: 64 s against 42 s direct in the [fixture](food-and-freight.md#direct-trips-second-pickups-and-relays). The port relay above serves the case where the direct way is closed to the ship.

**Diagnosis.** `cargo_wait` says why a critical good does not come: none held, kept where it lies (any stock, also under the 5 t reserve), booked, no ship, danger, held up aboard, sailing or ready. With `O1602_AI_LOG=1` each change is a line `cargo: ware 14 for city 3/0: no ship`. Only the log uses it so far. It works on a copy of the computer's record, because its queries add ship notes, which are saved. Half an hour of supply in the test ends in the same state hash (`ec54321f160af57a`) with and without the log.

**Tests.** `o1602_tests --no-data "Industrialist"`: eight new cases, and `"leaves the game as it is"`, with triggers, exceptions and the Settler (small runs also Trader and Aggressor) as control. The recorded freight fixtures are unchanged.

## Foreign purchases

The Industrialist checks the same spendable gold as the fleet before choosing a partner. The second pickup uses what remains after the first. A normal run must still pay for its minimum load. The existing smaller emergency minimum applies when appropriate. Free goods and transfers between owned cities remain available. Money and stock can change before arrival.

On seed 17, phase 0, seat 0, the log recorded 16 spice orders between seconds 6,500 and 7,720 at `eeee439e`. At second 6,600 the treasury held 736 gold, below the 1,000 reserve. With only the purchase check changed (`6bdc0262`), one spice order remained in that interval. Both games reached 172 residents at minute 150. These are orders, not measured cargo deliveries.

## Own tools before the free trader's

**Cause.** Seed 17's capital sold 40 t of tools between minutes 120 and 150 while its outpost bought 29 t between 110 and 150. Two rules left no surplus to ship, and a third kept the ship away:

- A donor gave tools only from 38 t on (28 t reserve and a run of 10 t). The capital sold everything above 30 t once it held more than 38 t.
- A colony without people got no run of its own after its first farm. Tools came only with a ship that loaded at the capital on its way to fetch something.
- The ship was not returning to the outpost. With no job it patrolled the capital's island, so its next run started away from the Kontor and took nothing along (log: `ship 1 is not at city 19/0`).

**Now**, for the improved Industrialist and a colony without people or toolsmith (not a timber outpost):

| Decision | Rule | Limit |
|---|---|---|
| Run | An idle ship brings what the colony would bid for (up to 12.5 t), from own cities only | After every good that runs out within ten minutes. From 3 t. The donor keeps 20 t, its tool floor and its planned buildings, and gives a small run only if its stock did not fall in the last ten minutes |
| On the way | A ship that loads at the capital for the colony takes these tools along, also from a small surplus | As above |
| Sale | The city that makes tools keeps what such colonies lack beside its usual reserve | Not if a danger closes the port to every ship, nor once the colony was short for 15 minutes on end |
| Purchase | The colony stops bidding once a ship under way covers its target | It bids on while that ship is empty and the next building lacks tools, when the load is too small, and when the ship turned back |

**Two paired games**, 240 minutes, phase 0, same settings as the [recorded ones](behaviour.md#tool-trade-after-the-housing-and-mine-changes). Rebuilding `ba9b598a` gave both recorded save hashes. Gold and tonnes count from the first sample with output (minute 80 and 100), shipments and residents over the whole game.

| | Seed 17 before | Seed 17 now | Seed 19 before | Seed 19 now |
|---|---|---|---|---|
| Capital sold / bought, gold | 2,800 / 1,575 | 700 / 1,400 | 1,400 / 3,360 | 1,400 / 1,050 |
| Outpost bought, gold | 5,390 | 3,045 | 2,520 | 1,820 |
| Net tool trade, gold | −4,165 | −3,745 | −4,480 | −1,470 |
| Tools shipped to the outpost, t | 14 | 75 | 14 | 26 |
| Tools the outpost built with, t | 53 | 96 | 34 | 42 |
| Supply runs | 65 | 66 | 75 | 79 |
| Residents at 240 min | 435 | 452 | 574 | **483** |
| Gold at 240 min | 1,991 | 1,021 | 368 | 410 |

Seed 17's outpost built with 43 t more, so its net gain in gold is small. Seed 19 ends with 91 fewer residents. One game each cannot tell whether that comes from this change. Its capital's smith made nothing from about minute 190 to 210. Before the change it stopped for about ten minutes at the same time.

**What it still buys.** Most later purchases fall into times when the capital was short itself or its smith stood still. They are the imports meant to stay.

## Left open

- The short comparison does not establish effects on collapses, guard availability or tick time.
- The fleet target still counts full runs only, and an idle ship too weak for a danger still stops the order of a new one.
- A home city that is short itself but cannot be reached now lets the ship serve another city meanwhile. Built, but without a test of its own.
- The planner does not read `cargo_wait`: it may still build a farm for a good that only waits for a ship.
- The picked ship is the one with the fewest cannons, not the nearest or largest.
- Colonies with people but no toolsmith keep the older rule: a run once they hold less than 5 t, no hold on sales and no pause of their purchases.
- The hold on sales checks dangers at both ports only, not the way between them.
- A ship called from its patrol to fetch a colony's goods still sails there directly, without tools.
