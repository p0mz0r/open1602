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

## Naval measurement

Branch `p0mz0r/industrialist-naval-bench` from `9151f797`. Mechanism stage ([ai-measurement](../ai-measurement.md)): 3 games, 150 minutes each from a start save, one phase. **Evidence: mechanism, n=1 per case, no significance.** The script, config, metrics script, hashes and `summary.jsonl` are in [`measurements/industrialist-naval`](../../measurements/industrialist-naval/). No AI code was changed.

### Arms

Three frozen `o1602-tool` exes (SHA-256 in `hashes.sha256`):

- `61deed9d`: industrialist before step 6.
- `9151f797`: industrialist with step 6 merged.
- `ctl`: `61deed9d` merged with `ae22e630` (bounded search steps). `af1656b6` brings that change in between the two commits above. It changes peacetime building from the first minutes in cities of 48 houses and more, so `61deed9d` and `9151f797` diverged after 100 s, before any war. **Step 6 alone is `ctl` against `9151f797`.** Those two give the same state hash at every 10-minute mark until the first fleet-defense order. In all three cases the first log difference is the first `fleet off island` line.

### Cases

The giants bench had no fleet near an island, so new games were made: 6 computers on a 612x429 own world, level 3, written after 5 minutes. Each ran 400 minutes with the after exe and `O1602_AI_LOG=1` to find the wars, and every run had some. The start saves were taken a few minutes before the first war.

| Case | Base save (SHA-256) | Start | Conflict in the after run |
|---|---|---|---|
| s11 | seed 11, natural characters (`91af9ac2…`) | min 210 (`22dc59ed…`) | Conqueror 2's war plans against 0 (razed) and 8. Player 8 is razed in the after arm only. 16 threat episodes, 12 landings |
| s5 | seed 5, natural characters (`f535d807…`) | min 225 (`18e343f7…`) | War plans of 0 against 2 and 3, ally 7 joins, then a surprise conquest of 7 against 1. 36 episodes, 35 meet passes |
| g11 | s11 with every computer an aggressor (`24a4e660…`) | min 245 (`b62485f9…`) | Surprise raids and ally wars among all six. 106 episodes, 77 meet passes |

Runs: `bench <save> --minutes 10 --period 10 --per-player` chained 15 times per arm. The ships are counted with `o1602-tool state` between calls, so "lost" means a drop in a player's ship count between two 10-minute marks. Same exe, same save: the state hash is identical on a rerun.

### Before/after, step 6 alone (`ctl` → `9151f797`, end of 150 minutes)

Lost = ships lost / of them warships. Food = samples of the computer's own `food_short` (one per city every 10 min). Tools = `track city` samples with 0 tools. Fleet passes, meets, ends (clear/damaged), episodes and mean episode length are from the after arm. The before arms have no such code.

| Case | Player | Lost | Inhabitants | Gold | Op. income/min | Food / tools short | Fleet passes (meet) | Defend ends clr/dmg | Episodes, mean s |
|---|---|---|---|---|---|---|---|---|---|
| s11 | 0 | 5/1 → 6/1 | 0 → 0 | 69 → 61 | 0 → 0 | 0/0 → 0/0 | 83 (0) | 1/1 | 3, 287 |
| s11 | 1 | 0 → 0 | 777 → 798 | 5258 → 8164 | 136 → 31 | 1/0 → 0/0 | 0 | | |
| s11 | 2 | 0 → 0 | 534 → 592 | 3417 → 562 | −12 → 190 | 0/0 → 0/0 | 5 (0) | | 1, 50 |
| s11 | 3 | 0 → 0 | 833 → 714 | 4057 → 418 | 649 → 102 | 0/0 → 0/0 | 0 | | |
| s11 | 7 | 0 → 0 | 820 → 758 | 3736 → 1068 | 544 → 180 | 0/0 → 0/0 | 0 | | |
| s11 | 8 | 0 → 2/0 | 697 → **0** | 1072 → −4005 | 12 → −25 | 1/4 → 2/0 | 74 (0) | | 12, 62 |
| s5 | 0 | 0 → 1/1 | 972 → 745 | 3622 → 686 | 583 → 90 | 1/0 → 0/0 | 42 (16) | 5/0 | 10, 41 |
| s5 | 1 | 0 → 1/0 | 619 → 530 | 1450 → 1307 | 377 → 451 | 0/0 → 0/2 | 53 (0) | | 5, 104 |
| s5 | 2 | 3/0 → 3/0 | 0 → 0 | −496 → −502 | 0 → 0 | 0/0 → 0/0 | 49 (0) | 1/0 | 2, 250 |
| s5 | 3 | 0 → 4/0 | 274 → **0** | −539 → −3173 | −315 → −330 | 0/6 → 1/7 | 71 (7) | 5/0 | 13, 55 |
| s5 | 7 | 2/0 → 0 | 809 → 864 | 3068 → 826 | 327 → 218 | 0/0 → 0/0 | 19 (12) | 6/0 | 6, 35 |
| s5 | 8 | 3/0 → 0 | 218 → 861 | 763 → 373 | −31 → 246 | 0/15 → 0/0 | 0 | | |
| g11 | 0 | 1/0 → 5/0 | 740 → 735 | 1142 → 1046 | 313 → 178 | 0/1 → 0/0 | 555 (4) | 2/1 | 36, 170 |
| g11 | 1 | 2/0 → 0 | 80 → 14 | −3565 → −9345 | −90 → 12 | 0/3 → 5/5 | 72 (9) | 5/0 | 18, 40 |
| g11 | 2 | 1/0 → 0 | 676 → 1139 | 1154 → 1142 | 233 → 425 | 0/13 → 0/9 | 292 (30) | 8/0 | 24, 141 |
| g11 | 3 | 0 → 0 | 713 → 848 | 931 → 731 | 74 → 245 | 0/0 → 0/2 | 74 (34) | 26/2 | 19, 40 |
| g11 | 7 | 0 → 1/0 | 102 → 642 | −22430 → 237 | −235 → −252 | 3/0 → 0/6 | 35 (0) | 2/0 | 8, 44 |
| g11 | 8 | 0 → 1/0 | 856 → 792 | 708 → 225 | 283 → 129 | 0/0 → 0/4 | 3 (0) | | 1, 30 |

Case totals (all six computers), `61deed9d` / `ctl` / `9151f797`:

| Case | Ships lost | Warships lost | Inhabitants | Players razed |
|---|---|---|---|---|
| s11 | 5 / 5 / 8 | 0 / 1 / 1 | 3969 / 3661 / 2862 | 1 / 1 / 2 |
| s5 | 0 / 8 / 9 | 0 / 0 / 1 | 4500 / 2892 / 3000 | 1 / 1 / 2 |
| g11 | 9 / 4 / 7 | 3 / 0 / 0 | 3979 / 3167 / 4170 | 0 / 0 / 0 |

