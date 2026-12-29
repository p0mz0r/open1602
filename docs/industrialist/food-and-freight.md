# Food and freight results

Decision checks and benchmarks for [steps 0 through 2](implementation-plan.md). The step 1 reference build used the simulation at `28d2ef00`, before changing the planner or logistics. All changes are shared Improved AI decisions. No new save fields, rule settings or characters are involved. Classic AI is untouched.

## Build and test setup

Windows x64, MSVC 19.50, CI preset, installed ANNO1602 data, no additional mods. zlib comes from the workspace vcpkg installation:

```text
cmake --preset ci -DZLIB_INCLUDE_DIR=<vcpkg_installed>/x64-windows/include -DZLIB_LIBRARY_RELEASE=<vcpkg_installed>/x64-windows/lib/z.lib
cmake --build --preset ci --target o1602_tests o1602-tool
```

Copy `z.dll` next to `bin/o1602-tool.exe` and `tests/o1602_tests.exe`. Run the suite with `USERPROFILE` pointing to an empty folder. Otherwise one History Edition test finds the real installation. Result: `o1602_tests --no-data` ran 1,988 cases at step 1 and runs 1,995 at step 2, 0 failed, 0 skipped. `tools/check_ai_constants.py` and `tools/check_ai_view.py` pass.

## Decisions

Set `O1602_AI_LOG=1` and run `o1602_tests "food shortage"`. The [synthetic test](../../tests/unit/test_ai.cpp) `"food shortage with booked surplus or loaded ships due"` needs no game data and runs under both bread settings with corresponding grain and bakery yields. Its buildings have no upkeep. The computer has 10,000 gold. Home (1/0) and the colony (3/0) each have 100 residents and no food. Both draw from supplier 2/0. One ton is 32 stock units.

| Condition | Original decision | Current decision |
|---|---|---|
| Loaded ships due before the store runs out bring it to 30 minutes of demand | New producer | No new producer |
| Supplier holds 25 t, keeps 5 t and has a 20 t pickup pending | Order a second 20 t | No additional pickup |
| Supplier gains 10 t with that pickup pending | Request 30 t | Request 10 t on a direct run |

Cancellation frees the booked stock. A run already assigned to the destination suppresses a duplicate. The booking check applies to immediate pickups of all wares. Fleet sizing and ascent forecasts still count an own supplier whose stock is temporarily committed.

The AI assigns both ships. The test runs the fleet through pickup and unloading with consumption and further AI decisions paused. Of the supplier's 35 t, the colony receives 20 t, home receives 10 t and the supplier keeps 5 t.

The logistics test `"flour beyond the bakery catchment"` confirms that flour in a Kontor outside a bakery's reach stays in storage, and the bakery produces nothing until a market connects it. No decision change was needed.

### Rejected: grain-farm repair

A third change planned a grain farm instead of a bakery when a mill sat idle without grain, after trying a fishing hut first. It fired as intended but brought no measurable food gain (see the idle bread chain below), so it was removed. [`grain-repair.patch`](../../measurements/industrialist-food/grain-repair.patch) restores the code and its test cases. Reconsider it only if a real save shows idle mills causing hunger.

## Benchmarks

Both builds ran the same command on the same saves with `O1602_AI_LOG=1`, 4 players, level 2, AI phase 0 and one-minute periods. [`metrics.py`](../../measurements/industrialist-food/metrics.py) reads the per-minute food ledger. A risk episode starts when a city's stock drops below 30 minutes of demand. `gap60_units` is unmet demand over the next 60 minutes, and `recovery_minutes` is the time until demand is met and stock is back to 30 minutes. Plans, results and verdicts are in [`measurements/industrialist-food`](../../measurements/industrialist-food/).

| Set | Start | Games × minutes | Final state hash | Food outcome | Residents |
|---|---|---|---|---|---|
| [Fresh](../../measurements/industrialist-food/fresh/) | New game | 3 × 180 | Identical on all | Identical. No unmet demand | Identical |
| [Depleted stores](../../measurements/industrialist-food/stress/) | Minute 40, food of seats 0–1 cut to reserved stock | 3 × 75 | Identical on all | Identical | Identical |
| [Grain loss](../../measurements/industrialist-food/grain/) | Minute 65, grain farms and non-bread food producers demolished | 3 × 75 | Identical on all | Identical | Identical |
| [Idle bread chain, with grain repair](../../measurements/industrialist-food/idle/) | Minute 65, grain farms demolished, other food producers disabled | 8 × 180 | 5 of 8 differ | Identical in all 8 games | 12,016 → 11,956 (−0.5%) |
| [Idle bread chain, shipped changes](../../measurements/industrialist-food/idle-kept/) | Same saves | 8 × 180 | 7 of 8 identical | Identical in all 8 games | 12,016 → 12,089 (seed 3 only) |

