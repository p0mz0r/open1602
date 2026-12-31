# Decisions from the player interview

[Implemented decisions and measurement](README.md)

These are preferences drawn from five military and six economic rounds. Quantities describe the player's usual settings and experience. Adapt to the map, rules, available cash and visible information.

## Founding and solvency

1. On the player's large custom maps, starting wealth is usually 30,000–100,000 gold with a large warship carrying 50 t each of wood and food and tools in the remaining holds. Explore extensively while ship-only overhead is low. Another player may claim the best site first. With scarce starting supplies, reassess whether two immediate settlements are affordable.
2. Seek extensive contiguous flat land and coastal mountains within a few markets of the first Kontor. Early stone and iron matter for bricks and tools. Gold matters later for jewellery. A northern climate helps early wine. Fertility carries little weight for a future residential capital. On seed 20 the player chose the flat island with two ore veins, since two raise the chance of a deep one (29 December).
3. Put the Kontor near a corner with room for traffic. Avoid narrow approaches that jam under multiple trade routes. Add two or three markets. Immediately establish a nearby wood colony with five foresters to spare capital land.
4. Start with one to three fishing huts. Lay the centre roads and reserve service sites. Add pioneers, then two sheep farms and a weaving hut away from town. Establish cloth before the chapel. Reach 120 settlers with minimal tool use.
   **Tool independence is a high priority.** Buy expensive tools from free traders to bridge the opening or a shortage such as a shallow mine running out before deep mining. Get the ore mine, smelter and toolsmith working early. Cover construction and supply shipments first, then sell surplus tools to build a cash reserve. The player reported earning a few thousand gold this way on seed 20. The amount is illustrative.
5. Establish a quarry and mason as soon as possible. Sell excess bricks early and upgrade roads as bricks allow. Add one or two vineyards for settler satisfaction and tax income. Alcohol usually comes before the city's own tools, because the higher taxes are what pays for tools; one vineyard, or two sugar plantations and a distillery, is usually enough early on, and more would waste gold while it is short (player, 29 December). Aim for positive cash flow, then wait for a few thousand gold as needed. Wealth later removes the need for a fixed extra cash reserve.

## Residential growth

Markets establish territory first. Maximize their reach, then fit the centre to them. Plan permanent services before filling residential lots.

| Space in tiles | Usual use |
|---|---|
| 8 × 6, rotatable | Church, later cathedral, bathhouse and theatre. Three spare tiles can hold monuments. One cathedral a player: in later centres houses may use its room. |
| Four 5 × 6 corner sites, rotatable | One across each road crossing at the centre's corners, where markets and land permit, so that neighbouring centres can share them. Chapel, tavern, school, university, doctor, fire station and gallows fill the 30 tiles exactly, each at the edge. Build each when it is needed. Replace the chapel once the church serves it. After university coverage, reclaim the school site for housing. |
| 6 × 6 housing block | Nine possible 2 × 2 lots. Omit a side-middle house for a road into the centre, a fire station or a doctor. The road goes all the way to the middle house: all houses should be connected by road so that the fire brigade and the doctor can reach them (player, 31 December). Use spare tiles for ornaments. |
| Further 6 × 7 or 5 × 6 sites | Extend services with a church where another cathedral is unavailable. Place services individually where terrain forces it. |

The template comes from a guide the player read as a child. Plan it with the first market, before the first houses and chapel, and lay its roads as the town needs them (player, 31 December). Repeat it by coverage: another 5 × 6 where the existing blocks no longer reach the new houses, another 8 × 6 where the central services do not, even while the first centre is unfinished. Replace some fire stations with doctors as houses develop and fire risk falls under the player's rules. Verify actual safety before removal. Allow automatic upgrades unless materials, tools or consumer supply are tightening. Short of an important milestone, let just enough houses move up to reach it, goods short or not (player, 29 December). The deep ore mine pays for itself by ending the purchase of expensive tools, and the tools it brings make the other goods the capital is short of. The milestones named: ore mine and shipyard at 120 settlers, deep ore mine at 450 citizens, big shipyard at 500 merchants. The deep mine should stand before the first vein runs out. The big shipyard becomes urgent when pirates do. Redevelop even an established district for a meaningful increase in houses. The decorative settlements on Grez are exceptions.

## Production

Choose a crop island by fertility, then proximity, then size. A nearby fully fertile island may need just one ship. A distant one may need several. Hostile neighbours are tolerable with defensive materials in place. Claim valuable islands ahead of demand when the need is clear. Reserve room for specialization but pay upkeep only for capacity currently needed.

Lay main roads with market coverage in mind. Expand territory with markets and use spare 3 × 4 sites for storage. Upgrade roads as bricks become available. Aim for 11 grain fields and one access tile, or 26 plantation fields and two access tiles. Accept fewer fields to fit useful marginal sites.

Place processors within walking reach of suppliers. A direct trip can avoid waiting for the farm to fill, a cart collection, and a second trip to the market. For a weak bakery, inspect flour stock, nearby mills and their utilization. Trace the bottleneck back to grain. Add the missing processing capacity and enough farms to feed it. A faster cart route alone may not solve a long flour trip.

Use fishing and sheep early. Prefer grain, cotton and vineyards at scale, subject to fertility, rules and affordability. Watch the Warenbilanz over time and the remaining stock. Expand when deficits persist or inventory runs low. Keep established surplus running in a solvent empire and grow the population into it. During a crisis suspend nonessential production. Clear stopgaps such as cattle, sheep and home weaving once other islands make enough or hold enough stock, to save their running costs (player, 29 December).

## Supply networks

In the implementation (slice B1), a negative operating income limits new supply colonies to current crop shortages and ore needed for tools. The normal affordability checks still apply.