Tick cost, each exe alone, the first 20 minutes from each start save (fleet defense acts in all of them), `--wall --repeat 3`, mean µs per tick (the computers' step in brackets):

| Case | `61deed9d` | `ctl` | `9151f797` |
|---|---|---|---|
| s11 | 403 (319) | 402 (306) | 401 (323) |
| s5 | 524 (444) | 528 (452) | 521 (440) |
| g11 | 568 (474) | 538 (440) | 524 (423) |

The spread between cases is wider than any difference between arms: **no measurable tick cost**. The tick means of the parallel 10-minute runs are left out. They ran 3 to 6 at a time and the CPU clock has 15.6 ms steps.

### What the mechanisms did

- **Fleet defense fires often, but mostly finds nothing to send.** There were 1427 `fleet off island` passes in the three after runs. In 1181 (83 %) the computer had **no free healthy armed ship** for the island (`0 ships`), so the pass did nothing. Ships were sent on 112 meet passes and on the rest at the Kontor. 61 defense missions ended `clear` and 4 `damaged`.
- **Meets did not stop the losses.** Most ships lost were merchant ships, and the after arm lost more in all three cases: 17 → 24 in total, 1 → 2 warships. Two players were razed in the after arm that survived in `ctl` (s11 player 8, s5 player 3), and one survived that nearly died in `ctl` (g11 player 7: 102 → 642 inhabitants). One phase per case cannot separate this from chance: `61deed9d` against `ctl`, which have no difference in war code, already moved the case inhabitants by +8 % to +56 % (3661 → 3969, 2892 → 4500, 3167 → 3979) and the ships lost by −5 to +8. **No gain or harm is shown.**
- **Threats last long.** The mean episode per player is 30 to 290 s. A few last much longer: g11 player 0 had 6130 s of threat in 36 episodes over 150 minutes, mostly with no ship to send.
- **Civilian supply.** Food shortages (`food_short`) were rare in both arms (at most 5 samples per player). Tools stock-out samples moved both ways (s11: 4 → 0, s5: 21 → 9, g11: 17 → 26). Nothing points to supply runs being taken, and in code they never are.
- **Home reserve, outpost ship on peace, fixed army** (the first part of step 6) log nothing of their own and could not be traced in these runs. 9 / 13 `has fetched` and 6 / 5 `calls its attack off` lines (after / ctl) show the landings working in both arms.

### Behavior worth a look (described, not changed)

1. **Threats outside a declared war.** In g11, 864 of 1031 passes (84 %) came while the computer was in no declared war. `end_war` only *offers* peace. Until the other side signs, `hostile()` stays true, both for `fleet_defense` and for combat. So the ships of a former enemy, armed merchant ships too (strength 4 to 6 is a single lightly armed ship), stay "fleets" and draw attack-move orders. This is consistent with the engine's rule (combat also fires on no-peace). Whether defenders should chase them after a raid has ended is a design question.
2. **Release and recommit churn.** A hostile ship moving along the 16-tile ring around near islands (g11 player 3: islands 14 and 20) makes the defender end `clear`, go back to freight, and get picked again 110 to 650 s later. That one player has 26 `clear` ends over 74 passes. Each release goes through `stop_ship`.
3. **Equal strength waits.** `own > strength` is strict: one warship against one equal warship (s11 player 0, 16 against 16) waits at the Kontor. It was later damaged at another island's Kontor (`damaged` end, 15 against its 14), and player 0 was razed in both arms.
4. **Log volume.** `fleet off island … 0 ships lie at the Kontor` is written on every logistics pass (10 s) while a threat stands: 921 lines in g11 alone.
5. **A free ship counted but not sent.** `own 12, 0 ships lie at the Kontor` happens when the island can't win: free ships elsewhere count in `own` but are not sent (as designed), so `own` reads as a force the island does not have.

### Gaps

- One phase per case. Outcomes in these small, fast-collapsing games swing more from chance than from step 6 (see `61deed9d` vs `ctl`). A metric run would need several `--ai-phase` values per case.
- "Ships lost" is a drop in the count between 10-minute marks. A ship built and sunk within one segment is missed, and a captured ship counts as lost.
- Damage taken before the defense starts, per-ship hull and who owns the threatening ships are not in the AI log, so they are not measured. Time to clear is measured in the after arm only, because the before arms have no threat detection to time against.
- The home-reserve, outpost and fixed-army fixes are not exercised in a traceable way. The fixtures stay their evidence.

### Fleet fixes and the rest of step 6

Branch `p0mz0r/industrialist-fleet-fixes` from the measurement commit. Each change has its own commit and an `ai defense:` fixture in `tests/unit/test_ai_landing.cpp` that fails before it. The changes are in `ai_military.cpp`, plus declarations and a log-only record in `ai_engine.hpp`.

| Change | Fixture before → after |
|---|---|
| **War only.** A threat is a ship of a player with `peace == None`, the test `peacetime_orders` defends with. A pending offer (`Offered`/`Received`) after `end_war` no longer counts | Defenders went out against a former enemy with an offer pending → they stay home. At war they still go |
| **Hysteresis.** A fleet the island's defenders already meet counts as gone only beyond `kFleetGoneRing` (24 tiles, 16 + 8). A new defense still starts inside 16 | Enemy just outside the 16 ring: the defender ended `clear` → it stays. Far out it is freed, and when it comes back just outside, no ship is sent |
| **Equal strength.** `own == strength` engages only when every ship that would go lies in reach of the island's Kontor (`city_kontor_in_reach`) or in range of an own tower. Elsewhere they still wait | Equal strength at the Kontor or under a tower: waited → meets it. In open water it waits (unchanged) |
| **Log.** One line when the ships sent, the choice or the nearest enemy's owner change. One line per ship that starts defending (`ship N defends island I`), and `fleet off island I gone after N passes, M with no ship to send` at the end | A threat with no ship to send: a line every pass → one line, one more when the state changes, one when it is gone |
| **Troop ship.** Troops for a colony go on the nearest ship (to the home's Kontor) that takes a party and outguns the fleet at war off the colony (`hostile_fleet`), not the strongest one. Attacks keep the strongest | Strong ship far out, smaller armed ship at the Kontor: the far one went → the near one goes. With a warring fleet off the colony that outguns the near ship, the far one goes |
| **Supply under threat.** A ship with goods aboard is not drafted into fleet defense. Once it has unloaded it may join | A ship the logistics sent home with food (`send_to_city`, no route, so no supply mark) was drafted while food was aboard → it delivers first (within 30 s in the fixture). A routed supply run (food relief) was already left alone (guard) |

Checks: clang-format 18; `-Werror` clang build of all targets with no warnings; clang-tidy 18 on `ai_military.cpp` shows only the known `world.hpp:591`; `check_ai_constants.py` (with two allowlist entries for the ring constants) and `check_ai_view.py` pass. The full suite has 2127 tests run, 8 failed, all of them the known savegame/history-edition data tests. The golden and arena hashes are unchanged.

### Re-measurement

Same three start saves and 150 minutes, the same `ctl` exe (its runs are deterministic and reused). The new arm is `fd8434a6` (SHA-256 `79036f8c…`): the six changes plus a log-only commit that names the nearest enemy's owner. It gives identical games to `d1c0338e` without that commit (all per-player values equal). **Evidence: mechanism, n=1 per case, no significance.** `61deed9d` against `ctl` already moved the case inhabitants by +8 % to +56 % (3661 → 3969, 2892 → 4500, 3167 → 3979), and that swing bounds every outcome below.

Per player, `ctl` → `fd8434a6` (fleet columns are `fd8434a6` only). Lost = all ships lost (warships). Flips are clear ends followed by ships sent to the same island within 300 s, one per island event.

| Case | Player | Lost (war) | Inhabitants | Gold | Operating | Food / tools samples | Fleet passes (no ship) | Meet passes | Defend ends clr/dmg | Flips | Episodes, mean s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s11 | 0 | 5/1 → 3/0 | 0 → 8 | 69 → -1341 | 0 → -5 | 0/0 → 10/2 | 89 (40) | 23 | 1/1 | 0 | 3, 300 |
| s11 | 1 | 0/0 → 0/0 | 777 → 636 | 5258 → 23085 | 136 → 445 | 1/0 → 0/0 | 0 | 0 | 0/0 | 0 | – |
| s11 | 2 | 0/0 → 0/0 | 534 → 835 | 3417 → 1003 | -12 → 598 | 0/0 → 0/0 | 0 | 0 | 0/0 | 0 | – |
| s11 | 3 | 0/0 → 0/0 | 833 → 960 | 4057 → 1429 | 649 → 987 | 0/0 → 0/4 | 0 | 0 | 0/0 | 0 | – |
| s11 | 7 | 0/0 → 0/0 | 820 → 602 | 3736 → 19600 | 544 → 605 | 0/0 → 0/0 | 0 | 0 | 0/0 | 0 | – |
| s11 | 8 | 0/0 → 0/0 | 697 → 693 | 1072 → 2926 | 12 → 82 | 1/4 → 1/2 | 0 | 0 | 0/0 | 0 | – |
| s5 | 0 | 0/0 → 5/2 | 972 → 606 | 3622 → -731 | 583 → -38 | 1/0 → 0/0 | 16 (15) | 1 | 0/1 | 0 | 5, 32 |
| s5 | 1 | 0/0 → 0/0 | 619 → 492 | 1450 → 1013 | 377 → 68 | 0/0 → 0/2 | 64 (64) | 0 | 0/0 | 0 | 7, 91 |
| s5 | 2 | 3/0 → 2/0 | 0 → 0 | -496 → -502 | 0 → 0 | 0/0 → 0/0 | 48 (30) | 0 | 1/0 | 0 | 2, 250 |
| s5 | 3 | 0/0 → 1/0 | 274 → 92 | -539 → 816 | -315 → -5 | 0/6 → 0/5 | 46 (25) | 8 | 4/0 | 2 | 10, 46 |
| s5 | 7 | 2/0 → 0/0 | 809 → 731 | 3068 → 969 | 327 → 141 | 0/0 → 0/0 | 66 (16) | 50 | 30/2 | 2 | 16, 42 |
| s5 | 8 | 3/0 → 0/0 | 218 → 740 | 763 → 2425 | -31 → 139 | 0/15 → 0/0 | 9 (0) | 6 | 8/1 | 1 | 2, 65 |
| g11 | 0 | 1/0 → 8/3 | 740 → 726 | 1142 → 11774 | 313 → 289 | 0/1 → 0/0 | 103 (100) | 0 | 1/0 | 0 | 33, 43 |
| g11 | 1 | 2/0 → 0/0 | 80 → 150 | -3565 → -333 | -90 → -284 | 0/3 → 0/14 | 136 (128) | 5 | 1/0 | 0 | 16, 112 |
| g11 | 2 | 1/0 → 0/0 | 676 → 1136 | 1154 → 1570 | 233 → 536 | 0/13 → 0/12 | 116 (21) | 95 | 58/1 | 11 | 23, 60 |
| g11 | 3 | 0/0 → 1/1 | 713 → 688 | 931 → 1068 | 74 → 214 | 0/0 → 0/17 | 73 (13) | 51 | 24/2 | 4 | 15, 54 |
| g11 | 7 | 0/0 → 0/0 | 102 → 793 | -22430 → 1050 | -235 → 179 | 3/0 → 1/3 | 27 (21) | 0 | 1/0 | 0 | 7, 38 |
| g11 | 8 | 0/0 → 3/1 | 856 → 772 | 708 → 1347 | 283 → 329 | 0/0 → 0/2 | 83 (56) | 7 | 7/0 | 0 | 12, 87 |

Case totals over the players (`ctl` and `61deed9d` have no fleet defense). Razed = 0 inhabitants at the end; Food/Tools = shortage samples; Clr/dmg = defend ends by clear / by damage:

| Case | Arm | Lost | War lost | Inhabitants | Razed | Passes | No ship | Outside logged war | Never at peace | Flips | Meet | Clr/dmg | Food | Tools |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s11 | ctl | 5 | 1 | 3661 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 2 | 4 |
| s11 | 61deed9d | 5 | 0 | 3969 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 1 | 0 |
| s11 | 9151f797 | 8 | 1 | 2862 | 2 | 162 | 99 (61 %) | 25 | 0 | 0 | 0 | 1/1 | 2 | 0 |
| s11 | fd8434a6 | 3 | 0 | 3734 | 0 | 89 | 40 (44 %) | 0 | 0 | 0 | 23 | 1/1 | 11 | 8 |
| s5 | ctl | 8 | 0 | 2892 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 1 | 21 |
| s5 | 61deed9d | 0 | 0 | 4500 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 0 | 29 |
| s5 | 9151f797 | 9 | 1 | 3000 | 2 | 234 | 161 (68 %) | 38 | 0 | 4 | 35 | 17/0 | 1 | 9 |
| s5 | fd8434a6 | 8 | 2 | 2661 | 1 | 249 | 150 (60 %) | 65 | 0 | 5 | 65 | 43/4 | 0 | 7 |
| g11 | ctl | 4 | 0 | 3167 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 3 | 17 |
| g11 | 61deed9d | 9 | 3 | 3979 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 1 | 17 |
| g11 | 9151f797 | 7 | 0 | 4170 | 0 | 1031 | 921 (89 %) | 726 | 0 | 7 | 77 | 43/3 | 5 | 26 |
| g11 | fd8434a6 | 12 | 5 | 4265 | 0 | 538 | 339 (63 %) | 226 | 0 | 15 | 158 | 92/3 | 1 | 48 |

Tick cost, alone, `--wall --repeat 3`, the first 20 minutes: `ctl` / `fd8434a6` 402 / 411 µs (s11), 528 / 535 (s5), 538 / 535 (g11). That is within the spread between arms in the first measurement: **no measurable cost.**

What the numbers show:

- **No free ship** dropped from 61–89 % of the passes to 44–63 %. In g11 the passes halved (1031 → 538), mostly the former-enemy passes that are gone now.
- **Outside a war.** "Outside a logged war" pairs each pass (computer, owner of the nearest threat, from the new log field) with the wars the AI log names (`declares war`, `takes up the open war`, `joins its ally`, `ends the war`). It is 0 in s11 but 65 in s5 and 226 in g11. No pass falls on a pair the log shows only at peace (`never at peace`: 0). The rest are wars the AI log cannot see. `Military::declare_war_by_attack` sets `peace = None` whenever a unit attacks another player's (a raiding party left on the island, a tower, an attack order). That withdraws a pending offer without any AI line. By the engine's rule these pairs are at war, and the fixture shows that `Offered`/`Received` never count. **So the log cannot prove the 0, and the code test is `peace == None` exactly.** The earlier step-6 count by player (726 in g11) used the same detector, now with `takes up the open war` added.
- **Flips did not go down** (s5 4 → 5, g11 7 → 15) while clears doubled (g11 43 → 92 ship-ends). Threats came back 10 to 250 s after a clear (median 110 s, 20 returns in s5 and g11), so the 8-tile margin does not hold a ship that leaves and returns. Likely, but not traced: the defenders chase it past 24 tiles, stop, and it comes back. A short hold at the Kontor before freeing them would catch part of it; that is not done.
- **More meets and more warships lost.** Meet passes doubled (equal strength now engages, former enemies no longer tie ships down). Warships lost: `ctl` 1 / 0 / 0 → `fd8434a6` 0 / 2 / 5 (s11/s5/g11), of all ships 5 / 8 / 4 → 3 / 8 / 12. Razed players 1 / 1 / 0 → 0 / 1 / 0. With n=1 and the `ctl`-vs-`61deed9d` swing as large as this, it is no measured harm, but it is the direction to watch: meeting equal fleets and chasing costs warships.
- **Civilian supply.** Food shortages stayed rare except s11 player 0 (10 samples), whose island was nearly razed (8 inhabitants) where it was razed in `ctl`. Tools stock-outs rose in g11 (17 → 48 samples) and fell in s5 (21 → 7) and s11 (4 → 8, small).

Open:

- Flips need a hold in time (or at the Kontor) as well as the ring.
- The cost in warships of meeting equal fleets and chasing them needs phases before the rule can be called a gain.
- `declare_war_by_attack` is invisible to the AI log. A log line there would let a measurement tell an engine war from a former enemy.
- An idle ship with goods aboard can be sent on patrol instead of home (seen while building the supply fixture: it circled the island with 10 t of food). That is pre-existing logistics behavior, outside the fleet hook and not changed here.

### Round 2: war log, hold at the Kontor, equal strength isolated

Same branch, four commits on top of the fleet fixes:

| Commit | Change | Check |
|---|---|---|
| `b26c6869` | `Military::declare_war_by_attack` writes `attack starts the war on player N` to the O1602_AI_LOG trace (player, other player, time). Log only | Golden and arena hashes unchanged; the exe gives the same games as `fd8434a6` (all per-player values equal) |
| `19fe7908` | **Hold.** When a defended island clears, its defenders lie at its Kontor for `kFleetHold` = 24 passes (240 s) and meet no fleet meanwhile, a returning one included. Then they are freed, or meet a fleet still there. The hold is the ShipNote `counter` (archived) | New fixture: a threat that comes back inside the hold leaves the ships at the Kontor; one that comes back after it finds them freed and they meet it again. It failed before (the ship was freed at once). Two older fixtures now pass the hold before they check "freed" |
| `c6cf584b` | `Fleet::sink` writes `ship N sinks: figure, cannons, place, order, by player` to the trace. Log only | Golden/arena unchanged; same games as `19fe7908` |

**Why 240 s.** In round 1, threats came back 10 to 250 s after the defenders were freed (median 110 s, 20 returns in s5 and g11). A hold at the median would still catch only half of them; 240 s catches 18 of the 20. Longer holds keep ships out of freight for little gain, since the two remaining returns came at 250 s.

**Equal strength, isolated.** `19fe7908` was also built with the equal-strength rule off (`19fe7908noeq`, a local build, not committed) and run on the same saves. In s5 and g11 the two games are identical in every value: after the hold, the rule never decided anything there. In s11, without the rule, player 0 lost a warship and its island fell (razed 0 → 1, flips 0 → 1). **The rule does not explain the warship losses, so it stays.**

**Where the warships were lost** (sink lines of `c6cf584b`, the same games as `19fe7908`):
- s5: player 0's warship 26 (8 cannons) on a supply run with 10 t aboard. It had struck the white flag three times, then was sunk by player 5. Player 5 is not a computer, most likely the pirates. This is logistics sending a warship on freight, not fleet defense.
- g11: player 0's new warship 83 (0 cannons) bringing 2 fetched soldiers home, sunk by player 3. The census missed it: the ship was bought and lost within one segment. Not fleet defense either.
- No ship sank while on a defend mission. Two armed merchants (figure 21, 4 cannons: s11 ship 1, g11 ship 1) sank 26 s and 8 s after they ended their defense damaged, on the way back. Those are fleet-defense losses, though the census counts them as merchants, not warships. Round 1 had no sink line, so it cannot be told whether the hold changed them.
- g11 also has a series of unarmed figure-37 ships, sunk one every 40 s at (59,142) by player 0. Mostly player 3's, from 19326 to 19685 s; nothing in fleet defense, not followed further.

**Re-measurement, final code `c6cf584b`** against ctl and the step-6 exe `9151f797`. Same saves, 150 minutes, one run per case. **Evidence: mechanism, n=1.** The control-vs-`61deed9d` swing (+8 % to +56 % inhabitants) bounds every outcome claim.

Per player, `ctl` → `c6cf584b` (fleet columns for `c6cf584b` only):

| Case | Player | Lost (war) | Inhabitants | Gold | Operating | Food / tools samples | Fleet passes (no ship) | Meet passes | Holds | Defend ends clr/dmg | Flips |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s11 | 0 | 5/1 → 5/0 | 0 → 10 | 69 → -1243 | 0 → -16 | 0/0 → 0/2 | 75 (32) | 17 | 1 | 1/1 | 0 |
| s11 | 1 | 0/0 → 0/0 | 777 → 669 | 5258 → 6796 | 136 → 129 | 1/0 → 1/0 | 0 | 0 | 0 | 0/0 | 0 |
| s11 | 2 | 0/0 → 0/0 | 534 → 665 | 3417 → 271 | -12 → 154 | 0/0 → 0/0 | 0 | 0 | 0 | 0/0 | 0 |
| s11 | 3 | 0/0 → 0/0 | 833 → 835 | 4057 → 1055 | 649 → 459 | 0/0 → 0/2 | 0 | 0 | 0 | 0/0 | 0 |
| s11 | 7 | 0/0 → 0/0 | 820 → 634 | 3736 → 6040 | 544 → 629 | 0/0 → 0/0 | 7 (0) | 5 | 3 | 2/0 | 0 |
| s11 | 8 | 0/0 → 0/0 | 697 → 690 | 1072 → 3240 | 12 → 99 | 1/4 → 1/0 | 0 | 0 | 0 | 0/0 | 0 |
| s5 | 0 | 0/0 → 2/1 | 972 → 727 | 3622 → 130 | 583 → 63 | 1/0 → 0/0 | 9 (9) | 0 | 0 | 0/0 | 0 |
| s5 | 1 | 0/0 → 0/0 | 619 → 719 | 1450 → 1135 | 377 → 320 | 0/0 → 0/0 | 0 | 0 | 0 | 0/0 | 0 |
| s5 | 2 | 3/0 → 2/0 | 0 → 0 | -496 → -502 | 0 → 0 | 0/0 → 0/0 | 48 (30) | 0 | 0 | 1/0 | 0 |
| s5 | 3 | 0/0 → 2/0 | 274 → 960 | -539 → 38698 | -315 → 841 | 0/6 → 0/5 | 51 (28) | 11 | 2 | 1/1 | 0 |
| s5 | 7 | 2/0 → 0/0 | 809 → 867 | 3068 → 1543 | 327 → 174 | 0/0 → 0/0 | 30 (11) | 2 | 3 | 3/0 | 0 |
| s5 | 8 | 3/0 → 0/0 | 218 → 747 | 763 → 5726 | -31 → -73 | 0/15 → 0/0 | 0 | 0 | 0 | 0/0 | 0 |
| g11 | 0 | 1/0 → 3/0 | 740 → 704 | 1142 → 855 | 313 → 304 | 0/1 → 0/1 | 286 (240) | 5 | 5 | 4/1 | 1 |
| g11 | 1 | 2/0 → 5/0 | 80 → 88 | -3565 → 543 | -90 → -437 | 0/3 → 0/3 | 24 (24) | 0 | 0 | 0/0 | 0 |
| g11 | 2 | 1/0 → 0/0 | 676 → 1183 | 1154 → 1280 | 233 → 690 | 0/13 → 0/9 | 35 (6) | 17 | 8 | 3/0 | 0 |
| g11 | 3 | 0/0 → 2/0 | 713 → 799 | 931 → 1121 | 74 → 559 | 0/0 → 0/14 | 74 (51) | 12 | 5 | 4/2 | 2 |
| g11 | 7 | 0/0 → 1/0 | 102 → 612 | -22430 → 1653 | -235 → -50 | 3/0 → 2/2 | 119 (37) | 24 | 9 | 5/1 | 1 |
| g11 | 8 | 0/0 → 0/0 | 856 → 868 | 708 → 1358 | 283 → 456 | 0/0 → 0/2 | 0 | 0 | 0 | 0/0 | 0 |

Case totals. Warships lost is the census between saves. "Outside a war" for `fd8434a6` comes from its own trace, which lacks the attack-war line; `b26c6869`, with the same games, gives 0/0/0. `fd8434a6` is the round 1 arm:

| Case | Arm | Lost | Warships lost | Inhabitants | Razed | Passes | No ship | Outside a war | Flips | Meet | Holds | Clr/dmg | Food | Tools |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s11 | ctl | 5 | 1 | 3661 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 2 | 4 |
| s11 | 9151f797 | 8 | 1 | 2862 | 2 | 162 | 99 (61 %) | 25 | 0 | 0 | 0 | 1/1 | 2 | 0 |
| s11 | fd8434a6 | 3 | 0 | 3734 | 0 | 89 | 40 (44 %) | 0 | 0 | 23 | 0 | 1/1 | 11 | 8 |
| s11 | 19fe7908noeq | 5 | 1 | 3531 | 1 | 124 | 32 (25 %) | 0 | 1 | 0 | 4 | 5/0 | 1 | 2 |
| s11 | c6cf584b | 5 | 0 | 3503 | 0 | 82 | 32 (39 %) | 0 | 0 | 22 | 4 | 3/1 | 2 | 4 |
| s5 | ctl | 8 | 0 | 2892 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 1 | 21 |
| s5 | 9151f797 | 9 | 1 | 3000 | 2 | 234 | 161 (68 %) | 38 | 4 | 35 | 0 | 17/0 | 1 | 9 |
| s5 | fd8434a6 | 8 | 2 | 2661 | 1 | 249 | 150 (60 %) | 65 | 5 | 65 | 0 | 43/4 | 0 | 7 |
| s5 | 19fe7908noeq | 6 | 1 | 4020 | 1 | 138 | 78 (56 %) | 0 | 0 | 13 | 5 | 5/1 | 0 | 5 |
| s5 | c6cf584b | 6 | 1 | 4020 | 1 | 138 | 78 (56 %) | 0 | 0 | 13 | 5 | 5/1 | 0 | 5 |
| g11 | ctl | 4 | 0 | 3167 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 3 | 17 |
| g11 | 9151f797 | 7 | 0 | 4170 | 0 | 1031 | 921 (89 %) | 727 | 7 | 77 | 0 | 43/3 | 5 | 26 |
| g11 | fd8434a6 | 12 | 5 | 4265 | 0 | 538 | 339 (63 %) | 225 | 15 | 158 | 0 | 92/3 | 1 | 48 |
| g11 | 19fe7908noeq | 11 | 0 | 4254 | 0 | 538 | 358 (66 %) | 0 | 4 | 58 | 27 | 16/4 | 2 | 31 |
| g11 | c6cf584b | 11 | 0 | 4254 | 0 | 538 | 358 (66 %) | 0 | 4 | 58 | 27 | 16/4 | 2 | 31 |

Against the targets:
- **Outside a war: 0 in all three cases.** With the attack-war line the remaining 65 (s5) and 226 (g11) passes all fall inside wars. One g11 pass came out as outside only because the war's end was logged in the same second, after the pass; the metric now orders by log line.
- **Flips: s11 0, s5 0, g11 4**, against step-6 0/4/7 and round 1 0/5/15. That is at or below step-6. ctl has no fleet defense, so it has no flips to compare. The four g11 flips are threats that came back 280–420 s after the first clear, 40–180 s after the hold ended (players 0, 3, 3, 7). In two of them the ship only lay at the Kontor. A longer hold would fit this seed, so it is left at 240 s.
- **Warships lost (census): 0/1/0** against ctl 1/0/0, equal in total. s5 is one above ctl: the pirate loss on a supply run above, not fleet defense. The sink trace counts 0/1/1 warships, the g11 one bought and lost inside a segment.
- Ships lost overall: 5/6/11 against ctl 5/8/4. g11's extra losses are merchants and unarmed ships of players 0, 1, 3 and 7. They were sunk by players 2, 3, 7 and 8 (see the sink lines); only player 0's ship 1 came from fleet defense. Razed 0/1/0 against ctl 1/1/0.
- No-free-ship share 39 %/56 %/66 % (step-6 61/68/89 %).
- Tick cost: 431/564/554 µs against ctl 402/528/538 in the timing pass. Re-timed back to back on s5: ctl 528, `c6cf584b` 533, `fd8434a6` 531 µs. So the first pass was machine drift, and there is **no measurable cost**.

Open:
- Logistics sends warships on freight through pirate waters (s5), and unarmed new warships fetch soldiers through a war (g11). Both are outside fleet defense.
- A threat that keeps coming back every 5–7 minutes still flips after the hold (g11, 4).
- The census misses ships bought and lost within one segment; the sink line (only in exes from `c6cf584b` on) counts them.

### Ship safety (branch `p0mz0r/ship-safety` from `874c39c1`)

Two Improved-AI faults the naval traces showed, both about which ships may sail where:

| Commit | Change | Fixture (fails before) |
|---|---|---|
| `f4879e80` | **No ship past a danger it does not outgun.** `danger_near`: the strength (`ship_strength`, seen cannons as fleet defense weighs them) of pirate ships and armed ships of players at war within `pirate_threat`'s 24 tiles of a place. `sails_safe`: the ship outguns the danger at its own place and at the trip's end. A supply run takes no ship that fails it for the home Kontor (`pick_logistics_ship`), nor a source port that fails it (`supply_source`). Soldiers aboard go home (`troops_home`), and stranded soldiers are fetched (`fetch_stranded`), only so too. A stronger ship sails instead, or the run waits. A ship already at the home Kontor still unloads | A ship with food for home and an armed enemy at war off it: unarmed, it was sent → it waits. A 6-cannon ship that outguns the half-sunk enemy still sails, and so does the unarmed one once peace is offered. The same for an unarmed ship with 2 soldiers aboard |
| `e5980c58` | **A damaged ship does not stop beside a danger.** `stop_ship`, which the damaged ends of a fleet defense and a worn patrol go through, sends a damaged ship with a danger near to the yard, or to the home Kontor without one. With nothing near it stops and waits for the yard's call as before (the anti-crowding rule of `pick_patrol_ship` stays) | A damaged defender beside an enemy at war: order None (stopped) → the home Kontor. With no enemy near it still stops |
| `7881ad75` | Log only: `supply waits: N ships do not outgun a danger …` when no ship takes the run because of the danger, and `ship N waits with N soldiers aboard: a danger …` | Same games as `e5980c58` (all per-player values equal) |

No new constant: the reach is `pirate_threat`'s. Classic computers, scripted seats and the pirates as actors are unchanged (`rivals()` gates everything; the pirates are a danger, not deciders).

**Re-measurement.** The previous final exe was frozen from `874c39c1`; it gives the same games as `c6cf584b`. Arms: `874c39c1`, `f4879e80` (only the first fix) and `7881ad75` (both fixes plus the wait log). Same saves and 150 minutes, one run per case. **Evidence: mechanism, n=1.** The `ctl`-vs-`61deed9d` swing (+8 % to +56 % inhabitants) bounds every outcome. Ships are counted from the sink log. `ctl` has no sink log, so it shows census counts only, for reference. Figure 37 is a **trade cart on land** (`kTradeCart`; `Fleet::sink` destroys carts too), so carts are counted apart from ships. A sunk ship's job is its last job line within 900 s; "other/idle" means no such line, for example a ship sent home by `send_to_city`, which writes none.

| Case | Arm | Inhabitants | Gold | Razed | Ships sunk | Warships | on freight | troops | defense | attack | other/idle | Carts | Supply runs | Supply waits | Troop waits | Food / tools samples |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s11 | ctl (census) | 3661 | 17609 | 1 | 5 | 1 | – | – | – | – | – | – | – | – | – | 2 / 4 |
| s11 | 874c39c1 | 3503 | 16159 | 0 | 5 | 0 | 4 | 0 | 1 | 0 | 0 | 0 | 543 | – | – | 2 / 4 |
| s11 | f4879e80 | 3831 | 69319 | 1 | 4 | 1 | 1 | 0 | 1 | 0 | 2 | 0 | 377 | – | – | 0 / 6 |
| s11 | 7881ad75 | 3929 | 74309 | 1 | 4 | 1 | 1 | 0 | 0 | 0 | 3 | 0 | 371 | 58 | 0 | 0 / 7 |
| s5 | ctl (census) | 2892 | 7868 | 1 | 8 | 0 | – | – | – | – | – | – | – | – | – | 1 / 21 |
| s5 | 874c39c1 | 4020 | 46730 | 1 | 6 | 1 | 3 | 0 | 0 | 0 | 3 | 1 | 402 | – | – | 0 / 5 |
| s5 | f4879e80 | 3475 | 7747 | 2 | 12 | 1 | 6 | 0 | 0 | 1 | 5 | 0 | 494 | – | – | 2 / 25 |
| s5 | 7881ad75 | 3300 | 6590 | 2 | 12 | 1 | 5 | 0 | 0 | 1 | 6 | 0 | 494 | 90 | 1 | 2 / 21 |
| g11 | ctl (census) | 3167 | -22060 | 0 | 3 | 0 | – | – | – | – | – | – | – | – | – | 3 / 17 |
| g11 | 874c39c1 | 4254 | 6810 | 0 | 11 | 1 | 7 | 1 | 2 | 0 | 1 | 17 | 625 | – | – | 2 / 31 |
| g11 | f4879e80 | 3797 | -3471 | 0 | 10 | 0 | 9 | 0 | 0 | 1 | 0 | 127 | 600 | – | – | 0 / 11 |
| g11 | 7881ad75 | 3704 | 5277 | 0 | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 250 | 683 | 78 | 2 | 0 / 16 |

What the numbers show (base `874c39c1` → final `7881ad75`):
- **Sunk on a job the fixes cover:** freight 4/3/7 → 1/5/5 (14 → 11), troops 0/0/1 → 0, defense 1/0/2 → 0. All ships sunk 5/6/11 → 4/12/5 (22 → 21). Warships sunk 0/1/1 → 1/1/0. The s11 warship (figure 25, 0 cannons, sunk by player 2) had no job line: a new ship on its way to a city, which no fix covers.
- **s5 diverged** from 14491 s on: player 0's first ship was lost 3800 s earlier, player 0 fought 4 wars instead of 2, and it sank 9 ships of players 2 and 3, mostly unarmed ones sailing toward a city. Player 3 was razed (960 → 0) with 4 freighters lost. Those ships sank on the way, which the rule does not weigh: it looks only at the ship's place and the trip's ends when it picks a ship. The s5 rise in sinkings is that different war, not a measured effect.
- **Freight cost:** supply runs 543/402/625 → 371/494/683 (1570 → 1548). Passes in which no ship took the run because of a danger: 58/90/78, about 1–1.7 % of the computers' logistics passes (6 players × 900). Ports skipped in `supply_source` are not counted. Food shortage samples 2/0/2 → 0/2/0; tools stock-out samples 4/5/31 → 7/21/16 (40 → 44, s5's from the divergence above). No delivery gap the rule clearly causes, and none it clearly closes.
- Inhabitants 3503/4020/4254 → 3929/3300/3704; razed 0/1/0 → 1/2/0. All within the control swing.
- **Carts:** g11 lost 17 → 250 trade carts, almost all player 2's at one spot (≈127,248), destroyed by player 0. `cart_supply` keeps sending carts past an enemy tower. That's pre-existing (the base already lost 17 at (59,142)), on land, and outside these fixes. The 250 depends on the diverged game, not on the rule.

**Upstream to main on their own:**
- **Alone:** the war log (`b26c6869`) and the sink log (`c6cf584b`). Both are sim-only and cherry-pick cleanly.
- **Port as one change:** `f4879e80` + `e5980c58` + `7881ad75` (`e5980c58` uses `danger_near`). The logic needs only what main already has (`pirate_threat`, `ship_strength`, `guessed_cannons`, `stop_ship`). But `f4879e80` conflicts on main: its functions sit beside fleet defense, and the fixtures use `FleetBoard` and `kMissionDefend`, which main lacks. The port needs the functions moved and fixtures without fleet defense.
- The hold, the war-only and equal-strength rules, and the fleet-defense log depend on fleet defense.

Open:
- The rule checks the trip's ends when it picks a ship, not the water in between. A danger that crosses the route later still sinks unarmed ships (s5).
- New, unarmed warships sent to a city by `send_to_city` are not covered (s11).
- ~~`cart_supply` drives carts past enemy towers (g11, 250 carts).~~ Enemy soldiers, not towers: see Trade carts.

### Trade carts (branch `p0mz0r/cart-safety` from `beed8263`)

**What happened.** The 250 carts were not destroyed by a tower. A debug print on every hit taken by a cart (shooter kind, id, owner) settled it. In the `7881ad75` game, rebuilt from the recorded saves (247 carts at (126..128, 248..249)), every hit came from 4 soldiers of player 0 (ids 145–148) on player 2's island. In the `beed8263` game the same thing happens elsewhere: player 1's island 22, 84 carts at (112..119, 220..236), from 18986 s to 21758 s, by player 8's soldiers. Player 8 had raided player 1 (15319–17465 s), and the soldiers stayed on the island after the raid. Player 1 has no peace with player 8, so `Combat`'s `hostile` (no peace treaty) lets the soldiers attack its carts. No tower shot at a cart in either game.

**Why the computer kept sending.** `cart_supply` looks at each city's cart once per logistics pass. If there is none (`trade_cart_of` skips sinking carts), it asks for a new one with `CartRequest`, which costs nothing, and sends it to the partner. The partner (player 2's 22/1) is at peace with player 1, and `cart_supply` checks only the partner, not who stands on the way. A cart died about 5 s after it left. The next pass, 10 s later, bought the next one. The AI has no notion of a lost cart: no counter, no cost, and the route is not counted as delivered or failed. While a cart's route is active, `routed_wares` leaves its ware to the cart, so supply ships do not bring it during those seconds either.