In every set, `gap60_units`, `unfilled_units`, `short_minutes` and `supplier_short_minutes` are unchanged. Supplier cities had no shortage in any run.

The grain-loss run caught a regression in the first version of the grain repair. Planning a grain farm while a fishing hut was still possible delayed food and raised unmet demand on seed 5. A fishing-first rule fixed that before the repair was removed. The fresh, depleted-store and grain-loss sets were rerun on the final build, and all nine games match the original build.

The idle-chain set is where the grain repair fired. Player 0 plans grain farm 21503 at minute 65 instead of waiting. Unmet food is identical over three hours. Mean recovery rises from 26.9 to 27.0 minutes and mean upkeep growth from 131.8 to 134.6 gold. Residents change by +0, −160, −144, 0, +73, +114, +57 and 0 per game. The direction is mixed, and differences appear about two hours after the decision. This looks like divergence noise, not harm. The verdict tool still reports the inhabitant check as failed, because it compares means strictly when the standard error is unavailable.

Without the repair, seed 3 is the only game that differs. At game minute 179 (run minute 114 of 180), player 1 orders a ship 10 seconds later than on the original build, right after dispatching a food run. The remaining 66 minutes of drift account for the resident difference. Food metrics are unchanged, because every risk window had already closed.

**Reading.** The shipped fixes (stock booking and the inbound-ship check) leave behavior unchanged in 16 of 17 games and change food outcomes in none. They correct cases the unit test shows directly, but duplicate pickups don't happen often enough in these short runs to show up in game. The grain repair fired in the idle case without a measurable food gain and was rejected. Nothing supports a gain claim. These are mechanism and short metric runs, not final-stage evidence.

Replaying the full 180 minutes of idle-chain seed 3 reproduced both state hashes (`938c3688e883bf7a` original, `6db92d6d3c920bbc` shipped), resident counts (1,656 and 1,729) and all nine recorded metrics. This repeats an existing pair and adds no independent samples.

### Recreating the start saves

Start saves stay in `build/` and are pinned by SHA-256 in each plan. [`deplete.patch`](../../measurements/industrialist-food/deplete.patch) makes the idle-chain saves: apply it to `bench.cpp`, build `o1602-tool` and run `bench --players 4 --seed N --minutes 65 --ai open1602 --level 2 --out idleN.o1602`. Two variations of the same edit produce the other sets. Grain loss also demolishes food producers that don't use flour and leaves every emptied producer enabled. Depleted stores cut only food stock of seats 0 and 1, at minute 40.

## Step 2. Freight decisions

Run `o1602_tests "freight benchmark"` with `O1602_AI_LOG=1`. Standard output gives actual delivery times and totals. The supply lines on standard error give the chosen ports and estimated seconds. The [fixtures](../../tests/unit/test_ai.cpp) use synthetic islands and the simulation's fleet. [Recorded output](../../measurements/industrialist-freight/fixtures.txt) includes the separate extra-Kontor test.

### Two suppliers for one destination

Both ports offer 24 t above reserve. The southern port is closer to the destination. The ship starts near the eastern port and must sail around the large island. The assigned ship has half health and either starts empty or carries 100 t of wood. Swapping its position in the fleet leaves both ships at their original coordinates.

| Initial cargo | Phase 1 estimate, assigned ship first / second | Phase 1 actual | Step 2 estimate, either order | Step 2 actual |
|---|---:|---:|---:|---:|
| Empty | 22 / 15 s | 65.90 s | 62 s | 62.15 s |
| 100 t | 28 / 15 s | 82.60 s | 81 s | 80.85 s |

