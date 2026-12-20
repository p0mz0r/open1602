# Defense, retaliation and peace

Results of [implementation plan](implementation-plan.md) step 6. Only the shared tactics are done; character-specific war initiation waits for step 5.

## Step 6 (shared tactics)

Branch `p0mz0r/industrialist-defense` from `61deed9d`. Fixture tests are in `tests/unit/test_ai_landing.cpp` (`ai defense:`). Each change has its own commit and touches only Improved AI paths (`rivals()`). Classic AI, scripted seats, pirates and difficulty rules are unchanged. The golden and arena tests pass without updates.

| Item | Test shows | Change |
|---|---|---|
| Surprise landing on a colony, no local reserves | Already right: an armed, healthy ship goes home for troops (mission 1) | None, regression guard |
| Same, with local reserves (3 against 2) | Already right: no ship sent | None, regression guard |
| Only ship damaged, or on a supply run | Already right: no ship taken (`takes_landing`), civilian supply goes on | None, regression guard |
| Home island threatened too | **Mistake**: home sent its troops anyway once 4 stood at the Kontor, leaving 2 against 2 | Home keeps a quarter more than the enemy soldiers on its island plus one, besides the four that go (`recruit`) |
| Peace: ship shelling an outpost (mission 3) | **Mistake**: the mission never ended, so the ship never went back to freight or patrol | Mission ends when peace is signed, the outpost is gone or it changed to the computer (`missions`) |
| Debt with a scenario's fixed army | **Mistake**: debt disbanding cut a `kFixedArmy` army down to half the inhabitants' army | Fixed armies are not disbanded. In debt they still add no units |

Fixture measurements:

- Home threatened: 6 of 6 soldiers stay home against 2 intruders. Before, up to 4 boarded and left 2.
- Outpost ship: free on the first logistics pass after peace. Before, never.
- Fixed army in debt: 4 of 4 soldiers kept. Before, one disbanded every recruit pass.

Checked in code and left unchanged:

- Intruders inside a city: castles release all trained units and every free soldier goes for the nearest intruder (`defend`). Covered by `test_ai_military.cpp`.
- Emergency recruiting beyond the budget while intruders stand in a city. Covered.
- Towers: `recruit` builds one tower per market when cannons and budget allow, also during an emergency. No landing-specific tower placement.
- Landings, breaches and shellings end on peace (`plan_landing`, mission 7, breach). The ship goes home, unloads and returns to freight. Cargo is checked through `free_holds`.
- At peace, soldiers on islands without an own city are disbanded and the rest gather at the Kontor. Covered. Excess troops beyond the target are disbanded only in debt. That is the existing design: disbanding costs gold, and the budget follows the goal.

Open:

- **Enemy fleets.** Done, see [Fleet tasking](#fleet-tasking).
- The troop ship to a colony is still the strongest free ship (`best_armed_ship`), not the nearest one.
- Character-specific initiation (observed attacks, trusted partners, essential land, deferring war during recovery) waits for step 5.

## Fleet tasking

Branch `p0mz0r/industrialist-fleet` from `72ea4b1d`. This is the deferred part of step 6: what the computer does about a hostile fleet. The code is `fleet_defense` in `ai_military.cpp`, called from `logistics` for Improved computers only (`rivals()`). It uses ship mission `kMissionDefend` (15) with the island as parameter. Fixtures are in `tests/unit/test_ai_landing.cpp` (`ai defense:`).

How it works:

- **Threat.** A hostile fleet counts within 16 tiles of an island with an own city (`near_island`, the landing code's rule). It is made of armed ships of a hostile player that are not under the white flag. Pirates are left out, because the white-flag code (`pirate_near`) already handles them. Fleet strength is the sum of `ship_strength(health, cannons)`. The cannons are the seen ones: `guessed_cannons` below the top difficulty, the same rule as `seen_cannons`.
- **Own force.** Ships already defending this island, plus the free ships (`free_warships`: healthy, armed, no mission, no supply run, no troops aboard). The colony ship and the colony plan ship are left out. A free ship patrolling another threatened island stays with that island. A ship defending one island is never counted for another. Supply runs, food relief included, are never taken. The logistics pick their supply ship before `fleet_defense` runs.
- **Small fleet** (own strength above the fleet's): every counted ship gets an attack-move order against the hostile ship nearest the island's middle. They all get the same target, so they fight together and not one by one.
- **Fleet it cannot beat:** only the ships patrolling the island or lying off it go to the island's Kontor, under its towers. Ships elsewhere stay where they are. The civilian supply runs go on as before.
- **Threat gone** (sunk, sailed off, or peace): defenders stop, return to mission 0, and the logistics give them freight or patrols again. A damaged defender (`healthy` false) leaves at once. The yard calls it as before.

| Scenario | Test shows (before) | Change |
|---|---|---|
| 3 own ships against 1 | **Mistake**: met one by one on patrol. The enemy was not sunk in 5 min. 1280 of 4800 hull lost, 128 of it before the first own hit | Free ships meet it together. Sunk in 38 s, 640 hull lost, 0 before the first hit |
| 1 against 3, 2 against 4 | **Mistake**: patrols sailed past the stronger fleet. 1 of 1 and 2 of 2 sunk | Ships patrolling or lying off the island wait at the Kontor. 0 lost |
| Another island threatened too | (new code) | Its defender stays with it, and free ships go to the first island |
| Threat gone (peace) | (new code) | No ship stays on `kMissionDefend`. They return to freight and patrols on the next logistics pass |

Bench: `o1602-tool bench giants.o1602 --minutes 60 --per-player` (a copy, SHA-256 `fddba221…`), frozen exes from before and after, run on the same save. Both end saves are byte-identical (state hash `ce701350b8ae8f14`), and the AI log has no `fleet off island` line. **No fleet came near an Improved computer's island that hour, so the bench shows no effect.** No ships were lost. Every computer kept or gained ships (player 1: 4 to 10 ships, 3: 12 to 15, 7: 12 to 14, 11: 12 to 13, the rest unchanged). After 60 minutes, players 1/2/3/7/8/9/10/11/12 had 2552/1471/5371/4452/2434/3843/2635/5538/180 inhabitants and 1043/97725/67113/42285/962/131306/20495/89652/−292532 gold, the same in both runs. A save with real naval war is still needed to measure the effect in a game.

Classic AI, scripted seats (`kNoFleet` returns before the logistics run), pirates and difficulty rules are unchanged. The golden and arena tests pass without updates.

Open:

- Pirate fleets do not trigger fleet defense. They are left to the white flag and the engage rule.
- "Protect civilian supply" goes only as far as keeping the warships at the Kontor where the supply ships berth. Supply ships are not escorted or held back, and there is no fixture for gaps in civilian deliveries.
- The troop ship for a colony is still the strongest free ship (`best_armed_ship`), not the nearest one.
- War initiation by character waits for step 5.