| Commit | Change | Fixture (fails before) |
|---|---|---|
| `714cf31c` | **No trade cart while enemy soldiers stand on the island.** `cart_supply` (the only place an Improved computer sends or buys a cart) holds the run while `island_threat(p, home.island)` is non-zero. `island_threat` counts the soldiers of `island_enemies` that the computer sees there, with the same no-peace test as `Combat`. It writes `trade cart waits on island N: K enemy soldiers there`. Supply ships carry the ware meanwhile. | `carts: an improved computer sends no cart while enemy soldiers stand on its island`: the first cart test plus one soldier of a player without peace. Before: a cart went and fetched the wood. After: no cart, wood untouched |

No new constant and no new check. Classic computers are unchanged (`cart_supply` returns for `classic()`). So are scripted seats and the pirates, who send no carts through `cart_supply`. The rule is island-wide on purpose. Islands are small, soldiers walk, and a hold costs one pass: the next pass looks again.

**Re-measurement.** Frozen exes: `beed8263` and `714cf31c`. Same saves, regenerated with `9151f797` (hashes equal to `hashes.sha256`; frozen exes and saves in `carts-hashes.sha256`). Cases `s11:210` and `g11:245`, 150 minutes in 10-minute segments (`run.sh`). Metrics come from `carts.py` (`carts.jsonl`):
- **Carts lost:** figure 37 sink lines.
- **Cart runs done:** "fetches" lines whose cart did not sink before its next run. That is the delivery count; the log has no amount per run.
- **Stock-outs:** track samples with 0 t of a ware the carts fetched, at the fetching city's island, using the union of both arms.