Phase 1 logged only the supplier-to-destination leg. Step 2 ranks pickups by travel from the assigned ship through the supplier to the destination. The eastern pickup saves 3.75 s empty and 1.75 s loaded. Local estimates use the fleet's course search, including alternate Kontors, with the ship's speed and damage. Candidate comparisons model up to one hold of cargo. The final estimate models the ordered transfers and intermediate port waits on a copy of the ship. It assumes clear water and successful transfers. Turns, traffic and combat can delay arrival.

A second pickup is ranked from the first port. Distant or incomplete courses and second-pickup comparisons use the existing distance allowance. Before assignment, supplier forecasts and fleet sizing average travel times over the player's ships. With no ships the existing nominal speed applies. The fleet limit, idle-ship purchase check and Classic AI orders are unchanged.

### Direct trips, second pickups and relays

| Controlled trip | Result |
|---|---|
| 20 t each of tools and bricks | 42.90 s at one port, 55.25 s with a second pickup |
| Urgent food, tools at another port | Delivered 80 t food in 47.10 s. Skipped the detour |
| Urgent food, tools at the same port | Delivered 80 t food and 20 t tools in 50.25 s |
| Three holds occupied by wood | Delivered 50 t food in 77.95 s, kept all 150 t of wood and made no tools booking |
| Lost ship before loading | The spare took the released 24 t order and left the supplier 5 t |
| Direct vs staffed relay, both hold settings | Same 24 t delivered in 41.70 s direct vs 64.05 s by relay |

The old unload order stopped at 50 t even when a ship booked more. The new order unloads up to the booked amount with a minimum allowance of one hold for goods already aboard. The planner reserves whole empty holds for the first ware before offering space for a second. It keeps existing active deliveries. Combining the two pickups above saves one stop and uses the same ship. No new ship or recurring cost was charged in the synthetic tests.

The relay test uses a staffed intermediate port with 100 residents consuming food, space for 100 t and 8 t in store. Dispatch checks every 10 s. The second ship starts only after the 24 t arrive and the port can spare them above 5 t. The handoff at 50 s limits this single batch to at most 28.8 t/min on the slower stage, before return travel. End-to-end throughput over both assigned ships is 11.24 t per ship-minute vs 34.53 direct. Direct service wins here. The intermediate port has one Kontor. The player relays only across cities with several Kontors, unloading on one coast and loading on the other, which this test does not cover. No persistent relay orders, save changes or new coordination after losses were introduced.

Run `o1602_tests "a further Kontor at"` for the extra-port evaluation. On the long island, the site chosen by `further_kontor_site` and approved through `need_further_kontor` reduces the southern approach estimate from 86 to 8 seconds. That is one approach, with no economic payback measurement. Keep the existing two-extra limit, level, market, affordability and rule checks.

### Relays across cities with several Kontors

29 December. The player relays only where cities have several Kontors: they share one stock, so cargo unloaded on one coast can be loaded on the other. The fixture above has one Kontor per city, and so had every bench game, because `Rules::more_kontors` is off by default. `bench --more-kontors` switches it on.

**Distances** in tiles, shortest water way between two cities' ports, direct and over the best third city ([relay_distance.cpp](../../measurements/bench/relay_distance.cpp)). They leave out loading times, traffic and what the crossing city uses.

| Save | Cities | Result |
|---|---|---|
| Player's Monsterland Kontor | 21, 18 with several Kontors | A crossing is shorter for 163 of 210 pairs, by more than 60 tiles for 130. Longest saving in proportion: 227 direct, 67 by relay |
| Four bench games at minute 1,200 with several Kontors | 3 or 4 each | To the capital: 166 against 132 for one colony, 430 against 399 for another, direct is as short or shorter for all others |

So relays pay on a map of many adjoining islands with many settlements, as the player uses them, and hardly matter in the benchmark's worlds. Planned relays are still not built. A test for them needs such a map.

**The games themselves** (`C:/tmp/kontors-1/runs`, seeds 17 and 19, phases 0 and 600). The Industrialist builds 5 to 9 further Kontors. Against the same games with one Kontor per city:

| Seed, phase | Residents | Gold | Tool gold, whole game |
|---|---|---|---|
| 17, 0 | 1,052 / 1,247 | 189,236 / 760,562 | +27,230 / +37,485 |
| 17, 600 | 1,242 / 1,029 | 870,148 / 450,328 | +30,170 / +3,570 |
| 19, 0 | 1,304 / 1,287 | 772,309 / 704,925 | +41,580 / +30,170 |
| 19, 600 | 1,199 / 1,146 | 724,855 / 384,085 | +49,700 / -9,450 |

