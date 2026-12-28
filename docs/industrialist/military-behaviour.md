# Military behaviour

How the Industrialist carries out a war: defence, fleet, landing, siege and the time after. The decisions come from the [decision guide](playbook.md#diplomacy-and-war). Whom it attacks, when it asks for peace and what it signs belong to diplomacy and are not changed here.

Every change below applies to the Industrialist only. Other characters, the classic computer players and the pirates keep their behaviour. No saved state was added.

**Evidence so far: code and unit tests. No games were run, so the effect on wars and growth is not measured.**

## Matched by the shared code, left as it is

| Playbook | Shared behaviour |
|---|---|
| Two or three towers near a landed force | `raid_towers` builds up to two at the soldiers, paid with stock or a ship's cannons ([measured](raid-towers.md)) |
| Return damaged ships fully repaired | The yard repairs to the full hull and keeps the ship until then |
| Remove threatening towers first, clear what blocks the way | `shell_towers`, `breach_target`, `way_in` |
| Destroy markets for territorial support | `attack_orders` goes for the market, or the Kontor without one |
| Reinforce a party ashore | A further shipload goes to the island where its own soldiers stand |

## Added

Tests are in `tests/unit/test_ai_landing.cpp` unless named otherwise.

| Behaviour | Trigger and action | Exceptions | Test |
|---|---|---|---|
| Every settlement defended | Soldiers in its city: raid towers there, whatever the number of people | The shared limits of two towers, gold and cannons | "raid towers", outpost of 10 people |
| Cannons for outposts | The supply ship loads the cannons of two stone towers less what the outpost holds, the same amount at both stops | Whole towers only. Home keeps what its own towers and castle need and at least 1 t. Nothing while cannons are already under way | `test_ai.cpp`: "takes the cannons of two towers to an outpost" |
| Nearest ship against a landing | A soldier in its city within reach of a ship's cannons from open water: the nearest free warship fires at it | One ship per island, none with goods or a damaged hull. A hostile fleet comes first | "nearest warship fires at soldiers inside its city" |
| Biggest warship first | A defending fleet fires at the hostile warship with the most hull, the nearest of equals | Merchants count as smallest | "fire at the biggest warship first" |
| Withdrawal at 28 % | A ship leaves a fight, a breach or a shelling at 36 of 128 of its hull. Others leave at 75 %. Plans to shell towers count the same hull | A free ship joins only above 75 %, so a damaged one goes to the yard first. Routine freight keeps the 75 % line | "fights until 28 % of its hull is left" |
| Pirates sunk off its coast | Pirates at war with it near an own island, its free warships outgun them | Not at a nest, not at peace. If outgunned, the shared white flag rules apply | "sinks a pirate off its coast only where it outguns it" |
| Nests left intact | No attack on a pirate nest that did it harm | | "leaves a pirates' nest that harmed it standing" |
| Extra ship for an expedition | In a war with four soldiers at the port and no ship able to land them, the fleet target rises by one | Not while a ship is away on the attack, damaged or waiting for cannons, or while in debt. Counted anew each time, so it never adds a second | "orders one ship when none can land its soldiers" |
| Large warships | A large yard builds the large warship | Falls back to the usual draw where the price or a commitment forbids it. The draw is still taken, so the random stream does not move | "builds the large warship when the gold allows it" |
| Cannoneers first | At war or arming, the castle trains cannoneers before musketeers | Only with cannons to spare | "trains cannoneers first for its war" |
| Landing sized to the defenders | Without towers too, the convoy grows until it beats the soldiers on the island with a quarter to spare | One shipload for an undefended city. If all ships are too few, the war notes the party it lacks | "sizes its landing to the soldiers on the island" |
| Landing together | Loaded ships wait at home until the rest of the attack has boarded, then count the defenders again and turn back if they are too many | The wait ends with the shared counter. Ships go on if own soldiers stand ashore or a ship of the attack has sailed | "troop ships leave together" |
| Hold still for defenders | A party that is at least half cannoneers gets no new order while an enemy walks between one and two times its range away | Not for a standing enemy, one already in range, or on an island with an own city | "stand while a defender walks up to their range" |
| Kontor shelled | In its war, when no party can land and no attack is under way, a healthy empty warship shells a Kontor it reaches | Not from water a hostile tower covers. Ends when the Kontor falls, a tower appears or the hull is at 28 % | "shells a Kontor it reaches" |
| Freight before war | No new attack or shelling starts while an own city's needed goods wait for a ship | Attacks already under way go on | `test_ai.cpp`: "diagnosis of waiting cargo" covers the check, not its use before an attack |
| Party home after the war | On an island without an own city, once no enemy there is at open war (peace signed or offered) | Stays with an own city there | "party goes home once its war is over" |
| Army reduced after the war | Signed peace with every settler and nobody ashore: one soldier per pass is disbanded while the army is above its target, plus a quarter and one heavy unit | Not at war, arming or with peace only offered. Half of what the inhabitants call for stays, as does a scenario's fixed army. Taken from the island with most soldiers, so an outpost keeps its guard. The fleet stays | "disbands what it would not raise again" |

## Choices and their basis

* **28 %** is inside the player's 25–30 % and above the quarter at which the yard calls a ship from its job. With 25 % both rules would meet at the same hull.
* **Two towers of cannons** instead of the player's 50 t: the number is what `raid_towers` can use. More would be locked up on an outpost while the ships need cannons.
* **A quarter to spare** for landings is the margin `raid_strong` already uses.
* **Nearest ship without goods**: a loaded freighter keeps its trip, so emergency freight is preserved.

## Gaps

* **No offensive fleet.** Nothing waits near an enemy yard to intercept new ships, and five to eight ships do not gather outside tower range. Ships gather only to defend an island, to shell towers and to land.
* **Services are not chosen as targets.** The order stays towers, market or Kontor, then houses. Schools, taverns and churches get no priority.
* **No withdrawal of a beaten party.** It is reinforced by the shared rule or stays.
* **No deadline for holding still.** An enemy that walks to and fro between one and two times the range holds the party as long as it walks. A deadline needs saved state.
* **No walls or trees around raid towers**, and inland towers are not dismantled.
* **Natives** and other choices of whom to fight are left to diplomacy.
* **Games.** A paired bench should show wars won, ships lost and residents before this is called an improvement.
