# The Industrialist

A human playstyle reference for Open1602's improved computer players. The Industrialist is character 5 in fresh Improved games. Existing saves keep their own character pool.

**The goal is to fill the largest suitable island with fully supplied residents, their services and the infrastructure they need, while keeping the empire profitable.** A second capital is an optional challenge. A war can be fun even when land is abundant. Neither colony count nor the destruction of every rival defines success.

| Start here | What it contains |
|---|---|
| [31 December handoff](handoff-31-dec.md) | Integration, player recording, test evidence, open decisions and [fresh agent prompt](fresh-agent-31-dec.md) |
| [Decision guide](playbook.md) | The eleven interview rounds condensed into decisions, exceptions and examples |
| [Behaviour checks](behaviour.md) | Decisions to test against the player's games, controls and implementation evidence |
| [Grez and Zurich](grez.md) | Why housing stalled at 40 houses while the Industrialist kept expanding tobacco production |
| [Houses during a deficit](deficit-housing.md) | A bounded district of houses for a rich, supplied capital whose taxes fall short. Unit tested, no games run |
| [Crop capacity](crop-capacity.md) | Plantations and their workshops follow the need and proven sales, and spare ones go in lasting losses. Synthetic tests only, no game played yet |
| [Restarting idle producers](producer-restarts.md) | One sale out of debt restarted everything: now what is needed, then what the income carries, only in debt or just out of it. Four pairs of games: openings as before, residents level |
| [Walls at peace](peace-walls.md) | All improved characters: at peace, walls need the budget's consent without counting sales. Unit tested and checked on recorded saves, no games run |
| [Distant food trips](food-trips.md) | A home city with a food surplus sent its only ship away for 42 minutes, because the stock it wants grows with the distance. Fixed for trips of over ten minutes; no effect on tools or residents shown |
| [Every town gets its refresh](refresh-turns.md) | One town could take every refresh while the others kept old prices, taxes and producers for minutes. Now each gets one a round. Unit tested and one replay, no paired games |
| [Own goods before the free trader](colony-bids.md) | Towns bought goods their own colony had in store. Now a bid waits while own ships can fill the store in time. On the user's save 156 to 88 t of tobacco goods and alcohol bought in 40 minutes; four pairs of fresh games show no gain in gold |
| [Founding and timber](timber-outpost.md) | First island selection, timber deliveries and conversion to crop production |
| [Diplomacy](diplomatic-behaviour.md) | When it goes to war, makes peace, trades and shares its island, with the tests |
| [Your own games](human-games.md) | How to play the bench maps in the Industrialist's seat and keep the saves |
| [Seed 20 comparison](seed-20-comparison.md) | What the player and four Industrialists did at the same decisions, and five rules to test |
| [Evidence](evidence.md) | Three saves, taxes, trade, production comparisons, the war with Blue and limits of inference |
| [AI audit and experiments](audit.md) | Existing code, gaps, test cases and a suggested first experiment |
| [Implementation plan](implementation-plan.md) | Shared AI upgrades, Industrialist decisions, save compatibility and release checks, with the status of each step |
| [Capital supply](capital-supply.md) | Why the giant capital stopped growing, and the change that lets it order what is missing |
| [Second merge](merge-2820.md) | Merge at `2820bfde`, measured on equal maps; seeds give other maps since #1063 |
| [Third merge](merge-3e69.md) | Merge at `3e691eed`: new save, rule and mission numbers, saves of unreleased builds that cannot be told apart, tests and gaps |
| [Wood colony](wood-colony.md) | A second island for wood at the start: measured with 5 and 3 foresters, not merged |
| [Main stage exit and raids](main-gate.md) | Leaving the main stage earlier: not merged. The base's 6 of 32 was luck (17 of 64), sudden collapses are small raids |
| [Own goods first](own-goods.md) | Holding ascents until the computer makes its citizens' goods: not merged, 40 % fewer residents. In the base 10 of 11 sudden falls have an enemy landing |
| [Towers against raiders](raid-towers.md) | Stone towers against soldiers in a city, paid with the ships' cannons: 68 to 47 of 320 seats collapse, early sudden falls 51 to 20. Merged |
| [The 13 collapses left](collapses-13.md) | Eight run out of goods and gold, four are lost to landings, one pays its gold to the pirates. Computers pay pirates again and again, half of the time while at peace |
| [Paying the pirates once](pirate-payments.md) | The repeated payments are fixed: computers end richer, collapses do not change (47 to 50 of 320 seats). Merged |
| [No second town](no-second-town.md) | New base with the game's own values: 13 of 64 Industrialists collapse. Forbidding its second town makes it worse (22 of 64, residents 948 to 609): not merged |
| [Emergency freight](freight-relief.md) | Small urgent runs, armed freighters and the diagnosis of waiting cargo: built and unit tested, no games run |
| [Military behaviour](military-behaviour.md) | Defence, fleet, landings, sieges and the army after a war: what was added, exceptions, tests and gaps. Unit tested, three paired games |
| [Farm ground](farm-ground.md) | Houses and public buildings keep off the ground farms work from the first town plan on. No proven effect on farm ground and neutral on growth over 80 paired games; public buildings still take most of it |
| [Town plan](town-plan.md) | Reserved service plots, open house blocks, fuller farms and safe redevelopment. Since 31 December the capital plans them with its first market, and every house gets a road; neither is benched. Lower than the base in six long games, not benched at scale |
| [Next rise](next-rise.md) | Ascents pause before food or goods run out, home production and purchases for the next rise, and recovery after a lost capital. Unit tested, four paired games |
| [Early tools](early-tools.md) | Ore mine, smelter and toolsmith before other spending, and bounded holds for a mine. Unit tested, two paired games |
| [A quarry for the tool chain](quarry-first.md) | A rich capital skipped the order with its quarry and waited 50 minutes for bricks. Now quarry and stonemason come first once rock lies in its land: own tools at minute 61 instead of 83 in one replay, four generated games unchanged |
| [Early alcohol](alcohol-tax.md) | A small vineyard colony before the ore mine, and a stonemason that finds its site: 80 paired games, residents 963 to 1,083, 11 to 8 collapses, clear only on seed 20. Merged |
| [Small later suppliers](small-suppliers.md) | Later supply colonies at the cost of their first plantation: 80 paired games, 8 to 12 collapses, residents 1,083 to 1,052. Not merged; low cash and missing islands hold the colonies back, not the flat 3,000 gold |
| [More toolmakers](toolmakers.md) | Toolmakers for idle iron, kept running near debt: tools made 826 to 2,101 t, 80 paired games neutral (8 to 7 collapses, residents 1,083 to 1,052). Merged. Smelters leave the last 10 t of wood to buildings: church earlier in 4 of 12 games, 80 paired games neutral. Merged. Also what the first church waits for: bricks and wood more than ground |
| [Selling trips](selling-trips.md) | Idle ships sell surplus tools, alcohol and bricks at other players' Kontors: 80 paired games, median gold 312,689 to 400,670, residents −42 ± 48, collapses 5 to 8. Also public buildings built and torn down in a loop: tear-downs 72 to 12 in 12 games, collapses 7 to 5. Both merged |
| [Handoff, 30 December](handoff-30-dec.md) | Current state, open work in order, how to build and run the games |
| [Decisions plan](decisions.md) | Where the Industrialist still decides as Settler, and the next strategy changes in order |
| [Fresh games](step7.md) | Eligibility, save compatibility and the matched character draws. Final qualification remains open. |
| [Residential atlas](residential-atlas/index.html) · [Centre comparison](residential-atlas/cores.png) | Six districts, 1,182 houses and 71 complete eight-house blocks |
| [Farm atlas](farm-atlas/index.html) · [Field comparison](farm-atlas/fields.png) | 26 settlements and 1,773 crop farms, with selectable field areas |

Open the HTML files locally in a browser. They embed the derived map data and work offline. The PNGs are previews. No original saves, game assets or player installation are required.

## How to use this reference

The [decision guide](playbook.md) records what the player said they do. The [evidence](evidence.md) distinguishes recorded orders, historical flows and controlled tests. The [audit](audit.md) proposes engineering work. A habit, a measured outcome and an AI target are three different things. For example, 35% is the observed aristocrat rate. The decision is to maximize tax while people stay happy. The AI should evaluate that condition using the current rules.

The strongest recurring pattern is to remove a constraint before expanding. Prepare a supplier before reclaiming industrial land, stock the destination before rebuilding, and secure the economy before retaliating. When supplies fail, restore deliveries immediately and diagnose the underlying constraint in parallel.

## Continuation

Resume the integrated playstyle work from the [29 December handoff](handoff-29-dec.md).

Branch `p0mz0r/industrialist` starts at `22736d55`. The audit describes that committed baseline only. The [first food and freight results](food-and-freight.md) cover shared Improved AI changes. The [sprawl port results](sprawl-port.md) start with the giant-island baseline.