Gold and inhabitants are the sum over all computers. Tick cost is `--wall --repeat 3` on the first 20 minutes, one exe at a time. **Evidence: mechanism, n=1.**

| Case | Arm | Carts lost | Cart runs | Runs done | Waits | Stock-outs | Gold | Inhabitants | Tick (µs) |
|---|---|---|---|---|---|---|---|---|---|
| s11 | beed8263 | 0 | 48 | 48 | 0 | 11 | 89770 | 3819 | 550 |
| s11 | 714cf31c | 0 | 48 | 48 | 0 | 11 | 89770 | 3819 | 565 |
| g11 | beed8263 | 86 | 223 | 137 | 0 | 4 | -5765 | 2938 | 644 / 673 |
| g11 | 714cf31c | 1 | 177 | 176 | 111 | 14 | -8560 | 3359 | 557 / 677 |

- **s11** plays the identical game: no enemy soldiers on a cart island, no wait, same totals. The tick difference is timing noise.
- **g11:** carts lost 86 → 1, runs done 137 → 176. Player 1 waited 98 passes (18581–20041 s, 4 enemy soldiers) and sent no cart to 22/1 after that. Its city 22/0 kept 10 t of wood and bricks in both arms, so there was no stock-out and the hold opened no delivery gap. The one lost cart was already on its way when soldiers came.
- **Stock-outs 4 → 14** are all at player 7's 21/1, after the games diverged. Player 7 held its cart for 5 passes at 17208 s. Its stock-outs come from about 21600 s on, when 21/1 used wares 18/19 about 20× faster than in the base (more inhabitants there). That is consumption, not the hold.
- Gold −5765 → −8560 and inhabitants 2938 → 3359 (+14 %) are within the `ctl`-vs-`61deed9d` control swing (+8 % to +56 % inhabitants). Player 1 itself ends the same in both arms (84 inhabitants, in debt).
- **Tick cost:** the two g11 timings per arm (two separate runs) differ by more than the arms do. No cost is measurable.

