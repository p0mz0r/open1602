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

## Left open

- The short comparison does not establish effects on collapses, guard availability or tick time.
- The fleet target still counts full runs only, and an idle ship too weak for a danger still stops the order of a new one.
- A home city that is short itself but cannot be reached now lets the ship serve another city meanwhile. Built, but without a test of its own.
- The planner does not read `cargo_wait`: it may still build a farm for a good that only waits for a ship.
- The picked ship is the one with the fewest cannons, not the nearest or largest.
