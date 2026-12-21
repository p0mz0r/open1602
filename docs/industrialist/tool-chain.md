# Industrialist tool chain and tick cost on 9 Gigantes

[The upgrade budget](upgrade-budget.md) left tools as the main material that blocked promotions in the Industrialist growth capital Zwackau (7/0). Round 4 adds a capital tool chain driven by the upgrade forecast. Zwackau's own deep ore mine now delivers ore from minute 25, where round 3 started at minute 109. Merchant promotions there doubled from 15 to 30, and tools-only failures fell from 50 to 18. Residents in Zwackau stayed about the same. The empire ended with fewer residents and lower operating income than the same merged code without the rule. One run per arm, player 9, 120 minutes.

| Minute 120 | Settler r3 | Settler r4 | Industrialist r3 | Industrialist r4 | Industrialist r4 without the rule |
|---|---:|---:|---:|---:|---:|
| Zwackau residents | 2,283 | 2,247 | 2,147 | 2,227 | 2,220 |
| Zwackau houses | 151 | 135 | 171 | 158 | 155 |
| Zwackau merchant houses | 48 | 51 | 28 | 43 | 33 |
| Total residents | 5,245 | 5,084 | 4,939 | 4,753 | 5,109 |
| Gold | 240,399 | 239,389 | 236,397 | 243,037 | 258,773 |
| Net operating income per minute | 5,490 | 4,261 | 3,324 | 3,912 | 4,420 |
| Mean of taxes less city costs per minute | 3,973 | 3,828 | 3,508 | 3,549 | 3,717 |
| Merchant promotions in Zwackau | 35 | 38 | 15 | 30 | |
| Merchant failures: wood / tools / both | 19 / 76 / 6 | 9 / 77 / 1 | 36 / 50 / 3 | 32 / 18 / 5 | |
| Zwackau tools made / bought / shipped in, t | 203 / 163 / 45 | 212 / 149 / 0 | 170 / 126 / 45 | 199 / 184 / 0 | 185 / 155 / 23 |
| Zwackau ore mined, t (first minute) | 16 (109) | 0 | 16 (109) | 131 (25) | 0 |
| Mean CPU microseconds per tick | 26,540.3 | 4,752.3 | 27,296.4 | 4,943.9 | 6,671.8 |

Round 4 is the merge of p0mz0r/industrialist with main through #996 (bd76f174). Main changed both characters, so the round 3 columns measure the whole branch. The last column shows only the rule. It is the same merged code with the trigger and the saving switched off. Round 3 timings were logged on a loaded machine. Round 4 timings are unlogged, sequential and quiet, the without-rule column concurrent.

## What the Industrialist does

`develop_district` already builds the first toolsmith when the forecast tool shortfall can be met from stocked iron. For the Industrialist's growth capital it now also walks back the chain while the growth forecast's tools (`growth_materials`, which includes `upgrade_materials`) exceed the stock and its quarter-hour trend. It adds a toolsmith while 20 t of iron waits, a smelter while 20 t of ore waits, else the ore mine (`tool_link`). Each goes through `need()` with its usual limits: the original's single-smelter cap, attempts, sites, affordability. Urgent food runs first, and the existing woodcutter rule still counts the smelter's wood in the stock trend.

The trigger alone changed nothing in round 3's run. Its mine request reached `develop_mine`, which found neither the mine nor its first market affordable. It then waited for supplies until `rearm_mines` saw the mine paid for (10 t tools, 20 t wood, 5 t bricks). Zwackau's stock never held both at once. For most of minutes 2 to 23 tools stood at 8 to 16 t while wood stayed near zero; from minute 24 wood rose to 60 t while tools stayed at zero. Ascents, houses and food producers took whatever arrived.

So while the capital's first ore mine waits for supplies and neither iron nor ore waits, `saving_for_mine` holds. `material_lock` locks building material in the capital, which stops ascents. `develop_district` returns before services and housing. Food producers and the trigger still run. Once the stock pays for the mine, the slot rearms, the mine is searched, and the lock releases on the next refresh. Classic, other characters and the save format are unchanged: the lock is the existing city order, and the waiting state is the mine slot's existing attempts.

