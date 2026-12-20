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
- **Meets did not stop the losses.** Most ships lost were merchant ships, and the after arm lost more in all three cases: 17 → 24 in total, 1 → 2 warships. Two players were razed in the after arm that survived in `ctl` (s11 player 8, s5 player 3), and one survived that nearly died in `ctl` (g11 player 7: 102 → 642 inhabitants). One phase per case cannot separate this from chance: `61deed9d` against `ctl`, which have no difference in war code, already moved the case inhabitants by −8 % to −36 % and the ships lost by −5 to +8. **No gain or harm is shown.**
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
