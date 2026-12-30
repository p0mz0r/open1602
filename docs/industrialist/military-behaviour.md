# Military behaviour

How the Industrialist carries out a war: defence, fleet, landing, siege and the time after. The decisions come from the [decision guide](playbook.md#diplomacy-and-war). Whom it attacks, when it asks for peace and what it signs belong to diplomacy and are not changed here.

Every change below applies to the Industrialist only. Other characters, the classic computer players and the pirates keep their behaviour. No saved state was added.

**Evidence so far: code, unit tests and [three paired games](#three-paired-games). They show single decisions, not an effect on wars or growth.**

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
| Big yard against pirates | Pirates without peace did it harm lately, or have an armed ship off an own island: the city with the small yard asks for the big one before its district growth and its stage's list | Only once the big yard is unlocked, and paid from the usual budget. Not while food is short or materials are kept for the ore mine or another toolsmith ([details](#the-big-yard-under-pirate-pressure)) | `test_ai.cpp`: "builds the big shipyard ahead of its list while pirates press" |
| Cannoneers first | At war or arming, the castle trains cannoneers before musketeers | Only with cannons to spare | "trains cannoneers first for its war" |
| Landing sized to the defenders | Without towers too, the convoy grows until it beats the soldiers on the island with a quarter to spare | One shipload for an undefended city. If all ships are too few, the war notes the party it lacks | "sizes its landing to the soldiers on the island" |
| Landing sized to every tower at its goals | The plan counts the towers over every market and the Kontor of the city, not only those over the straight way to the first market. Warships shell those they reach, the party is sized for the rest | Too few soldiers or ships: no attack, the war arms for the party it lacks | "sizes its landing to the towers over every market" |
| Landing together | Loaded ships wait at home until the rest of the attack has boarded, then count the defenders again and turn back if they are too many. Only soldiers on ships ready to sail count, not those on a ship still boarding, moving or under repair | The wait ends with a ship's counter. Ships go on if own soldiers stand ashore, and at once if a ship of the attack has sailed | "troop ships leave together", "counts only the soldiers that sail with it" |
| Hold still for defenders | A party that is at least half cannoneers gets no new order while an enemy walks between one and two times its range away | Not for a standing enemy, one already in range, or on an island with an own city. It holds only in the first minute of every two on the war's clock, so a circling enemy cannot stop it for good | "stand while a defender walks up to their range" |
| Reinforcement | An outnumbered landing holds position even when no ship can bring more soldiers yet. Those ashore count when the next convoy is sized | When numbers are even and a ship is coming, the party still waits for the usual strength margin | "waits for the ship that reinforces it", "outnumbered party holds" |
| Far towers later | On an island with a hostile tower but no enemy soldier, the party first razes every building it can walk to while it stays 8 tiles beyond the towers' reach, the nearest first. Then it goes for the towers as before | Only the city of its war target, also beside an own city. Walls and gates are left out. The 8 tiles are the distance from which the engine's chase draws soldiers to a tower | "razes what stands far from a tower" |
| Services before houses | With no enemy soldier left on the island, the party goes for taverns, chapels, churches, baths, theatres, schools and colleges after the market and the Kontor and before the houses | Not a building within a tower's range or out of the party's reach. The doctor, wells, gallows and palaces are left out | "razes exposed services before houses" |
| Shared island | Beside its own city, soldiers raze the city of a settler player only if it is the target of their war plan. Otherwise those already razing stop, and all gather at the Kontor or go to the doctor | Natives as before. Enemy soldiers inside its own city are always met, those in the open only while no peace is offered. A party landed elsewhere also passes over the city of a third player on the way to its target | "beside its own city the Industrialist razes only the city of its war target" |
| Recovery after fighting | Once peace is offered, stranded troops can board a free ship and return home | The pickup avoids hostile tower fire | "party boards the ship and gets off at home after a peace offer" |
| Ships recalled from towers | Warships without troops that shell towers or a wall for a landing defend an own island when the free ships cannot meet the threat and these can. All go against a fleet, the nearest one against soldiers ashore | They stay if the free ships are enough, or if they would not outgun the fleet either. Damaged ships and those with soldiers aboard stay out of it. Not for pirates. Meanwhile the troop ship waits at home for its remaining tries instead of shelling alone | "ships shelling towers come home", "troops wait while its warships defend" |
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

## The big yard under pirate pressure

**Basis.** The playbook says: "The big shipyard becomes urgent when pirates do." In the seed 20 game the player rushed merchants for it because the pirates became a threat ([answers](seed-20-comparison.md#the-players-answers-29-december)).

**Before.** `need_shipyard` upgraded the yard only from the lists of the second merchants stage and the aristocrats, after their markets, castle, services and houses. A capital that still grows its districts tries those before any list. Threat information went to ships only: `fleet_defense` and the white flag. No building decision read it.

**Rule.** `yard_against_pirates` calls the same `need_shipyard` earlier in the visit when `pirates_press`. Either sign is enough, both only without a peace signed or offered:

| Sign | Existing source | Ends |
|---|---|---|
| Harm by the pirates, also far from its coast | `Relation::damage`, the "harmed lately" of the raids on nests | Fades by 1/256 every 5 seconds, cleared when it buys peace |
| An armed pirate ship within 16 tiles of an own island, not lying at its nest | `hostile_fleet`, as the coast defence sees it | When the ship leaves or sinks |

**What stays.** Price, materials, budget, unlocking, the limit on failed tries and the site search are those of `need_shipyard`. The small yard stays until the site for the big one is found. A visit that starts no search goes on with the list. A city without a yard keeps the rules for its first one.

**Limits.** The rule changes the order of building only. It saves no gold or materials for the yard, and it does not hurry the merchants that unlock it (`rises_for_milestone` does that with or without pirates). Heavy damage takes hours to fade, so the pressure can outlast the raid. **Shown by unit tests only: no game was run**, so nothing is known about its effect on fleets, growth or collapses.

## What the running attack did to freight

Read in the code before the second change: an attack never started while goods waited, and it never took a supply ship on an urgent run. Two holes were left. A ship carrying goods without a route could be taken for a landing or a shelling, and a shortage that began while the ships still boarded had to wait for the whole attack. Both are closed and tested.

## Traces of 29 December

Read in the code at `9a0f3bc3`, each shown by a test against the same situation with another character.

* **Shared island.** `island_enemies` lists everyone without a signed peace and `attack_orders` took the nearest of their cities. A declaration the Industrialist left unanswered, or its own peace offer, therefore still cost the neighbour its city, although landings and shelling already asked for a war of its own. The playbook accepts peace once an objective needs no more fighting.
* **Towers.** `fleet_defense` counted only ships without a mission and those shelling a Kontor. Ships shelling towers stayed there while a fleet or soldiers stood at home. The playbook tries to save every settlement and diverts the nearest ship that can still engage.
* **Outnumbered party.** On 29 December the player clarified that troops hold position until reinforcement becomes possible. This supersedes the earlier inference that a free ship should evacuate them. The AI cancels active advance and attack orders when outnumbered on a hostile island. Idle units can still defend themselves. The trip home is tested after a peace offer.
* **A ship still off the beach** never fetched anyone, because `boarding_water` reports no water to sail to when the soldiers can already board. The Industrialist's ship now boards them where it lies.

### Three paired games before the player's clarification

Seeds 17, 19 and 21, phase 0, 1,200 minutes, one Industrialist among five computers, decision log on. The build `b1ec3c23` (same code as `9a0f3bc3`) against this change.

| Seed | Result |
|---|---|
| 19, 21 | Same final save, byte for byte. One attack and two landings of the Industrialist in all |
| 17 | The first military difference is at 51,654 s: the war ends for lack of progress and 8 soldiers beside the neighbour's city on island 14 stop. This happens three times. Final state 4 cities and 1,190 residents in both, gold 289,035 against 262,629, 41 units against 51 |

One differing game says nothing about the effect on gold or units. No ship shelled towers in these games and no party was outnumbered, so **the recall and the trip home are shown by tests only**.

**The landed parties fall to towers, not to soldiers.** On seed 17 no landing met a defender in the field. Of 72 ship landings, 68 were gone within two minutes in the old build, and 80 of 83 in the new one ("gone" counts fallen and boarded, but no ship fetched any). A trip home comes too late there. The cause follows.

### Landings against towers

Seed 17 again, with a temporary log of every landed soldier each five seconds. The traced build at `e9aa2b99` ends with the same save hash as the untraced one, so the trace changes nothing.

**Deaths, not withdrawals.** The 83 ship landings put 429 soldiers ashore. 419 were off the map within three minutes. No ship fetched any and none had an order to board. No hostile soldier was in the field. All but four landings went to city 22/1.

**The first avoidable loss** is the first landing, at 35,901 s on island 14.

| | Towers counted | Soldiers needed | Party |
|---|---|---|---|
| Plan | 1, over the straight way to the first market | 3 | 4 |
| Orders ashore | 3, over any market or the Kontor as well | 9 | 4 |

Ashore the party was therefore too weak for its own orders. Because the Industrialist has a city on that island, it was told to wait at its own Kontor across the island, and walked there past two towers. All four were dead after 55 seconds. From 37,741 s on, the plan for city 22/1 saw no tower at all, while three stood over its other markets and the Kontor. Party after party was sent straight at them. 81 of the 83 landings were below the need that the orders ashore reckon with.

Plan and orders now count the same towers, for the Industrialist only. The towers are on islands it has discovered, and the orders ashore already used them.

| Seed 17, 1,200 minutes | Before | After |
|---|---|---|
| Ship landings / soldiers landed | 83 / 429 | 20 / 105 |
| Landings below the need | 81 | 1 |
| City 22/1 | stands | razed from 51,482 s by ten soldiers in two ships (needs 6), then two more |
| Cities of the attacked player at the end | 3 | 1 |
| Industrialist at the end | 1,190 residents, 289,035 gold | 1,091 residents, 99,020 gold |

Seeds 19 and 21 end byte for byte as before. **The Industrialist ends seed 17 poorer.** The course of the game differs from 28,214 s on, when the new plan first skips an attack, with six further wars instead of three. One game cannot tell whether that is the price of the change or chance.

**Not solved: the ringed tower on island 14.** 16 of the 20 remaining landings go there, 4 to 6 soldiers each against one tower (needs 3 or 4). Twelve parties were ordered at 30,14, a tree in the only way to the tower, the last four at the tower itself at 30,17. In the parties looked at step by step, soldiers walked to and fro between about 35,22 and 45,20, in and out of the tower's fire. The highest damage seen on the tower was 60 of 1,760.

**Why they turn: the engine's chase, not the order.** The plan's order is right and does not change on the way. The open way to the tower leads north round the mountain, over 42,18, 40,13 and 30,12. Two rules of `Military::decide` (`soldiers.cpp`) work against each other:

1. A computer's soldier without an enemy in range chases any hostile unit or tower up to 8 tiles beyond its range. That search sees 8 tiles in each direction. With the tower outside this window, it leads to the edge of the window nearest the tower: the dead end at 35,22, south of the mountain and under fire.
2. When that search finds no way, the soldier plans to its ordered target over 22 tiles and sets out on the long way north. At its next decision the chase replaces this way again.

Evidence, with saves of the old game (commit e2364174) loaded into dc047455 and four cannoneers added at the landing site for 300 s (the parties already ashore fight along):

| Save | Chases of the tower | Tower | With the chase of buildings switched off for the test |
| --- | --- | --- | --- |
| Minute 725, order at the tree | 187 | stands | They take the north way and fell the trees, then fall to the tower |
| Minute 840, order at the tower | 340 | stands | The tower falls |

The switch was a temporary change and is not in the code. The rule applies to every computer character, and to a plain walk as well as an attack, so no such order of the Industrialist avoids it. A cure belongs into the shared engine: a soldier whose ordered target is a building would have to keep its way instead of chasing a tower. That needs its own decision, because it changes all computers.

The player decided on 29 December to leave the engine as it is. The Industrialist instead razes what stands clear of the tower first (`clear_of_towers`). The same two saves, four cannoneers added at the landing site, 1,200 s, with and without the new order in otherwise the same build:

| Save | Buildings with a production record of the enemy city | Own soldiers on the island, start / end (before the four are added) |
| --- | --- | --- |
| Minute 725, before | 16 to 16 | 6 / 0 |
| Minute 725, now | 16 to 3 | 6 / 4 |
| Minute 840, before | 16 to 16 | 0 / 11 |
| Minute 840, now | 16 to 2 | 0 / 14 |

The tower at 30,17 stands in all four. Later landings arrive during the runs, so the soldiers at the end are not only those from the start. One island and two saves of one game.

In the [64 whole games](../../measurements/bench/combined-439144bc.csv) at `439144bc`, 63 end byte for byte as at `20c37eb6`: the situation does not come up there, and the new order touches nothing else. Seed 18 phase 975 differs from minute 780 on. The Industrialist ends with 71 soldiers and ships instead of 51, 1,280 residents instead of 1,277 and 342,646 gold instead of 472,973. One game cannot tell whether the lower gold is the price of the order or chance. The benefit is therefore shown by the replayed landings only.

**Holding and withdrawal play no part.** No enemy soldier stands on island 14 and the Industrialist has a city of its own there, so neither the earlier withdrawal nor the hold until help comes applies. The turning is the same at dc047455 when the old saves are loaded. A new seed 17 game at dc047455 (1,080 minutes) does not reach the situation: the Industrialist declares no war and lands nowhere. These are few cases on one island, so how often the chase costs a landing elsewhere is not known.

The plan also does not reckon the time to cut through what surrounds a tower, and a landing clears the count of failed attacks, so the same attack starts again.

## Gaps

* **A tower that can only be reached by a detour** is still attacked again and again: the engine's chase turns the soldiers back, see [landings against towers](#landings-against-towers).

* **The watch sees only what comes near.** Only known islands count, and only ships within 16 tiles of the island. A fleet on the open sea is not chased.
* **A yard whose water is covered by towers for 16 tiles is not watched.**
* **Relative strength** is judged by the number of soldiers on the island. Towers and individual troop health do not enter this comparison.
* **Holding is split by the war's clock**, not by the time the enemy came near. A party may therefore hold for less than a minute. An exact deadline needs saved state.
* **No walls or trees around raid towers**, and inland towers are not dismantled.
* **A shared island.** The engine lets idle soldiers of a computer player attack any hostile unit or building close to them, also while a peace is only offered. No order of the AI prevents this. Soldiers that stand beside the neighbour's buildings can still damage them until they have left.
* **Natives** and other choices of whom to fight are left to diplomacy.
* **Games.** A larger paired bench should show wars won, ships lost, freight delays and residents before this is called an improvement.
