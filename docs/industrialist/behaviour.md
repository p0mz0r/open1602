# Industrialist behaviour checks

Use the [interview](playbook.md) for intent and [human games](human-games.md) for examples. For each decision record the trigger, action, counterexample and test or game that demonstrates it. A preference can already be satisfied by shared code. Check other characters as controls. Record affordability, supply, survival, residents and runtime separately.

## Starting evidence

On 28 December, `o1602-tool state --summary` read all 31 seed 17 saves (seat 2) and 61 seed 19 saves (seat 3). Both first samples show two settlements, five woodcutters and no houses. The last samples show 53 houses and 445 residents across four settlements, and 70 houses and 1,560 residents across five. The last seed 17 file is later than the minute 150 comparison. In the historical AI comparison at minute 150 on seed 17 the Industrialist still had one settlement and no domestic tool chain. On seed 19 at minute 180 it had one or two settlements against the player's five.

These are snapshots. They cannot establish exact order between saves. The historical bench used different bread and ship values. Recheck decisions under current rules with matched situations. Keep seed 20 out of development.

## Decision checklist before implementation

| Area | Starting point | Expected decision and control |
|---|---|---|
| Founding | Partial land and ore scoring | Explore while affordable, prefer contiguous usable land with accessible resources and a clear port. Accept a viable fallback under pressure. |
| Wood and crops | Early wood experiment archived, colony materials available | Establish a nearby timber supplier early if both settlements can function. With scarce materials protect the opening. Match crops to usable fertile sites, then distance and space. |
| Opening economy | [Tool chain before other spending](early-tools.md) in the main stages | Fund food, cloth, stone, tools and income early. Buy through temporary shortages. Avoid duplicate idle capacity. |
| Ascension | Material budget present | Stock next-tier goods before unlocking demand. Pause under sustained shortage including food, resume with surplus. Allow reliable imports. |
| Production and taxes | Shared routines, fidelity unverified | Trace deficits to missing inputs or processing. Keep affordable surplus, suspend dispensable costs in distress, maximize happy taxes and sell above reserves to buyers. |
| Freight | Shared routes and colony materials | Dispatch available relief when stock runs low. Distinguish stranded cargo from missing production. Prefer direct short service and use relays where they improve delivery without starving other cities. |
| Capital and districts | Capital focus and service planning present | Reserve services and access, repeat side-opening blocks on regular land, adapt on coasts. Replace obsolete services only with coverage. Reclaim industry after alternate supply is ready. Protect the first capital before optional growth elsewhere. |
| Farms | Layout fidelity unverified | Prefer productive fields with access and short walks to processors. Accept marginal plots when constrained. |
| Recovery | Partial debt recovery | Restore viable income and supply after loss, choose a viable replacement capital before retaliation. Avoid permanently unprofitable expansion. |
| Diplomacy | Partner recognition and some war motives present | Respect trading partners and shared land. React to attacks or blocked needs, preserve rivals, make peace when objectives end and reopen trade. |
| Defense and fleet | Shared raid response present | Supply exposed outposts, respond to landings, concentrate against threats, withdraw damaged ships and repair. Keep capable freight ships moving safely. |
| Landing and siege | Fidelity unverified | Scale artillery to resistance, land together with support, clear threats and territorial support first. Occupy only when land is needed. |

Map settings, decorative exceptions, speed controls and opponent selection are player choices outside the character's decisions. Treat remembered capacities, costs and counts as examples subject to current rules.

## Integration evidence

### Matched control

The [control CSV](../../measurements/bench/early-draw-control.csv) uses local commit `95a6f56c`, the old behaviour with the earlier draw. All 64 games ran to minute 1,200 with five computers, level 2, Industrialists enabled, reporting every 30 minutes. Each map has 16 timings from 0 to 1,125 in steps of 75. Compare the same player, seed, phase and character with `measurements/bench/pair.py`. Timings share one starting seat per map, so treat each map as one start when assessing generality.

| Seed | Industrialist seat | Mean final residents | Below 70% of peak | No residents |
|---|---|---|---|---|
| 17 | 0 | 886 | 3 | 2 |
| 18 | 7 | 1,363 | 4 | 1 |
| 19 | 7 | 935 | 4 | 1 |
| 21 | 3 | 823 | 6 | 3 |

Across all timings the Industrialist averaged 1,002 residents and fell below 70% of its peak 17 times. The control includes four distinct starts. These figures describe outcomes only. Use decision tests and recorded orders to assess fidelity.

### Behaviour changes

**[Diplomacy](diplomatic-behaviour.md), through 230c23ee.** The Industrialist stays neutral when an ally asks for help unless it has an independent reason to fight. An ally's war cannot prolong its own. Even on the hardest level, a weaker neighbour alone is insufficient reason for war. The Industrialist must rebuild before starting an offensive. Retaliation stops at the last known city unless another motive remains. Liberated land qualifies for settlement above the normal limit only for a needed crop or deposit.

**[Economy and recovery](next-rise.md), through d2f4df6e.** Forecasts include food for the larger population after upgrades. The earlier shortage check held one seed 19 city for 260 minutes. A solvent city now raises bids and shipping targets for goods holding up upgrades. Emergency shipments still take priority. Tests cover resuming growth, production costs and recovery from capital loss. A timber outpost chosen as the new home returns to the founding stage. A sufficiently large ordinary colony can start housing directly.

**[Town plan](town-plan.md), through e2f6b3b8.** The capital reserves its centre after the chapel. Reserving at founding delayed the chapel on two of three maps. Open-land tests show a church using the plot. A cramped capital may release it. Demolition requires replacement coverage for services and recent deliveries for local industry. The first version lost every settlement on seeds 15 and 18. The final placement rule still needs a game showing actual use.

**[Timber and founding](timber-outpost.md), through c7788339.** With the original draw, three openings delivered wood but later growth lagged. The comparison includes other settlement changes. Conversion to crops has unit coverage only. The new draw enables first-island ranking and changes seats. Compare the combined candidate with the draw alone on seeds 17, 18, 19 and 21 at 16 phases each. Check seat assignments before pairing. This comparison measures the bundle and cannot isolate the cost of the outpost.

**[Emergency freight](freight-relief.md), through 68174d0b.** Tests cover small urgent loads, donor reserves, direct delivery, armed relief and transfer at a safe port. The logged and unlogged fixture ended with the same state hash. A blocked ship can hand over cargo. If a port is unreachable, the ship tries another city. Routine multi-leg routes remain unverified on long routes with parallel ships. The short fixture favoured direct delivery.

**[Military execution](military-behaviour.md), through 74a768a1.** Ships carrying goods stay out of offensive missions. Urgent freight can delay boarding until a ship is available. An expedition already at sea or ashore keeps its support. Tests cover fleet concentration, watching a yard outside tower range, targeting exposed services, and waiting for reinforcement. The cannoneer hold uses the war clock, so its duration depends on when defenders approach.
