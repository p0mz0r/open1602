# Food and freight results

Decision checks and benchmarks for [steps 0 and 1](implementation-plan.md). The reference build used the simulation at `28d2ef00`, before changing the planner or logistics. All changes are shared Improved AI decisions. No new save fields, rule settings or characters are involved. Classic AI is untouched.

## Build and test setup

Windows x64, MSVC 19.50, CI preset, installed ANNO1602 data, no additional mods. zlib comes from the workspace vcpkg installation:

```text
cmake --preset ci -DZLIB_INCLUDE_DIR=<vcpkg_installed>/x64-windows/include -DZLIB_LIBRARY_RELEASE=<vcpkg_installed>/x64-windows/lib/z.lib
cmake --build --preset ci --target o1602_tests o1602-tool
```

Copy `z.dll` next to `bin/o1602-tool.exe` and `tests/o1602_tests.exe`. Run the suite with `USERPROFILE` pointing to an empty folder. Otherwise one History Edition test finds the real installation. Result: `o1602_tests --no-data` runs 1,988 cases, 0 failed, 0 skipped. `tools/check_ai_constants.py` and `tools/check_ai_view.py` pass.

## Decisions

Set `O1602_AI_LOG=1` and run `o1602_tests "food shortage"`. The [synthetic test](../../tests/unit/test_ai.cpp) `"food shortage with booked surplus or loaded ships due"` needs no game data and runs under both bread settings with corresponding grain and bakery yields. Its buildings have no upkeep. It checks orders only. The computer has 10,000 gold, 100 residents and no food at home. The destination is city 1/0, the supplier 2/0. One ton is 32 stock units.

| Condition | Original decision | Current decision |
|---|---|---|
| Loaded ships due before the store runs out bring it to 30 minutes of demand | New producer | No new producer |
| Supplier holds 25 t, keeps 5 t and has a 20 t pickup pending | Order a second 20 t | No additional pickup |
| Supplier gains 10 t with that pickup pending | Request 30 t | Request 10 t on a direct run |

Cancellation frees the booked stock. A run already assigned to the destination suppresses a duplicate. The booking check applies to immediate pickups of all wares. Fleet sizing and ascent forecasts still count an own supplier whose stock is temporarily committed.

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

### Recreating the start saves

Start saves stay in `build/` and are pinned by SHA-256 in each plan. [`deplete.patch`](../../measurements/industrialist-food/deplete.patch) makes the idle-chain saves: apply it to `bench.cpp`, build `o1602-tool` and run `bench --players 4 --seed N --minutes 65 --ai open1602 --level 2 --out idleN.o1602`. Two variations of the same edit produce the other sets. Grain loss also demolishes food producers that don't use flour and leaves every emptied producer enabled. Depleted stores cut only food stock of seats 0 and 1, at minute 40.

## What remains

- Benchmarks used the default bread rule. The revised rule is covered only by the unit test.
- No run produced a missed delivery or a duplicate pickup in game. The booking fix is backed by the unit test alone. A save with two settlements competing for one supplier would test it directly.
- Follow a pickup through unloading under partial cargo, ship loss and a distant alternative supplier. That leads into [step 2](implementation-plan.md#2-improve-freight-and-port-choices) delivery estimates.
- Final-stage runs (600 minutes, four phases) belong with the bundled changes, per the [measurement protocol](../ai-measurement.md).