**Upstream:** `714cf31c` cherry-picks cleanly onto `origin/main`, which has `island_threat` since #977. It uses nothing Industrialist-only. Not built on main here.

Open (round 1; both taken up in round 2 below):
- Towers: an enemy tower over a cart's way would still destroy carts. No measured game showed it, so no rule was added.
- A cart already on its way when soldiers arrive is not called back (1 cart in g11).

#### Round 2: the road, not the island

`714cf31c` held every cart on an island while one enemy soldier stood anywhere on it. Round 2 weighs the cart's own road instead and keeps the island-wide wait only where the road is not known.

| Commit | Change | Fixture (fails before) |
|---|---|---|
| `a7d772c3` | **Wait only for an enemy near the road; else another partner.** `Fleet::cart_way` hands back the road it planned (`cart_road`: the probe's `motion.path` as world tiles; no second search). `View::danger_over_road` checks it against the enemies of `island_enemies` (no peace, the same test as `Combat`'s `hostile`). A soldier counts within `Combat::kSight` (12) tiles of a road tile, where it sees a cart and goes for it. A tower counts within its Shotradius (`Fighter::cells` against `range8 / 4`, as `towers_over_way` checks), except the pirates', which spare carts (`Military::tower_think`). The check runs only when `island_enemies` is non-empty. In the partner loop a dangerous road counts as no way (`cart_gets_there` false), so the next partner with a clear road is taken. A road longer than one plan (`kMaxCartRuns`, now public in `ships.hpp`) keeps `714cf31c`'s `island_threat` wait. The wait is logged when it starts and when it ends, with its passes (`m_cart_logged`, log only), not every pass | far soldier: the cart goes (failed: `714cf31c` waited); tower over the road: it waits (failed: the cart went); two partners, a soldier by the cheaper one's road: it goes to the other (failed: it waited). The soldier-beside-the-road fixture passed before too (regression guard) |
| `7ca23668` | **Turn home while driving, then hold.** A cart on its way out (route stop not home) whose rest of road (`cart_road(*cart)`) an enemy reaches gets an order home. The replan goes through `Fleet`'s `m_plans_left` as any order's does. It then stays home for `kCartHold` passes in its `ShipNote::cooldown`, which is already saved, so no state version changes. The fetch line now gives the tons ordered (log only) | danger appears beside the road while the cart drives: it turns home and does not start again before the hold (failed: it drove on) |
| `116a9e11` | **Turn only on a clear road home.** Cart bench c3 (7ca23668): a cart turned for soldiers ahead and drove into the same soldiers by its home Kontor. It now turns only when its road home (`cart_way` from where it stands, asked only once a danger ahead is found) is clear. With an enemy near both, it drives on | the enemy appears by the cart's own Kontor, near both roads: it drives on and trades (failed: it turned) |

