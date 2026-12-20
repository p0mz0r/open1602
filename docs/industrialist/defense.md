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

- **Enemy fleets.** No defensive tasking sends warships against a hostile fleet. Idle and patrolling ships fight only what is in range (`naval.cpp` engage rule), and damaged ones go to the yard (`yard_service`). Concentrating free warships against a small fleet and keeping them home against a large one would be a new behavior. It needs a bench run, not just a fixture, so it is deferred.
- The troop ship to a colony is still the strongest free ship (`best_armed_ship`), not the nearest one.
- Character-specific initiation (observed attacks, trusted partners, essential land, deferring war during recovery) waits for step 5.