* Target full consumer inventories. Establish routes promptly. Add a pickup when the supplier lies along a ship's path and there is room. Dedicated return loads are uncommon.
* Place a Kontor near each useful island corner where permitted. Additional adjacent ones can provide storage or visual symmetry. Each city shares inventory across its Kontors. Ships can approach from different coasts. Measure sea distance, congestion and handling delays.
* Prefer short relays between adjacent islands for distant cargo. Separate ships can work several legs at once. A slow leg can still constrain the chain. For a nearby supplier, direct delivery is often sufficient. Relays only work where cities have several Kontors (player, 29 December): one ship unloads on one coast and another loads on the opposite one, since the Kontors share the stock.
* If the consumer runs low, send a ship for as much as possible right away. Then check supplier stock, existing orders, capacity, congestion and trip lengths. Shorten legs, reassign holds or add ships. Preserve other consumers' supply.
* Large warships provide speed, capacity and armed presence with original holds. Re-evaluate the choice with revised holds. The remembered vanilla 100 t limit per good at a city remains unconfirmed.
* Keep distant residential regions independent when the first network is already tuned to its capital. Disseldorf was an optional challenge near commercial colonies. Protect the original capital when growing another.

## Taxes, exports and recovery

Set the highest rate compatible with happiness. With full supply, the player's approximate targets in class order are 48%, 45%, 38%, 36% and 35%. Revisit them when supply changes. Buy expensive consumer goods temporarily if needed to avoid regression.

Offer trade broadly at the start. Reliable buyers earn trust. Build commercial outposts near customers when the main economy is isolated. Price slightly below known AI buying prices so intermediaries can profit. Protect consumer reserves. A minor supplier can sell without a reserve when other dedicated suppliers cover domestic needs.

In a cash crisis, raise sustainable taxes, suspend dispensable production such as bricks or tools, add supportable housing and offer goods requested elsewhere at a slight discount locally to avoid extra voyages. After losing a capital, restore solvency first. Promote a remaining settlement with enough space or find a new capital site. Reconnect supply and recover tax income before revenge. A surviving settler colony that never advances is a concern reported about the original AI. Test the improved AI separately.

## Diplomacy and war

Start peacefully. Remember attacks, respect trading partners and tolerate an ally on shared land while there is space. Alliances carry no personal expectation of military intervention. Asked on 28 December about an ally's call for help, the player answered: stay neutral unless I have my own reason to fight. Attack when a ship is targeted, an invasion calls for retaliation, or a neighbour occupies needed space. An attack order can trigger the declaration automatically. Prefer a challenging rival for fun or a vulnerable one for urgent production. Preserve other players where possible. Accept peace when objectives no longer require fighting. Fight one war at a time: make peace with a second attacker, remember it and settle it later (player, 29 December). The remembered attack alone may break the signed peace once the first war has ended and the Industrialist is ready to fight again (player, 30 December). Reopen trade readily.

* **Defense.** Keep the main island stocked to capacity and usually send about 50 t of cannons with corresponding construction materials to outposts. A landing often triggers the response. Place two or three towers near the force behind buildings or mature trees to delay attackers. Sometimes surround them with walls. Divert the nearest ship that can still engage. Retain overlapping coastal towers at corners, occasionally dismantle inland ones. Try to save every settlement.
* **Fleet.** Build extra ships for an expedition. Against Blue's small yard, two or three large warships near the yard intercepted replacements. Against a larger fleet, mass five to eight ships outside tower range and concentrate on the biggest warships first. Cargo is hidden. Withdraw damaged ships around 25–30% health and return them fully repaired. Shell exposed towers and Kontors to open a landing.
* **Landing.** Recruit cannoneers for the objective. One shipload of eight can clear an undefended island efficiently. Scale up to about 40 in five ships against troops and towers under original capacity. Unload together in open space near a choke point, within naval support where possible. Hold still and let scattered defenders enter range. At 2× speed accidental movement interrupts firing. Wait and reinforce if depleted. When outnumbered, hold position even if no reinforcements can reach the party yet. A free ship alone is no reason to evacuate.
* **Siege.** Remove threatening towers first. A tower far from the landing is no threat yet: destroy the buildings near the party unchallenged and worry about the tower later (player, 29 December). Clear obstructing buildings and let fields disappear where that opens a wide approach. Destroy markets to remove territorial support and use ships against reachable Kontors. To weaken the economy, remove services such as schools, taverns and churches. Weapons production and castles are secondary unless blocking progress. Clear the island before settling it to preserve layout freedom. Leave it empty when the purpose was retaliation alone.
* **Afterward.** Disband excess troops to eliminate upkeep. Retain the fleet for transport and defense. Sink nuisance pirate ships. The player usually leaves nests intact to retain bribery options and regards privateering as an occasional diversion. Pirate respawn behavior was not verified.

## Late game

Reclaim capital industries for housing only when space for houses otherwise runs low (player, 29 December) and after replacement supply works. On a giant island local production can remain indefinitely. When redeveloping, stock the consuming island fully and rebuild in sections. After Blue devastated cocoa production, the player reused the ruins as a layout guide and fortified the district. Rebuilding locally avoided shipping delays.

Land and sometimes gold constrain growth. Custom deposits are often infinite. With finite resources, buy or colonize remaining deposits and consider a merchant-only second capital or skipping it. When all useful land is claimed, the player's order is conquest, settlement on shared land, then further optimization. Decline permanently loss-making growth. Prefer a fully supplied, sustainable residential island to an arbitrary population target.

The player wants selectable, varied competitors and an optional all-alike challenge. Separate skill at execution from willingness to fight and appetite for expansion. Maps, opponents and performance on older CPUs all affect the practical endgame.