**`kCartHold` = 15 passes (150 s)**, allowlisted, from the cart bench without a hold (`hold0` exe, g11 and c3, 150 minutes each). After a city's roads cleared, an enemy came back near them 50 to 530 s later: 50, 50, 80, 80, 80, 100, 100, 150, 150, 430, 430, 530 s. That is 8 of 12 within 150 s, and the rest only after 430 s or more, where a hold would only cost runs. The hold counts passes once the cart stands at home (the cooldown is counted down only when the cart is idle).

**Fixtures.** The `Land` fixture now takes an island height and a player count. The new fixtures set the war explicitly. A `Relation` starts at a signed peace, so `714cf31c`'s fixture soldier was not hostile at first; the computer only fell out with its owner about 50 s in. That fixture is replaced by the beside-the-road one.

**Third case `c3`:** the `beed8263` g11 game saved at 18900 s (70 minutes into g11 with `beed8263`; `start/c3.o1602`, hash in `carts-hashes.sha256`). Player 8's soldiers stand on player 1's island 22 there after their raid. In that game they destroyed player 1's carts for 46 minutes. A first try, the `7881ad75` game at 18000 or 19560 s, did not keep soldiers on a cart island with these exes and was dropped.

**Re-measurement.** Arms: `714log` (`714cf31c` with only the tons added to the fetch line; it gives exactly the stored `714cf31c` numbers on g11 and s11) and `116a9e11`. Cases s11:210, g11:245, c3, 150 minutes in 10-minute segments (`run.sh`), metrics from `carts.py` (`carts-round2.jsonl`):
- **Goods** are the tons ordered by the completed runs. No log line records the tons unloaded, because a cart's unload books as `ShippedIn` like a ship's.
- **Wait passes:** `714cf31c`'s per-pass lines, or the passes of round 2's episodes.

