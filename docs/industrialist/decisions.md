# Industrialist decisions: plan

[Implementation plan, step 5](implementation-plan.md#decisions-at-each-strategy-review) · [Playbook](playbook.md)

Planning only, from the code at 7c43ed98. The Industrialist (`character::kIndustrialist`, 5) still decides as Settler everywhere except growth scope and the capital tool chain (`character::decides_as`). This maps each row of the step 5 table to the code that decides it today, the gap to the playbook, and the smallest change with its test. Slices are ordered by how distinct and how cheap they are.

## Where the Industrialist acts as Settler today

| Decision | Code | Settler (and so Industrialist) today | Playbook |
|---|---|---|---|
| Goal `kLand` | `plan_strategy`, ai_strategy.cpp:386 | Land goal whenever `p.cities < city_room(p)` from Main2 on: cheaper colony gold (`colony_money`), colonies sought as a goal | One capital; colonies for crops, timber and ore when needed, claimed ahead of demand only when the need is clear |
| Elective war | `war_plan`, ai_strategy.cpp:729 | `willing` from level 2: declares war on a pressed, weaker near rival it dislikes | Start peacefully. Attack when attacked, invaded, or a neighbour holds needed space |
| Pressure | `plan_strategy`, ai_strategy.cpp:274 | Default `ai_pressure_percent` | Not an expansionist; preserve other players |
| Trade partner stance | `stance_step` input, ai_strategy.cpp:302 | Only the Trader counts a signed trade treaty as partnership | Respect trading partners, reopen trade readily |
| Army share | `army_percent`, ai_strategy.cpp:175 | 100 % | No preference stated; defense is shared tactics (step 6) |

## Slice A: strategy (small, distinct, testable without benches)

1. **Goal: no standing land goal.** In `plan_strategy`, the Industrialist takes the generic branch (`money >= 8000 && p.cities < 3`) instead of the Settler one. Its colonies still come from the needs that already drive them (crop colonies, `goal_crop`, ore via `ore_running_out`, the growth-scope satellite after repeated house-site failures). Test: a fixture with room for more cities at Main2: Settler gets `goal::kLand`, Industrialist `goal::kEconomy`; with 8,000 gold and two cities both get land.
2. **War: only with a motive.** In `war_plan`, the Industrialist is `willing` only when `holds_wanted_crop(p, b)` names the pressed rival (the blocked essential resource), or at level 3 like every character. Test: pressed weaker rival at level 2 without motive: Settler arms, Industrialist does not; with a wanted crop on the rival's island both arm.
3. **Trade partners count.** `in.trade_partner` also for the Industrialist. Test: `stance_step` with a signed trade treaty at mood 0: partner for Trader and Industrialist, neutral for Settler.
4. **Press later.** Optional: the Trader's `press += 50` halved (`+25`) for the Industrialist, so a pressure stance, and with it a war plan, needs a clearer edge. Only if 1–3 leave it pressing often in the mechanism games.

Evidence: unit fixtures above, then a mechanism run (two or three games, Industrialist seat via `set_character`) counting goal changes, war declarations and colonies founded against the Settler on the same seat. Strategy reviews are cheap, so no tick-cost concern.

## Slice B: economy rows

| Row | Already there | Gap | Smallest change | Test |
|---|---|---|---|---|
| Unstable income or supplies | `short_of_gold` → `goal::kEconomy` and `restructure`; rolling growth pauses on lost coverage or negative operating income; upgrade materials budget | "Delay discretionary expeditions": colony and exploration spend while operating income is negative | Check `gold_budget` / `Spend::Colony` refuses a colony at negative net for every character; if it does, nothing to build. If not, gate it for the Industrialist only | Budget fixture: negative net, money above `colony_money`: no colony for Industrialist. **Checked: changed in `d48420c9`** (failed on `a91af172`; see [results](#slice-b-results)) |
| Stable capital | Growth scope: land-ranked growth capital, rolling batches, tool chain with save-for-mine (user decision: stays) | Reclaiming industrial land in sections | None now; redevelopment is a separate step (see crowded capital) | — |
| Crowded capital | Growth-scope satellite once the capital's house slot reaches `kNoSiteLevel` | Redevelopment and acquisition of essential land | Acquisition is covered by slice A2's motive war. Redevelopment: defer; it needs its own design (replacement supply first, rebuild in sections) | — |
| First colony | Islands nearest the home first, full fertility (128) for a crop colony, then dropping the crop | Order is distance, then fertility gate; playbook wants fertility, then distance, then size, and a timber satellite only when ship, tools and runway allow | Defer. Today's order matches the playbook where a fully fertile island exists; measure first whether the Industrialist ever picks a half-fertile near island over a fully fertile far one | Mechanism log: chosen island, fertility, distance |
| Ship-only start | `first_island_choice` (random or fixed), else the settle search by land need | No weight for stone, iron and contiguous housing land | Land first, ore as tie-break (user decision 2026-12-22): find the most free land (`free_land`); among islands within a named band of it (start at 80 %), prefer an ore vein and a quarry slope, then a quarry slope; else the most land. A much smaller ore island never wins: the capital needs room, and missing ore or stone comes from an early second colony when it becomes necessary. Only on maps where the start is a ship (FirstIsland::Original search) | Fixtures: equal land, one with ore: ore island; ore island below the band: the larger island; Settler unchanged |
| Visible buyer with spare demand | `sell_settings` keeps `demand_ahead`; never sells what it buys | Count realized net sales, withdraw loss-making offers | Defer. Needs a sales ledger and a measurement; no observed problem yet | — |
| Attack or blocked resource | Shared defense, fleet defense, ship and cart safety (step 6); `end_war` conditions; `holds_wanted_crop` | Counterattack only when solvent and supplied; peace once the objective ends | Slice A2 gives the motive. Check `end_war` ends a motive war once the crop island is taken or lost; add a test if not | War fixture: motive war ends after the island changes hands. **Checked: changed in `d48420c9`** (failed on `a91af172`; see [results](#slice-b-results)) |

### Slice B results

22 December 2026, base `a91af172`, commit `d48420c9`. Improved computers only; every other character and Classic unchanged. No saved state (AI state stays 27), no new constants.

* **B1, unstable income.** Failed on the base. `gold_budget` / `Budget::refusal` (`ai_budget.cpp`) refuses a colony only when cash would fall below the cushion now, at delivery or at the horizon. A negative net alone refuses nothing while the cash lasts, for every character. Change: `colony_plan` (`ai_settle.cpp`) drops an industrialist's candidate while the budget's net is negative, unless its crop covers a good the home city already uses beyond what it makes (`home_short_of_crop`, `ai_budget.cpp`: `demand > supply` of the crop's good now, not `demand_ahead`). So a crop colony for a shortage the capital has stays. Land ("any crop"), gold and ore candidates wait, including an ore colony for veins running low, because that shortage is still ahead. `colony_affordable` (crop wars, `fertile_island_open`) is unchanged. Fixture: `ai colony plan: an industrialist at a negative net plans only a colony for a shortage it has` (Settler plans either way).
* **B2, motive war end.** Failed on the base. `war_plan` ended a war only when the target was gone, peace was made, out of gold, the raid ended, no progress for three looks or it could not settle what it razes; nothing looked at the motive again. Change: at each war look (every 10 minutes), an industrialist below level 3 ends its war ("its objective is gone": peace offered, ships recalled) once `holds_wanted_crop(p, target)` is false. That covers the island taken, lost to someone else, the crop now grown elsewhere, or the colony no longer affordable (solvency). A war it fights next to an ally still at war with the target goes on, and so does a war the target declared on it since its last war ended (`war_declared_on`; review fix `1a6d5c06`): it fights when attacked. Fixture: `ai war plan: an industrialist's crop war ends at the look once the rival holds no crop it lacks` (the war continues while the motive holds; the Settler's goes on).
* **Mechanism run.** Industrialist input `industrialist.o1602` (`c9b130b6…`), phases 0 and 300, 120 min, logged, serial, tool built at `d48420c9`. Both end saves are byte-identical to slice A's (`7628acb0…`, `a39f99ed…`). Seat 9 planned 3 colonies and founded 1 per game, all at positive `earned` (lowest 1,367/min). It fought no war, as in slice A, so neither gate fired. The Settler arm cannot change and was not rerun; slice A's Settler runs also show no colony at negative net and no war. Evidence for both gates is the fixtures. [summary.txt](../../measurements/industrialist-slice-b/summary.txt), [run.ps1](../../measurements/industrialist-slice-b/run.ps1), [summarize.py](../../measurements/industrialist-slice-b/summarize.py).

## Proposed order

1. **Slice A1–A3** in one worker round: three small changes in `ai_strategy.cpp`, one fixture each, then a mechanism run. These give the Industrialist behaviour you can see in a game: no land rush, no elective wars, trading partners respected.
2. **Slice B checks** (unstable income, motive war end): code reading plus a test each; change code only where the test fails.
3. **Ship-only start tie-break** as its own round, with a mechanism run on a ship-start map. The run also checks that a capital without ore or stone founds the colony for it once needed. Implemented; results and open points in [ship-only start](ship-start.md).
4. **Deferred** until there is evidence or a design: redevelopment, sales ledger, first-colony order, timber satellite.

After slice A the eligible pool (step 7) can follow: the Industrialist then decides differently from the Settler in strategy, not only in growth.
