# The Industrialist

The Industrialist [concentrates growth](implementation-plan.md#growth-scope) in one large capital and settles other islands to supply it. It sells surplus from the start, reserves materials for growth and prefers a working supply line to a second residential town. It goes to war for a concrete objective. The [playbook](playbook.md) records the player's preferences. The notes below describe what the computer implements.

## Decisions

* **Where to settle.** Scout while the ship is cheap to run. Look for contiguous building land and accessible veins. [Land and suppliers](decisions.md) explains why room for another city alone is insufficient. A nearby timber outpost frees the capital's land for [districts and housing](town-plan.md).
* **What to build first.** [Early alcohol](alcohol-tax.md) increases tax receipts. [Domestic tools](early-tools.md) reduce dependence on imports and [additional smiths](toolmakers.md) turn spare iron into saleable stock. [Hold ascents](supply-hold.md) when deliveries fall short. The opening and demand estimates come from [observed play](human-games.md).
* **What to ship.** Choose a [crop the capital needs](colony-crop.md), check [wood for the founding cargo](rich-colony.md) and size [production](crop-capacity.md) to demand. Count [actual freight](food-and-freight.md) before [bidding for imports](colony-bids.md).
* **How to recover.** The [Grez example](grez.md) explains why the capital can [add taxpayers in a deficit](deficit-housing.md) and why a sale should not [restart every idle producer](producer-restarts.md).
* **When to fight.** [Diplomacy](diplomatic-behaviour.md) decides whether to fight. [Defence](main-gate.md) and [military orders](military-behaviour.md) cover raids, fleets and landings.

Some changes apply to all Improved characters. Each town gets a [refresh turn](refresh-turns.md). [Peacetime walls](peace-walls.md) compete with founding and shipyard reserves. [Debt recovery](debt-recovery.md) accounts for army upkeep and uninhabited colonies. Classic computers draw no character.

## Rules and persistence

Character 5 follows Aggressor 4. Fresh Improved games enable both independently. Each computer draws among the least represented eligible characters. The saved pool survives even before the draw. Missing [RULE](../formats/o1602-save.md) keys 64 and 69 disable Aggressor and Industrialist respectively. Network protocol 46 separates these simulation rules from 45.

The writer selects the lowest sufficient [AIST layout](../formats/o1602-chunk.md#simu). Version 29 adds fleet defence, 30 the character, 31 timber expeditions and outposts, 32 remembered attackers, 33 unfinished refresh rounds and 34 service plots. These layouts have no mountain crossing. An active crossing selects 35, which supports all of them. Read version 27 as upstream crossing data. If that fails, skip the incompatible computer state and plan again, as for trial version 28. Keep the writer selection in `ComputerPlayers::state_version` and the archive gates in sync.

## Distances and materials

The player's wood colony had five foresters. Three did no better in comparisons. A ten-minute wait for the first wood shipment sets the supply horizon. Allow 90 seconds each way for a nearby island, a distance available on seeds 17 to 19. A planned crop colony waits at most one 30-minute budget horizon for bricks so a stalled plan cannot tie up materials indefinitely.

## Measuring a change

Follow the [measurement guide](../ai-measurement.md) for data and setup. For example, run a fresh game and inspect the actual assignments.

```sh
o1602-tool bench --seed 17 --players 5 --level 2 --ai open1602 --industrialists 1 --minutes 60 --period 10 --per-player --out with.o1602
o1602-tool aggressor with.o1602
```

Repeat with `--industrialists 0` and a separate output file to compare pools. The switch controls eligibility in a fresh game. It cannot force a particular seat. Compare changes to the character on matched seeds, starting phases and seats with eligibility on in both builds. Track residents, losses from peak, net income, shortages and freight delivered. A ship order alone proves no delivery. Set `O1602_AI_LOG=1` for decision traces and closed-minute food flows in units of 1/32 t. Add `--reload-at 30` to compare a reloaded game with continuous play.

## Limits

Growth depends on the map, the deal and the start phase. The [town comparisons](town-plan.md#paired-games) show no growth gain. Check that the decision fired before interpreting a change in the final population.
