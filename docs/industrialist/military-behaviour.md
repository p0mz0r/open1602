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
| Fleet against a fleet | In its own war, up to eight free warships gather at home and leave together against enemy ships off a known island of the enemy, the biggest warship first, when they outgun all ships there by a quarter | Only a ship so far from every tower that its attackers stay out of their fire. The gathering waits at most about four minutes for a ship. It ends with damage, a peace offer, a threat to an own island, or needed goods that no free ship can take | "go together against a fleet", "leaves without a ship that does not come" |
| Watch off a yard | With no such fleet to meet, two or three warships lie in the nearest open water out of tower reach beside a known enemy yard, and attack an armed ship that appears | Never one ship alone. They stay available for a landing, for shelling and for the defence of an own island | "lie off an enemy yard" |
| Extra ship for an expedition | In a war with four soldiers at the port and no ship able to land them, the fleet target rises by one | Not while a ship is away on the attack or against a fleet, damaged or waiting for cannons, or while in debt. Counted anew each time, so it never adds a second | "orders one ship when none can land its soldiers" |
| Large warships | A large yard builds the large warship | Falls back to the usual draw where the price or a commitment forbids it. The draw is still taken, so the random stream does not move | "builds the large warship when the gold allows it" |
| Cannoneers first | At war or arming, the castle trains cannoneers before musketeers | Only with cannons to spare | "trains cannoneers first for its war" |
| Landing sized to the defenders | Without towers too, the convoy grows until it beats the soldiers on the island with a quarter to spare | One shipload for an undefended city. If all ships are too few, the war notes the party it lacks | "sizes its landing to the soldiers on the island" |
| Landing together | Loaded ships wait at home until the rest of the attack has boarded, then count the defenders again and turn back if they are too many. Only soldiers on ships ready to sail count, not those on a ship still boarding, moving or under repair | The wait ends with a ship's counter. Ships go on if own soldiers stand ashore, and at once if a ship of the attack has sailed | "troop ships leave together", "counts only the soldiers that sail with it" |
| Hold still for defenders | A party that is at least half cannoneers gets no new order while an enemy walks between one and two times its range away | Not for a standing enemy, one already in range, or on an island with an own city. It holds only in the first minute of every two on the war's clock, so a circling enemy cannot stop it for good | "stand while a defender walks up to their range" |
| Reinforcement | A party ashore that is too small for the defenders waits while a ship boards or sails to join it. Those ashore count when the next convoy is sized | Without such a ship it goes on. The wait ends with the ship's own counters | "waits for the ship that reinforces it" |
| Services before houses | With no enemy soldier left on the island, the party goes for taverns, chapels, churches, baths, theatres, schools and colleges after the market and the Kontor and before the houses | Not a building within a tower's range or out of the party's reach. The doctor, wells, gallows and palaces are left out | "razes exposed services before houses" |
| Attacks only in its own war | Landings and shelling, against humans as against computers, need the player to be the target of its war plan | Not for a declaration it leaves unanswered, nor while its peace offer waits. Natives are no target of a war plan and stay as they were. Defence needs no target | "attacks a human or a computer only in a war of its own" |
| Kontor shelled | In its war, when no party can land and no attack is under way, a healthy empty warship shells a Kontor it reaches | Not from water a hostile tower covers. Ends when the Kontor falls, a tower appears or the hull is at 28 %. Ends at once, also on the way there, when the war plan drops the target, even if the peace is only offered. The ship leaves for needed goods that find no other ship, and for an own island in danger | "shells a Kontor it reaches", "shell a city no longer than its own war", "leaves a Kontor it shells", `test_ai.cpp`: "gives its ship to food that finds no other" |
| Freight before war | No new attack, shelling or fleet starts while an own city's needed goods wait for a ship. An attack that still boards at home is called off, and a fleet turns back, when such goods find no free ship | An attack with a party at sea or ashore goes on, so nobody is left behind. Ships shelling towers for it go on too, but turn back with an attack that is still at home | `test_ai.cpp`: "gives its ship to food that finds no other", "diagnosis of waiting cargo" |
| Cargo stays off attacks | A ship with goods aboard is not taken for an attack, a shelling or a fleet | | "with goods aboard joins no attack" |
| Party home after the war | On an island without an own city, once no enemy there is at open war (peace signed or offered) | Stays with an own city there | "party goes home once its war is over" |
| Army reduced after the war | Signed peace with every settler and nobody ashore: one soldier per pass is disbanded while the army is above its target, plus a quarter and one heavy unit | Not at war, arming or with peace only offered. Half of what the inhabitants call for stays, as does a scenario's fixed army. Taken from the island with most soldiers, so an outpost keeps its guard. The fleet stays | "disbands what it would not raise again" |

## Choices and their basis

* **28 %** is inside the player's 25–30 % and above the quarter at which the yard calls a ship from its job. With 25 % both rules would meet at the same hull.
* **Two towers of cannons** instead of the player's 50 t: the number is what `raid_towers` can use. More would be locked up on an outpost while the ships need cannons.
* **A quarter to spare** for landings is the margin `raid_strong` already uses.
* **Nearest ship without goods**: a loaded freighter keeps its trip, so emergency freight is preserved.

* **Two missions, no new state.** A fleet on its way and a watch off a yard use the saved mission of the fleet defence with the enemy's island as its parameter. The ship's order tells which of the two it is.
* **One minute of holding**: a defender walks from twice the cannoneers' range to their range in about 25 seconds.

## What the running attack did to freight

Read in the code before the second change: an attack never started while goods waited, and it never took a supply ship on an urgent run. Two holes were left. A ship carrying goods without a route could be taken for a landing or a shelling, and a shortage that began while the ships still boarded had to wait for the whole attack. Both are closed and tested.

## Gaps

* **The watch sees only what comes near.** Only known islands count, and only ships within 16 tiles of the island. A fleet on the open sea is not chased.
* **A yard whose water is covered by towers for 16 tiles is not watched.**
* **No withdrawal of a beaten party.** The playbook says to wait and reinforce. Without a ship bringing more soldiers, the party fights on as before.
* **Holding is split by the war's clock**, not by the time the enemy came near. A party may therefore hold for less than a minute. An exact deadline needs saved state.
* **No walls or trees around raid towers**, and inland towers are not dismantled.
* **A shared island.** Its soldiers there still go for the city of a player it is at open war with, whether or not that player is its war target. Only landings and shelling ask for one.
* **Shelling of towers** for an attack does not stop for an own island in danger.
* **Natives** and other choices of whom to fight are left to diplomacy.
* **Games.** A paired bench should show wars won, ships lost, freight delays and residents before this is called an improvement.
