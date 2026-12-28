# Improved AI and the Industrialist

Proposed implementation for the Industrialist checkout at `28d2ef00`. The [audit](audit.md) covers the simulation at `22736d55`. Recheck overlapping Aggressor work on the integration branch before changing strategy, reservations, cart reach or save versions.

**Goal.** Grow a profitable capital with as many fully supplied, serviced residents as its terrain supports. Use specialized suppliers, trade and selective military action to sustain it. A second residential region is optional. [Three mature games](evidence.md) had 21, 4 and 13 settlements but only 2, 1 and 1 housing settlements respectively. This motivates concentrating housing. It gives no universal colony target.

## Current integration

The [behaviour checklist](behaviour.md) tracks the current work on `p0mz0r/industrialist-fidelity`. Check decisions against the interview and human games first. Record survival, population, profitability and runtime separately. Use the matched early-draw control for the integrated comparison because the first island search now knows the character. The earlier experiments and handoffs below describe their own revisions.

## Original delivery sequence

Each numbered step is a separate review and measurement boundary. Split independent behavior changes within a step when their effects cannot be attributed separately. Keep passing baseline behavior when a proposed gap fails to reproduce.

| Step | Depends on | Result | Status (2026-12-26) |
|---|---|---|---|
| 0–1 | Current Improved AI | Reproducible supply decisions and fixes for confirmed mistakes | Done ([food and freight](food-and-freight.md)) |
| 2 | 1 | Reliable delivery estimates and route choices | Done; relay stays disabled |
| 2b | 2 | Small tool runs for a city out of tools | Done |
| 3 | 0 | Verified market reach, mine chains, districts, frontier markets, town and farm candidates | Mine chains, districts and frontier markets ported ([sprawl port](sprawl-port.md)); farm candidates open |
| 4 | 1–3 | Recovery, safe redevelopment and bounded district growth | Material budget and rolling district growth done; recovery and redevelopment (items 1–3) open |
| 5 | 1–4 | Industrialist playable in controlled tests with save support | Identity (v27), growth scope and capital tool chain done; strategy decisions planned in [decisions](decisions.md) |
| 6 | 5 | Diplomacy and defense tested under economic pressure | Shared tactics done ([defense](defense.md)): defense, fleet defense (v26), ship safety, trade carts, mid-route ships (upstream #974, #981, #992, #999); [first tower with delivered cannons](colony-garrison.md) merged ([trace](garrison-trace.md): its one bad game was chaos), retaliation and peace preferences open |
| 7 | 5–6 and release checks | Fifth character eligible in fresh Improved games | [Draw, saves and mechanism comparison](step7.md) done. [Final checks](final.md) on seed 17 done; slice C measured, next steps [below](#continuation-2026-12-28), then more seeds |

**Tick cost.** On 9 Gigantes at 7aeedeec, serial and unlogged, the mean tick fits the 6.25 ms budget at speed 8 (Settler 4.75 ms, Industrialist 5.00 ms wall); 15–17% of ticks exceed it, and a further Kontor search causes about one 100 ms tick per two hours ([tick profile 2](tick-profile-2.md)). Supply reuse and the fleet grid are merged (upstream #1008). Since upstream #1022 the log skips repeated valuations; `O1602_AI_LOG=full` restores every line. Never time logged runs. Over 1,200 minutes both 9 Gigantes games outgrow the budget (mean 9 ms, [final](final.md#9-gigantes-1200-minutes)).

## Earlier handoff (2026-12-28)

This handoff describes `p0mz0r/industrialist` before the behaviour work.

**State:**

* **Bar: 9 of 64 Industrialists, 46 of 320 seats, 1,044 residents** (`measurements/bench/colony-load.csv`, [report](colony-materials.md)); before it 13, 50 and 948 (`base-rule-values.csv`, [report](no-second-town.md)). Older files ran with wrong bread and ship values and other characters per seat; do not compare with them.
* Merged since 26 December: [towers against raiders](raid-towers.md), [one payment to the pirates](pirate-payments.md), the bench's rule values.
* Archived, code only on a local branch: `p0mz0r/no-second-town`. It raises the collapses to 22 of 64.
* The player's seed 19 game is finished and analysed to minute 306 ([human games](human-games.md)).

**Next, in this order. Each step needs its own bench, and the first one the player's OK:**

1. **Make the goods the capital lacks.** Tobacco goods and alcohol run out while gold lies unused (44,000 on seed 20), and gold does not help when no one sells. Let the Industrialist's
   existing second town and colonies grow and process what the capital uses and does not make. First check in the `C:\tmp\town-log` logs and a logged base game why they do not:
   fertility, the crop chosen at the founding (`colony_rank`, `colony_crop_missing`), field limits (`colony_luxury`), or ships. Do not hold houses back for it: that [cost 40 % of the residents](own-goods.md).
   **Status 2026-12-28:** first part merged: colonies without people get bricks for their farms ([report](colony-materials.md)). 9 of 64 Industrialists collapse against 13, 1,044 residents against 948.
   Tobacco goods are still missing in the home city. Ranking colonies by the goods its people lack was measured and not merged ([report](colony-crop.md)): 16 of 64 collapse, seed 20 alone 8 of 16. Traced: the colony for the missing good landed where the crop does not grow, because the rank looks at islands with too little free land. Ranking only islands the search takes repairs seed 20 but shows no gain over all (11 of 64), not merged either. Next (proposed): trace what keeps the supply ships from the goods that wait in the colonies.
2. **Look at use before houses rise**, food included. Even the player's city was six minutes from running out of food at the end.
3. **Cost cuts by quantity, farms included** ([traces](collapses-13.md)).
4. **Upstream, only with the player's OK:** an issue and PR for the bench's rule values (`d5abfbc8`) and for the repeated payments to the pirates (`eabd4538`). `origin/main` has both faults. Neither is drafted.

**Games the player could play** (proposed, not decided): seed 20 for two to three game hours, for how tobacco goods and alcohol start on poor land; later 9 Gigantes from the existing save and seat, for the way from about
3,000 residents to aristocrats at scale. Make new start saves with the current tool first: the old ones in `C:\tmp\play-starts` carry the original's bread and ship values.

**Running a bench:** copy `build/werror/bin/o1602-tool.exe` to `ROOT\bin`, then `python -I measurements/bench/queue.py ROOT 17,18,19,20 1 0` and the same with `1 75` (about 50 minutes together),
`python -I measurements/industrialist-final/summarize.py ROOT/runs measurements/bench/NAME.csv`, `python -I measurements/bench/pair.py colony-load NAME`.

## Continuation (2026-12-26)

**Superseded by the section above.** No worker or game was running. Everything up to the second merge of `origin/main` (`3a9fc519`) is pushed to the fork ([upstream merge](upstream-merge.md)). Upstream took the same fix (issue #1117, PR #1118, merged). Next, in this order:

1. **Capital supply change: done** (`20fa042c`, pushed). It ends the giant capital's growth stop: 619 houses instead of 436 at minute 1,200, no visible harm on normal maps ([capital supply](capital-supply.md)). 
2. **Merge of `origin/main` at `2820bfde`: done and measured** ([report](merge-2820.md)). On the same maps the collapsed Industrialists fall from 14 to 6 of 32 and its residents rise from 570 to 930, nearly all from the weapon workshop fix (PR #1121). **Seeds 17–20 give other maps since #1063: compare only with `merge-2820.csv` or newer.** Next: trace the Industrialist's collapses on seed 20 (4 of its 8 games).
3. **Wood colony at the start: measured, not merged** ([report](wood-colony.md)). 11 (five foresters) and 13 (three) of 32 Industrialists collapse against 6; the lead of the first half hour is gone by minute 60.
4. **Leaving the main stage earlier: measured, not merged** ([report](main-gate.md)). No gain in residents, 13 of 32 collapse. The base itself has 11 of 32 with other start phases, so **6 of 32 is no longer the bar: use 17 of 64** (`merge-2820.csv` and `merge-2820-phases75.csv`). The sudden collapses that were traced are raids by two to four soldiers on cities without soldiers, for every character. A small guard before the raid was tried twice and did not reduce the falls (same report); holding ascents until the goods are [made at home](own-goods.md) costs 40 % of the residents. [Towers against raiders](raid-towers.md), the player's way, do: collapsed Industrialists 17 to 13 of 64, all seats 68 to 47 of 320. Merged; **the bar is now 13 of 64** (`raid-towers.csv`). The [13 left are traced](collapses-13.md): next the payments to the pirates, then a reserve for bought goods.
5. **Still deferred:** cutting costs in the home and largest city, and emergency recruiting over budget.

Wood hold is closed: both versions archived, only the report merged ([wood hold](wood-hold.md)).

Build, test and bench commands are in [final](final.md) (Release, warnings as errors, clang 18 format/tidy, `tools/check_ai_view.py` and `tools/check_ai_constants.py` against `origin/main` after committing). The local suite has 8 known failures (7 `data:`, 1 `history edition:`).

Round of 2026-12-23: [supply hold](supply-hold.md) and [colony garrison](colony-garrison.md) merged, [surplus shutdown](surplus-shutdown.md) archived (no benefit, code only on `p0mz0r/surplus-shutdown-3`), [garrison trace](garrison-trace.md) (chaos, rule kept), [toolmaker cap](toolmaker-cap.md) merged (118 → 3 smiths on 9 Gigantes).

**Slice C, in this order** (evidence in [final](final.md#proposed-slice-c-ranked)):

1. **Debt recovery, shared by all Improved computers.** Let a seat deep in debt cut costs in the home and largest city, which `restructure` never touches (phase 750: −373,616 gold, no city given up in 390 minutes); shrink an army with no war target to its budget before the gold is gone (58 soldiers at 726/min for 190 minutes); check why about 30 soldiers did not stop three raiders while emergency recruiting overspent ([garrison trace](garrison-trace.md)). Rerun both arms, since it changes every character. **Status 2026-12-24:** the army over budget and the empty colony are merged, both arms measured, passes ([debt recovery](debt-recovery.md)). A six-hour runway gate failed against it and is archived (code only on `p0mz0r/debt-runway`); its trace shows the Industrialist's phase 150 and 1050 losses are chance in who gets which land. Cutting costs in the home and largest city and emergency recruiting are deferred.
2. **Guard a lone home city.** Two of three pair Industrialists lost their only city with 8,000–17,000 gold banked and no tower. Probably shared (a Settler fell the same way). **Status 2026-12-24:** two versions measured, neither merged. The cause is shared: the stage order waits at its next market for wood the smelter burned. The full guard (`p0mz0r/lone-home`) fails the rule. The woodcutter alone (`p0mz0r/lone-home-wood`) holds six of six pair homes against three and passes over 32 games, but without a measured gain: seats that lost everything 16 to 14, seats in debt 24 to 30, fewer residents on seed 18; archived by decision, code only on those branches ([lone home](lone-home.md#woodcutter-only)).
3. **Giant capital.** Rerun 9 Gigantes 1,200 minutes with the toolmaker cap (329 houses against the Settler's 712 before it). **Measured** ([giant capital](giant-capital.md)): 433 houses against 522, residents 8,414 against 8,605. The capital stops at about minute 840 because goods run short, not land, gold or materials; the rest of the gap is in the other cities. Fix not built: see Start here, step 2.
4. **Earlier supply colonies when rich** (42 colony plans refused as `not positive` while holding 26,000–46,000 gold). **Status 2026-12-24:** `p0mz0r/rich-colony` is merged (`57180cfe`). The refusal is only a log line; the colony waited for 20 t of wood the smelter burned. A home now adds a woodcutter for it (shared). Safe over 32 games, first crop colony 486 → 293 in pair 18/0, no gain for the Industrialist over the long games ([rich colony](rich-colony.md)). **Second step, 2026-12-25:** measured and archived on `p0mz0r/wood-hold`. While the colony waits, wood-burning workshops and house upgrades leave the wood alone. For all Improved computers it passes over 32 games without a gain in residents. Limited to the Industrialist it fails: its collapses rise from 5 to 10 of 16 seats ([wood hold](wood-hold.md)).

Open leads: the home switch leaves soldiers at the old home ([colony garrison](colony-garrison.md)); a single loss-making city cannot be defended by tactics; more seeds before any balance verdict.

**Benches from 2026-12-26:** seeds 17 to 20, 1,200 minutes, phases 0–1050, both arms, 64 games in about 45 minutes at 12 at once (`python -I measurements/bench/queue.py ROOT 17,18,19,20`). The base for the merged engine is `C:\tmp\base-main\runs` ([seats](../../measurements/bench/base-32c7a539.csv)). Runs made before the merge are on other maps and cannot be compared with it.

**Decisions in force** (see [decisions](decisions.md) and [growth scope](growth-scope.md)): one capital chosen by the land, grown near its maximum first; the capital's and the ore supplier's save-for-mine holds stay; ship-only start prefers land, ore as tie-break; ore mountains take quarries only if a quarry and an ore mine both fit; stone colony deferred.

Keep decisions in the [existing AI](../../engine/sim/src/ai/). Shared code answers whether a plan is affordable, reachable and supplied. Strategy chooses which feasible goal to pursue. Difficulty retains its current visibility, timing, force and expansion constraints. Classic AI, scripted seats and pirates keep their current paths. Preserve scenario objectives and fixed forces. No second simulation, planner hierarchy or new personality picker required.

**Sprawl reference.** Branch `p0mz0r/sprawling-ai` grows large islands much further (9 Gigantes save). Its parts are ported here one at a time, never merged as a whole: mine chains, districts and frontier markets in step 3, small tool runs as step 2b, the material budget and rolling district growth in step 4, and per-character growth scope in step 5. Its fire rebuild lives on `p0mz0r/fire-rebuild`. Its Aggressor fixes belong with the Aggressor work. Where the `p0mz0r/sprawling-aggressor` worktree has a newer version of a part, port that one. Sprawl's own runs count as mechanism evidence only.

## 0. Establish the baseline

- Record commit, tool build, game data and mods, seed or save hash, rules, level, seats, characters and phase. Use generated fixtures or local saves with recorded hashes. The interview saves are outside the repository. Never overwrite them.
- Capture the existing decision log with `O1602_AI_LOG=1` and per-player benchmark output. Trace one decision from observation through issued order to delivery or production. Add diagnostic fields only where an outcome cannot be reconstructed. Key events by player, island, city, good and simulation time. Logging must leave commands and random draws unchanged.
- Freeze paired cases before changing behavior. Include a healthy control, scarce opening, disconnected supply, cramped coast and giant island across the relevant experiments. Run each question separately within the [measurement limits](../ai-measurement.md).
- Define a supplied resident as an occupant of a house whose current class has all required goods and service coverage under active rules. Use actual fulfillment where available. If only city stock and building coverage are observable, report those separately and label the proxy. For density, fix the usable land denominator before either run. Report operating income excluding initial treasury and one-off receipts, alongside cash and outstanding commitments.
- Before porting sprawl parts, record a giant-island baseline on the 9 Gigantes save, including tick cost (at the branch point: 24.4 ms mean tick, 74% in the computer players). Sprawl's `reserve_goods` books construction use only once an order succeeds. That changes the goods ledger the measurement scripts read. Land it first and re-baseline, or measure it on its own.

## 1. Find the cause of food shortages

**First change:** reproduce the [three matched cases](audit.md#first-experiment) with existing decisions. Start shortly before stock falls. Hold consumer demand, cash, usable ship and known ports comparable. Trace `goods_short`, `processors_fed` and `more_food` in `ai_planner.cpp`, then `supply_need`, `home_supply_route` and fleet targets in `ai_logistics.cpp`.

| Condition | Expected first useful response | Follow-up |
|---|---|---|
| Supplier accumulates exportable food | Dispatch available relief or confirm sufficient inbound cargo | Fix recurring missed deliveries before buying production |
| No surplus, idle mills lack grain | Repair grain supply while seeking any available relief | Add capacity only for residual deficit |
| Flour exists beyond bakery collection reach | Check path and collection access | Restore access or place reachable processing |
| Adequate cargo already due before depletion | Keep existing delivery | Avoid duplicate pickup or construction |

Subtract local needs and committed pickups from exportable stock. Count inbound deliveries once and compare arrival with time to depletion. Treat uncertain arrivals as uncertain. Reassess after losses, cancellation or demand changes. Keep emergency relief available while diagnosing sustained deficits.

Add the smallest failing case to `test_ai_chains.cpp` or `test_ai.cpp` before editing the responsible decision. Repeat under both bread rules. Compare first action, first delivery, unmet demand over the next 60 game minutes, recovery time, extra upkeep and supplier shortages. Reject a fix that transfers hunger to another city. Extend to other goods only where the same decision applies.

## 2. Improve freight and port choices

[Implementation and benchmark results](food-and-freight.md#step-2-freight-decisions) cover direct routing, hold use, fleet estimates, competing cities and extra ports. The tested relay was slower and remains disabled. All four game sets pass after fixing how a second ware's need is judged. A general economic gain is still unproven.

1. In `ai_logistics.cpp`, compare `sail_seconds` with actual time by vessel and leg. The original estimate sampled the first owned ship and added 25% to straight-line distance. Test swapping ship order, loading the slower ship and sailing around a peninsula. Use assigned vessel, load and available navigation information when they improve estimates. Keep a bounded fallback before assignment.
2. Feed the corrected estimate into route choice and `supply_ships_wanted`. Preserve urgent food priority. Compare a direct trip, existing second pickup and reassignment of a free hold before adding a ship. Check cost and impact on the displaced route.
3. Test a relay only where an intermediate city has usable ports, storage and ships for both legs. Deduct its consumption, count transfer delay and limit throughput by the slower leg. Reserve each cargo once. Cancel or replan both legs after port or vessel loss. Start with direct service when evidence is insufficient. If coordination requires persistent orders, isolate their archive and reload tests before enabling relays.
4. Evaluate extra Kontors through `need_further_kontor` and `further_kontor_site`. Keep the existing two-extra limit until measured savings justify a separate change. Respect rules disabling extra Kontors.

Compare arrival error, delivered tonnes per ship-minute, longest gap, stockouts, upkeep and simulation cost under both hold settings. Direct service should survive on short routes. Defer relays if they cannot beat direct service after handling costs.

### 2b. Small tool runs

A city out of tools builds nothing. Sprawl sends a run of a few tonnes when no source spares a full run (`kEmergencyRun`, `tools_critical`, `min_run` in `supply_source`, `own_spare` and `partner_spare`). Both branches rewrote `supply_source`, `home_supply_route`, `partner_spare`, the counting of booked loads and fleet sizing. Rebuild the idea on this step's routing by assigned ship and its stock booking. Do not cherry-pick. A donor gives only stock it does not draw down, and one run already bringing tools suppresses a second. Test a city with no tools whose donors hold just over their reserve. Compare time to the next construction and the donor's own shortages.

## 3. Verify reach before optimizing land use

- **Correctness first.** Main lifted the 64-market limit of improved computers' cities (#946, merged here). Recheck the 63, 64 and 65 market or Kontor cases and the Grez scale (191 markets) against per-building pathfinding instead of fixing the shared bit. Remove the leftover 64-market check from ported sprawl code (`develop_mine`).
- **Mine chains.** Port sprawl's `develop_mine`, `rearm_mines` and `mineable` (`ai_sites.cpp`, `ai_planner.cpp`), which replace `deposit_access`, `reachable_deposit` and the `claim_land` path for Improved computers, together with the early mine check in `run_stage`. One search over all slopes beside a deposit, then markets and road towards the vein. A failed search waits until the city can pay for what it lacked. `SlotState.attempts` then holds a building id above 255 without a format change. Document that second meaning and test it on reload under the step 5 persistence rule. Test a deposit on own land, on free land several markets away and behind another city's land.
- **Housing.** Start from sprawl's districts: the `TownZone` extension, `choose_district`, house scores by present and future service coverage, central plots kept for public buildings, `chapel_site`, `service_swap` and the pioneer bonus in `search_public`. Then use `ai_sites.cpp` and `ai_landuse.cpp` to score rotations of the [service core and side-opening blocks](playbook.md#residential-growth) alongside these candidates. Check road access, current and future service coverage, fire safety, market territory and terrain. Keep individual placements for irregular coasts. Derive reservations from the current plan where possible and release invalid ones after damage.
- **Frontier markets.** Port sprawl's `expand_frontier`, `claim_by_path` with a local target, `frontier_markets` and the windowed `walk_ground`. A town claims open land with a market and road after a new building or once its sites run out, within a market ceiling scaled by cash and income. Derive its fixed distances and batch sizes from the rules or add them to the constants allowlist. Measure tick time separately for this and for the extra task steps per visit in `run_task`.
- **Production.** Compare feasible field area, processor walking distance, road access and cart contention. Keep field ground clear of other buildings (sprawl's `protect_fields`). Test a high-field site far from a mill against a smaller connected site. Use observed output and upkeep under both bread rules. Treat remembered farm ratios as hypotheses.

Require correct market identity in every fixture. Measure serviced residents per usable tile, unserved houses during upgrades, sustained harvest per tile, processor idle time, search cost and tick time on the 9 Gigantes save. Reject prettier layouts that reduce service or starve processors.

## 4. Recover and redevelop safely

1. Destroy the capital with a viable satellite remaining. Trace `choose_home` in `ai_core.cpp`, restructuring in `ai_strategy.cpp`, budgets in `ai_budget.cpp` and projections in `ai_projection.cpp`. Remove obsolete destination commitments, reconnect needs and restore taxable housing. If no viable home remains, evaluate a new affordable site. Test renewed advancement as well as home selection.
2. Remove and restore a luxury. Keep `chosen_tax` responsive to happiness. Test temporary imports, suspending dispensable upkeep and preserving recovery inputs. Restore paused capacity as demand and cash recover. Verify income, reserves and time to resume advancement in `test_ai_debt.cpp`, `test_ai_budget.cpp` and `test_ai_ascent.cpp`.
3. For redevelopment, identify a specific serviceable housing gain. Require replacement production, observed deliveries covering demand, destination stock covering the next replenishment gap and cash for rebuilding. Recheck immediately before demolition. Replace one section, verify supply and income, then reconsider. Interrupt shipping before and after the first removal. Stop further demolition, restore supply and allow local rebuilding if imports fail. Keep local industry when moving it brings no net gain.
4. Test optional second-region growth separately from disaster recovery. Require independently affordable supply and spare transport. Stop expansion if the original capital loses coverage or operating income turns negative. Test finite mines, exhausted gold and a healthy capital with no viable second site. Skipping expansion is valid.
5. **Material budget.** Port sprawl's building material forecast before rolling growth: `growth_materials`, `district_materials`, `tool_floor`, buying at full price when free tools no longer cover a house and an upgrade, selling only above the forecast, the `additional_smith` and `saving_for_smith` checks and the `keeps_upgrades` gates. Never lock house ascents or hold lower classes' services for a higher class's building. That collapsed into debt in the Aggressor runs.
6. **Rolling district growth.** Port sprawl's `develop_district` and `growth_batch`. Once a city has a substantial core, each visit plans food, timber, tools, services, processing and luxury crops, then the next batch of houses, independent of the stage orders. Sprawl runs this in every city past the threshold, which amounts to several housing regions. Apply item 4's stop rule to it: pause growth in a city when the capital loses coverage or operating income turns negative, not only while the batch is affordable. Which cities grow is a character choice (step 5).

## 5. Add Industrialist in controlled games

### Character identity and persistence

**Done.** Step 5 introduced ID 5 through `set_character`. [Step 7](step7.md) adds it to the fresh Improved draw. A seat with ID 5 needs AI state version 27 (`kStateWithIndustrialist`). Older versions holding ID 5 are refused. The [decisions plan](decisions.md) covers the remaining Settler decisions. The fourth bullet waits for those decisions.

- Append `character::kIndustrialist` as ID 5 in `ai_state.hpp`. Preserve 0–4. In the same change decouple the eligible draw in `ai_strategy.cpp` from `kCount`. Initially keep the current upper bound at Aggressor or Settler according to `Rules::aggressors`. Retain least-represented selection, ordering and random draw count. Exercise ID 5 via `ComputerPlayers::set_character` in fixtures.
- Update `ai_core.cpp` validation, public comments in `sim/ai.hpp`, diagnostic names in `tools/o1602-tool/savegames.cpp` and character assertions in `test_ai_arena.cpp`. The current test rejects 5. Accept 5 for eligible seats and reject 0 and 6 for explicit assignment. Test switching away from Aggressor clears its exclusive state. Keep the existing aggressor command's conversion semantics.
- Reuse the character byte in `ai_archive.hpp`. Follow the Aggressor precedent for a new minimum AI state version when ID 5 is present. Current maximum is 24. Allocate the next free version after integration. Check `state_version()` before lower-version early returns, including mixed games with raids. Reject ID 5 in older archive versions and unknown IDs. Preserve the minimum writer version for other states.
- Prefer recomputing decisions from observable state. If interrupted plans need memory, specify ownership, invalidation, default for old saves and versioned serialization in that change. Compare uninterrupted play with saves during a pickup, redevelopment and retaliation. Verify matching commands and state hashes after reload on the same build.

### Decisions at each strategy review

Use existing goals and stances in `ai_strategy.cpp`. Apply these priorities when choices compete. Immediate defense and food relief can interrupt long projects. Reuse normal budget, route and command checks for every order.

| Situation | Industrialist choice | Evidence of distinct behavior |
|---|---|---|
| Ship-only start | Rank known sites by contiguous housing space, accessible coast, stone and iron. Explore only while supplies permit | Chooses roomy ore coast over cramped fertile land when both are viable |
| First colony | Rank crop fertility, then delivery distance and space. Fund early timber satellite only if ship, tools and runway cover both towns | Reverses site preference for a crop supplier and defers the satellite on scarce starts |
| Unstable income or supplies | Protect recovery chains, restore deliveries, limit upgrades and delay discretionary expeditions | Recovers before retaliation or new settlement |
| Stable capital | Fill serviced lots, prepare suppliers and reclaim valuable industrial land in sections | Chooses sustained housing gain over an unrelated colony |
| Visible buyer with spare demand | Protect domestic reserves, test competitive offers using known bids and count realized net sales | Withdraws loss-making offers when demand disappears |
| Crowded capital | Compare redevelopment, safe shared settlement, independent second region and acquisition of essential land | Rejects permanently loss-making growth and preserves existing supply |
| Attack or blocked essential resource | Defend immediately, counterattack when solvent and supplied, seek peace once objective ends | Resumes trade and civilian transport after conflict |

**Growth scope.** Done for rolling districts, frontier markets and land-scaled housing orders. The Industrialist concentrates housing in its capital. After repeated house-site failures, one independently supplied satellite with spare transport can grow while capital coverage and operating income hold. Settler keeps rolling growth in every eligible city. Other characters keep their previous behavior. See [the gate, fixtures and paired results](growth-scope.md).

**Upgrade materials and capital tool chain.** Done. Improved computers budget wood and tools for eligible house upgrades at every tier ([upgrade budget](upgrade-budget.md)). The Industrialist secures its capital's own tools from forecast upgrade demand: toolsmith, smelter or ore mine, with a save-for-mine rule (material lock and district hold while the first mine waits for supplies). On 9 Gigantes the capital's mine produces from minute 25 instead of 109 and it ends with 43 merchant houses instead of 28; the empire ends with about 360 fewer residents and roughly 10% less income at 120 minutes. The rule stays by decision: an own ore mine is part of the Industrialist's self-sufficiency ([tool chain](tool-chain.md)).

Keep opening construction flexible. Test early food, cloth, tools and services against time to domestic tools, first positive operating income and failed starts. Use rule-derived costs and demand. Avoid fixed tax rates, exact fleet counts and layout quotas from the [interview](playbook.md).

Run matched choices at fixed difficulty with all five characters. Include a profitable export versus needed domestic stock, spare land versus capital redevelopment and a harmless trade partner versus an invader. Verify existing Trader treaty preference, Settler expansion, Conqueror military pressure and Aggressor surprise-war behavior still occur. Record the chosen action and reason. A personality label alone cannot pass this step.

## 6. Defense, retaliation and peace

Shared tactics results: [defense.md](defense.md).

- In `ai_military.cpp`, test a surprise landing with and without local reserves. Compare affordable towers, nearby ships and existing guards. Protect civilian supply and avoid stripping another threatened island.
- Use current war readiness in `ai_strategy.cpp`. For Industrialist, weigh observed attacks, trusted trading relationships and essential land. Defer elective war during recovery. Use existing relationship history where sufficient. Avoid permanent hostility from stale sightings.
- Compare small and large enemy yards. Concentrate available ships, repair damaged vessels and coordinate landings with support. Test reinforcement failure and withdrawal. After peace, release excess troops where permitted and return ships to freight. Respect fixed armies and hidden cargo.
- Extend `test_ai_military.cpp` and `test_ai_landing.cpp`. Measure civilian delivery gaps, damage before defense, ship losses, time to clear threat, postwar upkeep and renewed trade. Keep tactical improvements shared and initiation preferences character-specific.

## 7. Enable fresh games and verify release

**Implemented default.** Fresh Improved games include the Industrialist. Existing saves preserve the eligible pool, including saves made before any draw. See [step 7](step7.md) for the comparison and remaining release checks. A player-facing selector and all-identical setup remain separate UI and multiplayer decisions.

1. Follow the saved rule precedent in `engine/sim/include/o1602/sim/rules.hpp` and `engine/sim/src/save/world.cpp`. Persist Industrialist eligibility independently of Aggressor. Missing key means disabled. Set fresh-game eligibility only for Improved AI. Verify new-game setup, scenario rules, save round trips and multiplayer initialization agree before the first draw.
2. Enumerate eligible IDs in stable order. Test pools 1–3, 1–4, 1–3 plus 5, and 1–5. Verify balanced dealing, no reroll after reload, existing assigned seats preserved and deterministic tie breaking. Check legacy fixtures and classic golden hashes unchanged. Investigate every Improved golden change before updating expectations.
3. Compare three builds or configurations on matched inputs. Use baseline versus upgraded shared logic with legacy pools to isolate competence. Compare upgraded logic with and without fifth-character eligibility to measure the changed mix. Use fixed-seat fixtures for personality decisions because a changed draw can change every opponent.
4. Update [computer player documentation](../modding/computer-players.md), [save documentation](../formats/o1602-save.md) and this directory's index with shipped behavior, version requirements and linked results.

### Evidence required for each behavior change

Follow [the repository protocol](../ai-measurement.md). Run `tools/check_ai_constants.py`, `tools/check_ai_view.py`, affected unit cases, then the full applicable suite and platform golden checks. Route observations through `ai::View`. Preserve deterministic iteration and bounded work. Compare peak memory and tick cost on the same hardware.

| Stage | Required evidence |
|---|---|
| Mechanism | Two or three targeted games, at most 400 minutes each, one phase. Use identical pre-event saves for late effects. Confirm the expected decision and control. No significance claim |
| Metric | One phase per game, at most 400 minutes. Declare level, metric direction, event counts and harm checks before running. Add missing outcome extraction and a small parser test where needed |
| Final | Bundle passing changes with hashed mechanism reports. Run standard games for 600 minutes over at least four phases and long games for 1,200 minutes over at least eight. Include human-seat saves for human-facing war or trade changes |

Validate plans with `tools/measure/measure.py check`, inspect `jobs`, run the arms, then `collect` and `verdict`. Report missing events separately. Repeat uncovered cases. Use the protocol's two-standard-error rule, population harm check and collapse rate (ending below 70% of peak). Require no worse set or deciding metric. For visibility changes include level 2 with an identical level 3 control. Keep results by character as well as overall so one opponent's gain cannot conceal another's failure.

**Rollback.** If the bundle fails, isolate the failing change and repeat its paired cases. If only the new mix fails, disable fresh-game eligibility while keeping the reader and behavior for already assigned Industrialists. Retain pre-upgrade saves for older builds. Never silently remap ID 5. Shared fixes that pass independently can ship separately.