Three of four end with fewer residents and less gold. All computers get the further Kontors, and four games cannot separate that from chance.

### Two destinations sharing a supplier

Home and colony each start with 100 residents and no food. Every 12 minutes the supplier receives either 24 t at once or two 12 t batches 30 seconds apart. The fixture runs consumption and AI logistics every 10 seconds and the fleet every 50 ms for one hour. It fixes population and supply to isolate freight. The six-hold ship uses normal load slowdown and the eight-hold ship has none.

| Batches | Ships | Deliveries | t per fleet ship-minute | Longest gap | City-minutes below full supply | Episodes |
|---|---:|---:|---:|---:|---:|---:|
| Single | 1 | 5 | 2 | 1,499.30 s | 31.50 | 3 |
| Single | 2 | 5 | 1 | 1,513.95 s | 32.17 | 3 |
| Split | 1 | 10 | 2 | 850.20 s | 28.17 | 6 |
| Split | 2 | 10 | 1 | 752.75 s | 34.00 | 12 |
| Split, second ship unavailable until 50 s | 2 | 10 | 1 | 817.20 s | 28.00 | 6 |

Every run delivered 120 t and left 5 t at the supplier. Results matched under both hold settings. The longest gap includes the start and end of the run. City-minutes sum ten-second samples below full food supply across both settlements. Two cities short for a minute count twice.

### Why the second ship increases measured shortage time

The first dispatch sends 12 t home. At 30 s, the second batch arrives while ship one is sailing. With another ship ready, the home route already counts as covered and the colony gets the batch. With one ship, dispatch waits until 50 s. Home has received its first shipment, but has less than ten minutes of food left. The home priority rule sends it the second batch too. The different opening allocation persists through the hour.

| Split supply | Delivered home / colony | Time short home / colony | Food consumed | Unfilled ledger units |
|---|---:|---:|---:|---:|
| One ship | 72 / 48 t | 0:40 / 27:30 | 118 t | 10,748 |
| Two ships | 60 / 60 t | 16:40 / 17:20 | 120 t | 8,620 |
| Two ships, second unavailable until 50 s | 72 / 48 t | 0:40 / 27:20 | 118 t | 10,559 |

Times are minutes and seconds. The control changes only the initial availability of ship two. The home city loses 16 minutes of full supply with two ships, while the colony gains 10 minutes 10 seconds. The total rises by 5 minutes 50 seconds. Repeated shortfalls count at both cities. The ledger counts requests again while past demand remains unmet and decays each tick, so its unfilled units cannot be converted into unique tonnes of missing food. Two ships reduce those units by 19.8% and consume the 2 t that would otherwise stay at home. No artificial dispatch delay was added.

Single batches have a different explanation. Both fleets deliver 72 / 48 t, so the four extra shortage samples come from arrival timing. One batch already fits aboard one vessel and an extra hull adds no supply.

A temporary timer around the one-hour simulation loop gave the following median wall times over seven runs in an optimized MSVC build. Timings include consumption, fleet ticks and AI logistics. Other benchmark games ran concurrently. Treat differences as indicative only. Both hold configurations used the same ships, with no shipbuilding or upkeep transactions in this isolated loop.

| Schedule | Ships | Six holds | Eight holds |
|---|---:|---:|---:|
| Single | 1 | 60.6 ms | 58.8 ms |
| Single | 2 | 126.4 ms | 116.3 ms |
| Split | 1 | 48.8 ms | 57.4 ms |
| Split | 2 | 126.9 ms | 133.9 ms |
| Split, late second ship | 2 | 125.7 ms | 118.0 ms |

### Step 2 game results

[Plans, paired results, verdicts and timings](../../measurements/industrialist-freight/) compare three builds: step 1 at `dd2eeeed` (`phase1`), the first step 2 build (`phase2`) and step 2 with the second-ware fix below (`fix`). All used the same default configuration, players, difficulty, periods and AI phase. All save hashes were checked. Grain loss and idle chains reuse the archived step 1 and first step 2 logs. Fresh and depleted stores were rerun on 8 seeds instead of 3, with both earlier builds rebuilt from source. The archived step 1 hashes reproduced. The two merchant configurations above were exercised in the fixtures. Full-game runs used the default balance.