Gold and inhabitants are all computers at the end. **Evidence: mechanism, n=1.**

| Case | Arm | Carts lost | Runs done | Goods (t) | Wait passes | Wait episodes | Turn backs | Restarts | Stock-outs | Gold | Inhabitants |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s11 | 714log | 0 | 48 | 915 | 0 | – | 0 | 0 | 11 | 89770 | 3819 |
| s11 | 116a9e11 | 0 | 48 | 915 | 0 | 0 | 0 | 0 | 11 | 89770 | 3819 |
| g11 | 714log | 1 | 176 | 3244 | 111 | – | 0 | 0 | 14 | -8560 | 3359 |
| g11 | 116a9e11 | 4 | 164 | 2711 | 107 | 7 | 0 | 0 | 4 | -3732 | 3452 |
| c3 | 714log | 2 | 145 | 2362 | 158 | – | 0 | 0 | 7 | -9828 | 3586 |
| c3 | 116a9e11 | 3 | 149 | 2589 | 95 | 6 | 0 | 0 | 7 | 2826 | 4020 |

- **s11:** the identical game.
- **c3 (the long stand):** wait passes 158 → 95, runs done 145 → 149, goods 2362 → 2589 t. Carts lost 2 → 3. Player 0's cart lost at (216,176) at 19354 s is in both arms. Player 1's cart 79 left on a clear road at 21761 s, and player 8's soldiers reached it near its Kontor at (112,220) 136 s later. With `7ca23668` it had turned home into them; with `116a9e11` it drove on and still died. Player 0's second cart, at (214,176), went at another time in each arm (25566 s vs 24466 s). Both are order-2 (city order) carts at the spot where player 3 or player 2 shot it, after the games diverged.
- **g11:** carts lost 1 → 4. Player 7's cart 12 (17056 s) is in both arms. Player 7's cart 44 left at 17208 s: `714cf31c` waited there for 6 soldiers on the island, while the road check found them more than 12 tiles from the road. Player 2's soldiers reached it 56 s later. Player 0's two carts at (214..216,176) were lost after the divergence. Runs done 176 → 164 and goods 3244 → 2711 t follow the diverged game. Wait passes 111 → 107.
- **Turn backs** were 0 in the final arms. The `7ca23668` run (replaced by `116a9e11`) had 1 in g11 and 1 in c3, with no restart within the runs.
- Gold and inhabitants: g11 −8560 → −3732, 3359 → 3452; c3 −9828 → 2826, 3586 → 4020 (+12 %). All within the control swing (+8 % to +56 % inhabitants). The lost-cart differences (+1 to +3) are single carts, not a trend.

