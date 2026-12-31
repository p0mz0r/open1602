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

## Decision list, 29 December

"Seen" means observed in a game, "tested" means unit tests only. The [seed 20 comparison](seed-20-comparison.md) adds one matched start and five ranked differences.

| Area | State | Seen | Tested only or open | Left out, with the reason |
|---|---|---|---|---|
| Founding | Done, slower than the player | Capital and timber outpost within 40 s of each other, first-island ranking | Conversion of an outpost to crops is tested only. Seed 19 founds at minute 14 | |
| Wood and crops | Partial | Early timber shipped by minute 10 to 20 | | Ranking colonies by missing goods: [no gain over 64 games](colony-crop.md) |
| Opening economy | Partial | Tool chain before other spending, net tool seller from about minute 480 to 600 | The chain starts at minute 80 to 200 against about 50 for the player | Ore purchases below 2,000 gold: [tested and rejected](early-tools.md#rejected-buying-ore-below-2000-gold) |
| Ascension | Done | Holds for food and goods | A few houses rise for a milestone although goods are short, [see the games](early-tools.md#milestones-before-goods) | Holding houses for own goods: [cost 40% of the residents](own-goods.md) |
| Production and taxes | Partial | Highest happy taxes and sale of surplus from shared code | Not compared with the player's choices one by one | |
| Freight | Partial | Tools to unpopulated colonies before sale, a few emergency handovers at a safe port | Urgent relief is otherwise tested only. Planned relays are not built. They pay on maps with many adjoining settlements, [hardly in the bench worlds](food-and-freight.md#relays-across-cities-with-several-kontors) | |
| Capital and districts | Partial | A church on its plot, an open block, houses on former chapel sites | The layout planned with the first market and the road to every house (31 December) have unit tests only. Farms can take the church plot when land is short. Industry makes way for houses only once no house site is left, as the player does it. Not seen in a game | |
| Farms | Open | | Layouts never compared with the [farm examples](farm-atlas/fields.png) | |
| Recovery | Partial | [Milestone build](handoff-29-dec.md) had 5 collapses in 64 games, versus 3 with the siege order and 17 in the draw control | Choice of a new capital is tested only | |
| Diplomacy | Done in code | | How often wars and peace occur is not measured | |
| Defense and fleet | Partial | Raid towers, defence of outposts | Towers do not use walls, houses or trees as cover | |
| Landing and siege | Done | Buildings clear of a tower razed first, the tower later | | The turning at a ringed tower comes from the engine shared by all characters. The player chose to leave it |

## Integration evidence

### Tool trade after the housing and mine changes

Two 240-minute games on `a90413e9` with the added `track tool gold` log, phase zero. The log reports Kontor sales and purchases in gold from the city's perspective, then the free trader's share of each. These games had no other buyers or sellers of tools at those Kontors. Purchases by own ships at foreign ports are outside this measure. Seed 17 ended with an identical save hash with logging on and off.

| Seed | First ten-minute sample with output | Earlier purchases | Capital sales from that sample | Capital purchases from that sample | Outpost purchases from that sample | Net tool trade from that sample |
|---|---|---|---|---|---|---|
| 17 | 80 min | 8,960 | 2,800 | 1,575 | 5,390 | −4,165 |
| 19 | 100 min | 9,450 | 1,400 | 3,360 | 2,520 | −4,480 |

Seed 17's capital sold tools in all three periods ending at minutes 130, 140 and 150 while the outpost bought them. Check domestic freight before treating a capital's sales as a cash buffer for the whole economy. The amounts above exclude production costs.

### Domestic freight and ore replacement at `e3b61d03`

The [freight change](freight-relief.md) sends spare tools to unpopulated
colonies before selling them. A partial unload counts only for the amount
the route will leave there. The smith can keep making tools beyond 40 t.
The [ore change](early-tools.md) looks for a replacement mine while iron
remains. These two phase-zero games include both changes. See
`C:/tmp/ind-freight-cap/runs` for the logged 300-minute runs. Both exited
successfully with the expected seats. The first output samples and opening
purchases match the earlier table. All amounts below are gold at own Kontors
from the first output sample, inclusive. All trade here was with free traders.

| Seed | Through minute | Sales | Capital purchases | Outpost purchases | Net |
|---|---|---|---|---|---|
| 17 | 240 | 700 | 1,400 | 3,045 | −3,745 |
| 19 | 240 | 1,400 | 1,330 | 1,050 | −980 |
| 17 | 300 | 700 | 4,340 | 4,725 | −8,365 |
| 19 | 300 | 1,400 | 7,945 | 4,340 | −10,885 |

Neither economy earned a net tool surplus. Seed 19's capital used 122 t
for construction in the last hour and made 64 t. The last two ten-minute
samples showed no tool output. On seed 17 production resumed by minute 250
with purchased iron after two samples without output. The games ended with
536 residents and 1,938 gold on seed 17 and 758 residents and 2,547 gold
on seed 19. Check iron supply and competing uses before attributing the
shortfall to smith capacity. These games cannot isolate the effect of freight.

### Replacement outposts at `a341a0c2`

The [outpost estimate](early-tools.md) now covers the Kontor, market and
small mine. A capital replacing its lost ore source prioritises ore over
gold so the lower estimate cannot fund a gold colony. The ship still needs
20 t of tools in stock for the ordinary dispatch check and 18 t aboard
to depart. The three buildings alone consume 17 t.

Both phase-zero runs in `C:/tmp/ind-ore-combined/runs` reached 300 minutes
with exit zero and the expected seats. The same accounting window as above
starts with the first output sample at minute 80 or 100. Costs exclude ore,
iron and operating expenses.

| Seed | Ore outpost founded | Ore made there / shipped by 300 | Capital tools made | Tool sales / purchases across cities | Net | Residents / gold at 300 |
|---|---|---|---|---|---|---|
| 17 | 16,181 s | 10 / 0 t | 256 t | 700 / 14,805 | −14,105 | 579 / 851 |
| 19 | 17,203 s | 0 / 0 t | 314 t | 1,400 / 11,550 | −10,150 | 708 / 3,184 |

Both new outposts came too late to supply their capitals during the run.
Seed 19's older colony shipped 70 t of ore. Compared with `e3b61d03`, net
tool spending rose by 5,740 gold on seed 17 and fell by 735 on seed 19.
The builds also differ in landing decisions. These two runs establish
neither self-sufficiency nor the effect of the outpost estimate in isolation.

### Matched control

The [control CSV](../../measurements/bench/early-draw-control.csv) uses local commit `95a6f56c`, the old behaviour with the earlier draw. All 64 games ran to minute 1,200 with five computers, level 2, Industrialists enabled, reporting every 30 minutes. Each map has 16 timings from 0 to 1,125 in steps of 75. Compare the same player, seed, phase and character with `measurements/bench/pair.py`. Timings share one starting seat per map, so treat each map as one start when assessing generality.

| Seed | Industrialist seat | Mean final residents | Below 70% of peak | No residents |
|---|---|---|---|---|
| 17 | 0 | 886 | 3 | 2 |
| 18 | 7 | 1,363 | 4 | 1 |
| 19 | 7 | 935 | 4 | 1 |
| 21 | 3 | 823 | 6 | 3 |

Across all timings the Industrialist averaged 1,002 residents and fell below 70% of its peak 17 times. The control includes four distinct starts. These figures describe outcomes only. Use decision tests and recorded orders to assess fidelity.

### Earlier integrated run at `eeee439e`

The [earlier candidate](../../measurements/bench/combined-eeee439e.csv) completed 64 games to minute 1,200. All 320 seats matched the control, with zero exit codes and empty error logs. This build predates the final changes to domestic tools, purchase limits, military targeting and workshop placement.

| Seed | Industrialist collapses, control to candidate | Mean final residents, control to candidate |
|---|---|---|
| 17 | 3 to 2 | 886 to 997 |
| 18 | 4 to 1 | 1,363 to 1,345 |
| 19 | 4 to 2 | 935 to 848 |
| 21 | 6 to 2 | 823 to 615 |

Overall, collapses fell from 17 to 7, finishes in debt from 12 to 6 and finishes without residents from 7 to 3. Mean final residents fell from 1,002 to 951 and mean peak from 1,207 to 1,018. A lower peak also lowers the collapse threshold. The four starts give limited evidence about other maps or which decisions explain the changes.

### Final integrated run at `b1ec3c23`

The [final candidate](../../measurements/bench/combined-b1ec3c23.csv) completed 64 games to minute 1,200 with zero exit codes, empty error logs and 320 matching seats. The final executable matched the expected SHA-256. All three builds had matching save hashes against their own metadata and 40 Industrialist samples per game.

| Seed | Collapses, control to final | Mean final residents, control to final | Final games in debt |
|---|---|---|---|
| 17 | 3 to 0 | 886 to 1,087 | 0 |
| 18 | 4 to 3 | 1,363 to 1,261 | 2 |
| 19 | 4 to 4 | 935 to 855 | 4 |
| 21 | 6 to 1 | 823 to 666 | 1 |

Industrialist collapses fell from 17 to 8. Thirteen control collapses disappeared and four new ones occurred. Finishes in debt fell from 12 to 7 and finishes without residents from 7 to 3. Mean peak fell from 1,207 to 1,080, lowering the threshold for collapse. Mean final residents changed by −34 with a paired standard error of 88. These four starts show no clear growth gain. Across all characters, finishes without residents rose from 12 to 18, including an increase from 2 to 7 for the Aggressor.

| Mean Industrialist residents | 30 min | 60 min | 120 min | 180 min | 240 min | 600 min | 1,200 min |
|---|---|---|---|---|---|---|---|
| Draw control | 41.9 | 137.8 | 166.8 | 224.8 | 434.0 | 990.1 | 1,001.8 |
| Earlier candidate | 65.4 | 124.0 | 148.1 | 167.1 | 287.7 | 784.7 | 951.2 |
| Final candidate | 65.6 | 160.4 | 186.9 | 260.0 | 420.5 | 906.7 | 967.3 |

The final build kept an early lead through minute 180. Investigate the next hour, particularly supply and cash on seed 19. The combined changes cannot isolate the effect of any single rule.

### Integrated run at `20c37eb6`

The [run with the daytime changes](../../measurements/bench/combined-20c37eb6.csv) uses the same 64 games. All reached minute 1,200 with zero exit codes and empty error logs, and all 320 seats match the control. It covers the tool, ore, freight, landing and town plan work up to `20c37eb6`, not the later siege order.

| Seed | Collapses, control / `b1ec3c23` / `20c37eb6` | Mean final residents | Final games in debt |
|---|---|---|---|
| 17 | 3 / 0 / 1 | 886 / 1,087 / 1,153 | 2 / 0 / 1 |
| 18 | 4 / 3 / 1 | 1,363 / 1,261 / 1,284 | 3 / 2 / 1 |
| 19 | 4 / 4 / 0 | 935 / 855 / 1,298 | 4 / 4 / 0 |
| 21 | 6 / 1 / 1 | 823 / 666 / 936 | 3 / 1 / 1 |
| All | 17 / 8 / 3 | 1,002 / 967 / 1,168 | 12 / 7 / 3 |

Mean final residents rose by 200 against `b1ec3c23`, paired standard error 60, and by 166 against the control, standard error 94. Most of the gain comes from seed 19. Mean peak is level with the control (1,213 against 1,207), so the gain over it lies in keeping residents. Mean final gold is 336,226, against 185,956 in the control.

| Mean Industrialist residents | 30 min | 60 min | 120 min | 180 min | 240 min | 600 min | 1,200 min |
|---|---|---|---|---|---|---|---|
| Draw control | 41.9 | 137.8 | 166.8 | 224.8 | 434.0 | 990.1 | 1,001.8 |
| `b1ec3c23` | 65.6 | 160.4 | 186.9 | 260.0 | 420.5 | 906.7 | 967.3 |
| `20c37eb6` | 90.8 | 176.3 | 237.6 | 301.4 | 518.0 | 1,074.6 | 1,167.7 |

The new build leads both others at every point shown, including the dip after minute 180 of `b1ec3c23`. The 16 timings of a map share one start, so this is evidence from four starts. These games ran without AI logging. They do not show tool production or whether the capital became independent of bought tools. Over all characters collapses fell from 57 to 43, and 12 seats ended without residents, as in the control. Among Traders those rose from 0 to 6 (2 at `b1ec3c23`), cause not examined.

### Integrated openings at `b1ec3c23`

Two 240-minute games used the control settings at phase zero with AI logging. Both saves confirmed the expected character. Times below come from founding and priority messages in seconds and goods flows sampled every ten minutes. The first flow report with output gives an upper bound on the time production began.

| Seed (seat) | Capital / outpost founded | First outpost wood shipped by | Toolsmith prioritised | First domestic tools reported by | Residents at 240 min |
|---|---|---|---|---|---|
| 17 (0) | 213 / 251 s | 10 min | 4,040 s | 80 min | 490 |
| 19 (7) | 832 / 866 s | 20 min | 9,470 s | 200 min | 188 |

Both outposts followed the capital within 40 seconds. On seed 19 even the first settlement came later than the player's initial pair. The [tools-only comparison](early-tools.md) does not predict the combined opening. On seed 19 the capital reserved 150 gold for the toolsmith with one gold left. Its ledger showed incoming ore by minute 170, iron production by 180 and tool production by 200. The player's chain around minute 50 remains a substantial gap. A priority order alone cannot establish production.

The no-data filters passed 91 Industrialist tests and 684 tests matching `ai`, with overlap. With original data, 2,395 tests ran and 10 were skipped. The eight failing tests and 40 failed check locations matched the earlier integration log. They include save continuity, so that test gives no assurance of continuity with original data.

### Behaviour changes

**[Diplomacy](diplomatic-behaviour.md), through 230c23ee.** The Industrialist stays neutral when an ally asks for help unless it has an independent reason to fight. An ally's war cannot prolong its own. Even on the hardest level, a weaker neighbour alone is insufficient reason for war. The Industrialist must rebuild before starting an offensive. Retaliation stops at the last known city unless another motive remains. Liberated land qualifies for settlement above the normal limit only for a needed crop or deposit.

**[Economy and recovery](next-rise.md), through d2f4df6e.** Forecasts include food for the larger population after upgrades. The earlier shortage check held one seed 19 city for 260 minutes. A solvent city now raises bids and shipping targets for goods holding up upgrades. Emergency shipments still take priority. Tests cover resuming growth, production costs and recovery from capital loss. A timber outpost chosen as the new home returns to the founding stage. A sufficiently large ordinary colony can start housing directly.

**[Town plan](town-plan.md), through 20c37eb6.** The capital reserved its centre after the chapel, because reserving at founding delayed the chapel on two of three maps. Since 31 December it [plans the whole district with its first market](town-plan.md#the-district-from-the-first-market-31-december), which no game has measured yet. Monuments avoid reserved plots. Workshops try other road and market sites first. Farms and workshops may still take a plot when land is scarce. Demolition requires replacement coverage for services and recent deliveries for local industry. The first version lost every settlement on seeds 15 and 18. Of three verified replays before the monument fix, one showed a church on its plot, one showed an open block and two showed houses on former chapel sites. None showed industry giving way to housing.

**[Timber and founding](timber-outpost.md), through c7788339.** With the original draw, three openings delivered wood but later growth lagged. The comparison includes other settlement changes. Conversion to crops has unit coverage only. The new draw enables first-island ranking and changes seats. Compare the combined candidate with the draw alone on seeds 17, 18, 19 and 21 at 16 phases each. Check seat assignments before pairing. This comparison measures the bundle and cannot isolate the cost of the outpost.

**[Emergency freight](freight-relief.md), through 6bdc0262.** Foreign purchases respect the cash reserve across both pickups. Tests cover small urgent loads, donor reserves, direct delivery, armed relief and transfer at a safe port. The logged and unlogged fixture ended with the same state hash. A blocked ship can hand over cargo. If a port is unreachable, the ship tries another city. Routine multi-leg routes remain unverified on long routes with parallel ships. The short fixture favoured direct delivery.

**[Military execution](military-behaviour.md), through 8e951d84.** Landings and shelling require an active war objective even against a human. Only troops ready to sail count toward convoy strength. Ships carrying goods stay out of offensive missions. Urgent freight can delay boarding until a ship is available. An expedition already at sea or ashore keeps its support. Tests cover fleet concentration, watching a yard outside tower range, targeting exposed services, and waiting for reinforcement. The cannoneer hold uses the war clock, so its duration depends on when defenders approach.