| Set | Games | Verdict, fix | Unfilled ledger units | City-minutes short | Residents, step 1 / first step 2 / fix | Mean recovery, minutes | Mean upkeep change |
|---|---:|---|---:|---:|---:|---:|---:|
| Fresh | 8 × 180 | Pass | 0 to 0 | 0 to 0 | 7,986 / 7,920 / 8,094 | 9.89 to 9.22 | 162.60 to 147.08 |
| Depleted stores | 8 × 75 | Pass | 253 to 253 | 12 to 12 | 5,737 / 5,756 / 5,756 | 11.85 to 11.85 | 136.67 to 134.27 |
| Grain loss | 3 × 180 | Pass | 31,001 to 29,250 | 168 to 161 | 1,553 / 1,621 / 1,621 | 41.33 to 41.33 | 72.92 to 91.25 |
| Idle bread chain | 8 × 180 | Pass | 7,657 to 7,657 | 83 to 83 | 12,089 / 12,409 / 12,421 | 26.93 to 26.41 | 131.81 to 127.47 |

Food columns compare step 1 with the fix. No supplier shortage was recorded in any set. Fresh games are now judged at the `metric` stage: they never run short of food, so a mechanism verdict, which needs food metrics to improve, could not pass there. The first step 2 build still fails fresh games on residents.

### Why fresh and depleted stores failed

The first 3-game runs failed by 17 and 6 residents. Expanding the sets showed two separate causes.

Depleted stores was noise. On 8 seeds every food metric is identical to step 1, and the first step 2 build has 19 more residents.

Fresh games exposed a defect. Matching the logs of both builds, after removing estimate-only fields, gives the first changed decision in each game. In seeds 2, 5 and 101 it was a run that newly carried a second ware the city did not lack. Step 2 picks a second ware's supplier by the leg from the first port. The keep target grows with the distance from that supplier to the city. With debug logging, seed 2 at 4002 s chose a partner near the first port instead of the one near home. That raised the food target from 819 to 1,019 units against a stock of 906, and the city bought 20 t of food for 520 gold. Across the 8 fresh games the first build placed 3 such food orders. Players ended with 4,465 less gold than in step 1.

The fix judges a second ware's need by the source the city would use for that ware alone. The run still loads it at the first port when it is needed. The test `"a second ware loaded near the first port is bought only when the city lacks it"` fails without the fix and passes with it. Assigning the ship's speed was ruled out first: a build using the fleet's first ship for the keep target matched the first step 2 build in all 16 games.

With the fix, fresh residents rise from 7,920 to 8,094, 108 above step 1. That gain is not evidence of economic improvement. Single games still swing by more than 100 residents either way after small changes: seed 17 gains 187 over the first step 2 build and seed 101 loses 17. Depleted stores and grain loss are unchanged by the fix, and idle chains gain 12 residents.

These are single-phase comparisons, so the verdicts give directions, not significance. Mean ticks in `timings.csv` include logging and runs of other jobs and builds in parallel, so they cannot be compared. The food gain is still concentrated in grain-loss seed 11, so a general economic gain remains unproven.

Grain loss improved by 5.65% on unfilled units, entirely on seed 11. The first changed order there was a purchase of ware 23 from another supplier. Seat 0 later imported 9 t of food. Seat 2 accounted for 1,506 of the 1,751 fewer unfilled units. The improvement cannot be attributed solely to the direct delivery. Mean upkeep growth increased by 18.33 gold. On idle chains the total unfilled demand stayed flat. The mean gap per episode improved because seed 2 recorded an extra risk window with the same total unmet demand.

To reproduce, copy each plan into `build/` beside the start saves described above. The five extra depleted-store saves come from [`stress-saves.patch`](../../measurements/industrialist-freight/stress-saves.patch) applied to `bench.cpp` at `dd2eeeed`, built with zlib, running `bench --players 4 --seed N --minutes 40 --ai open1602 --level 2 --out startN.o1602`. It reproduces the archived `start5.o1602` hash. Run the jobs from `tools/measure/measure.py jobs` with the corresponding binaries and `O1602_AI_LOG=1`. Run [the food ledger evaluator](../../measurements/industrialist-food/metrics.py) on the run directory, then `collect` and `verdict` as in the [measurement protocol](../ai-measurement.md). The bundled 600-minute qualification remains separate.