**Tick cost.** Back to back, one exe at a time, the first 20 minutes, `--wall --repeat 3`, two rounds: g11 758/816 µs (`714cf31c`) vs 740/790 µs (`116a9e11`); c3 2413/2565 vs 2518/2532 µs. The rounds differ by up to 6 %, the arms by less. **Profile:** a timer around `cart_supply`, in throwaway builds of both, over the same 20 minutes: 724 calls; g11 103.0 vs 103.8 ms in total, c3 136.8 vs 140.7 ms. That is about 0.4 % (g11) and 0.2 % (c3) of the tick time, and round 2 adds about 3 % to it in c3. `decide_cart` is not timed apart: it is in "ships" (131/133 µs per tick in g11), and only a turn back adds a replan there.

**Upstream:** `714cf31c`, `a7d772c3`, `7ca23668` and `116a9e11` cherry-pick cleanly onto `origin/main` (the allowlist lines sit among lines main has). Built there with `-Werror`, the cart tests (28) and all `ai` tests (497) pass. Nothing is Industrialist-only: the hold uses `ShipNote::cooldown`, which main has, and no state version.

Open:
- Walking soldiers: the road check sees where soldiers stand, not where they go. Two carts (g11 player 7, c3 player 1) left on a clear road and were reached by soldiers within about 2 minutes. Wider reach (soldiers chase up to `range8 + 64`) or a look at the soldiers' targets are the next steps if more cases show.
- Carts parked at home are destroyed by raiders (player 0's carts at (214..216,176), in both arms). No rule moves a parked cart away.
- Two cities of one player on one island share the cart. Each counts the hold down, so the hold is shorter there.