In the merged run the mine was placed by minute 24. In the logged run before the merge, the lock held for 23 of the first 25 minutes. With #989, the trigger without saving and the code without either still mined no ore in Zwackau in 120 minutes. A lock without the district hold ended worse on every row: 2,078 residents in Zwackau, 34 merchant houses, 4,612 in total, net 2,630. Before the merge the same rule gave 2,104 Zwackau residents, 35 merchant houses and 4,762 in total, against 2,147, 28 and 4,939 in round 3. A hold without the lock built 134 houses in Zwackau.

After the mine, one smelter and one toolsmith ran at about 2 t a minute. Ore stayed at 10 to 20 t, below the 30 t the original requires for a second smelter. A second toolsmith came only at minute 118, when iron first waited. The capital still bought 184 t of tools. Against the without-rule arm, the rule cost 363 residents outside a nearly equal capital, 508 gold of net income at minute 120 and 4.5% of the mean operating margin. It gained ten merchant houses in the capital. This is one pair on one save.

## Tick cost

The round 3 upgrade forecast is not where round 3's extra 2.5 to 3 ms went. A build timing `upgrade_materials` with a steady clock counted 216,072 calls taking 2.39 s over the Industrialist's 144,000 ticks: 17 µs per tick, about 0.1% of a tick. Three Settler runs started together on the same load measured 11,962.9 µs before round 3 (12865e6c), 12,084.3 µs with round 3 (b510072e) and 11,969.7 µs with the cache (14ff8ea6). The 10 to 12% of round 3 came from logged runs on a loaded machine. The bench reads a 15.6 ms thread clock, so means over 144,000 ticks still carry noise of a few percent.

Following 8e36f2b0, `upgrade_materials` now counts each city's eligible ascents once per Improved tick and reuses them until the next command or tick. It caps the counts per call. In the Settler profile, its time fell from 1,355 ms to 962 ms for the same 194,291 calls. Both round 3 endpoints stayed bit-identical with the cache:

| Arm | Round 3 end save SHA-256 | With cache (14ff8ea6) |
|---|---|---|
| Settler | `82ec2764316e60365f78dccdffde861e8b54a5866c4981746d95e8583c31139e` | same |
| Industrialist | `31fb56a094a299fa5dc47475b095d748481fe701680db21dfe23a82922f8c25d` | same |

The merged code ticks about a fifth as long unlogged as round 3 did logged. With `O1602_AI_LOG=1` it ran at about 97 s of CPU per game minute. Of 580 s in the first six minutes, 229 s went to the logged valuation lines (`value build ... us`). The round 4 arms therefore ran without logging.

## Reproduction and data

* Inputs as in the [baseline](growth-scope.md#reproduction-and-checks). Freeze the warnings-as-errors Release tool from bd76f174, SHA-256 `2f5b0d87269c3b9569048c9d0ff7238e139627b49ff2038c78bbde7d5037dfcd`. Run Settler, then Industrialist, one at a time, unlogged: `bench INPUT --minutes 120 --period 5 --per-player --out END.o1602`. Endpoint SHA-256: Settler `75bdf0685d4c8ecc8d444b2056c371b6f8c3fe70d386cf893bc874a15964dd8d`, Industrialist `ce63a2d3623179d9af2e04b9530dd2d6d99379f40d883d9097243a467b5661b3`. Read net income from `war_gold_for` as before. The margin row averages each five-minute bench line.
* Diagnostic replays add, at each minute end, Zwackau's stock and one-minute ledger flows of ore, iron, tools and wood, and the round 3 houses.cpp attempt observer. Each replay reproduced its arm's endpoint. Arms without the rule switch off the trigger, the saving or the district hold in a copy of `ai_planner.cpp` linked with the same objects.
* [Summary and hashes](../../measurements/industrialist-tool-chain/summary.csv), [Zwackau chain by minute](../../measurements/industrialist-tool-chain/zwackau-chain.csv), [timing and profile](../../measurements/industrialist-tool-chain/timing.csv).
* A unit test covers `tool_link`. The full suite ran 2,175 tests with the eight known local savegame failures and ten skips. The warnings-as-errors build, both AI checks against origin/main, clang-format 18 and clang-tidy 18 passed. Clang-tidy reported only the known warnings in world.hpp line 591 and the format string in ai_core.cpp.