## Step 2b. Small tool runs

A city out of tools builds nothing. On the sprawl branch's 9 Gigantes save, none of eight giants got tools while their donors held 23 to 29 t. Step 2b rebuilds the sprawl branch's small runs on step 2's routing and booking in `ai_logistics.cpp`.

- A city holding less tools than a full run (`tools_critical`, under 10 t) falls back to runs of at least `kEmergencyRun` (3 t) when no source spares a full run. Other goods keep the full run.
- An own donor gives what lies beyond 20 t, only if its stock did not fall over the last ten minutes. A partner gives what it offers beyond 5 t. `unbooked` deducts other runs' loads once, and cancelling a run frees them.
- A run already bringing tools to the city suppresses a second one. Hungry food still comes first. Fleet forecasts and `supply_ships_wanted` count full runs only, so a small run never buys a ship.
- The log marks each run with `small tool run: ship S, N t from city A to B`.

Not taken from the sprawl branch: the extra tools for waiting pioneer houses (`district_materials`), the rewritten `own_spare` and `supply_urgency` for tools and wood, and tools from a nominal producer. These belong to step 4's material budget. They would also change full runs, while a small run is capped by the donor's spare anyway. The aggressor worktree's colony cargo fix covers the aggressor's colony ship, not supply runs.

**Fixtures.** Run `o1602_tests "small run from donors"` and `o1602_tests "small tool run books"`. Two donors each hold 23 t against the 20 t floor, and the home city has none. Before the change no run went out. Now the first run loads 3 t and delivers 3 t, and a second ship stays idle. At 22 t, for bricks, or from a donor whose stock fell 10 t in ten minutes, no run goes out. A drawing-down donor with 48 t still sends a full 20 t run. A colony's 6 t run leaves home nothing until it is cancelled, and then home gets the 6 t. A hungry city loads 80 t of food first. It takes 3 t of tools only from the same port and skips a detour to another one. The freight benchmark output is identical to [the recorded fixtures](../../measurements/industrialist-freight/fixtures.txt), and the food-shortage test passes. `o1602_tests --no-data` runs 2,015 cases, 0 failed. The four food game sets were not rerun.

**9 Gigantes.** The baseline's save and commands (120 minutes, period 5, phases 0, 300 and 900, plus a traced phase 0), llvm-mingw clang Release. [Files and summary](../../measurements/industrialist-sprawl/tool-runs/). The traced run ends with the same state hash as the untraced one.

| Phase | Inhabitants, baseline / 2b | Giant-island inhabitants | Giant-island houses | Gold | Mean tick |
|---|---:|---:|---:|---:|---:|
| 0 | 45,677 / 45,171 | 19,871 / 19,747 | 908 / 893 | 3.09 / 2.99 M | 23.3 / 17.1 ms |
| 300 | 45,444 / 45,307 | 19,609 / 19,445 | 897 / 890 | 3.08 / 3.15 M | 19.9 / 16.0 ms |
| 900 | 45,056 / 45,835 | 19,495 / 19,560 | 888 / 905 | 3.06 / 3.05 M | 22.7 / 17.5 ms |
| Mean | 45,392 / 45,438 | 19,658 / 19,584 | 898 / 896 | 3.08 / 3.06 M | 22.0 / 16.8 ms |

The baseline ran 8 games at once and this run 4, so the ticks are not comparable. The traced run logged 40 small runs with 217 t in all. They came from 9 players and went to 21 cities, 8 of them giant-island homes. Player 8's home 6/0 received six runs of 5 to 9 t. Four donors (302/0, 132/0, 77/0 and 183/0) later received a small run themselves, 5 to 37 minutes after giving. 183/0 received one 5 minutes after giving. The ten-minute check sees no stock fall before a donor gives. It cannot see the donor's own building that follows.

**Reading.** The mechanism fires on the giant save, and every run stays below a full run. Inhabitants change by −506, −137 and +779 across phases, and giant-island inhabitants by −124, −164 and +65. That is within the phase spread, so this shows no growth effect. These are mechanism-level results, not a significance claim. The step names time to the next construction. It is not extracted here.
