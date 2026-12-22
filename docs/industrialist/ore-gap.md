# Does a missing mine or quarry prompt a second city?

**No dedicated resource founding in 180 minutes.** On two revealed maps, all four Industrialist starts without ore founded a second city in minutes 34–60. Three were for crops and one dropped its spice requirement. All four second islands happened to offer both resources. Only A1 brought ore home, in minute 148, from a tobacco settlement founded 99 minutes earlier. Both gold-only starts received bricks from a second city, 76 and 45 minutes after the first home quarry request. These are individual runs, not rates across maps.

## What happened

A removes ore, B also makes every rock a gold mountain, C keeps both resources. The digit is the seed. Minutes are 1-based intervals after the matched start save. Home always means the original city, even when the AI chooses a different growth capital. A dash means no event through minute 180. Q is quarry placement, M iron mine placement. Deliveries are first matched unload minute and total tons from that city to the original home, excluding goods still at sea.

| Arm | Home island, Q / M | New island, minute and reason | New Q / M | Bricks home | Ore home | End people / gold / cities |
|---|---|---|---|---|---|---|
| A1 | 16, – / – | 14 at 49, tobacco | 64 / 134 | 150, 24 t | 148, 45 t | 437 / 1,051 / 2 |
| B1 | 16, – / – | 9 at 60, unrestricted after spice plan | 67 / – | 94, 39 t | – | 324 / 1,271 / 2 |
| C1 | 16, – / 71 | 14 at 49, tobacco | 65 / 146 | 145, 32 t | 158, 30 t | 366 / 553 / 2 |
| A3 | 9, 20 / – | 15 at 35, sugar | 53 / 146 | – | – | 420 / 1,658 / 2 |
| B3 | 9, – / – | 15 at 34, sugar | 50 / – | 65, 28 t | – | 300 / 1,132 / 3 |
| B3 | same | 11 at 90, cotton | 90 / 176 | – | – | same |
| C3 | 9, 20 / 115 | 15 at 36, sugar | 51 / 169 | – | – | 336 / 824 / 2 |

The founding decision and plan agree except B1 (plan 47, actual 0, the fallback in ai_settle.cpp:265–272). No ore plan appeared. A1 and C1 had home rock but failed placement at minute 32. Seed 3 demonstrates the usable-rock contrast. The new cities made bricks, which travel after the stonemason processes stone. In B3 island 15 also sent 20 t of bricks to island 11. A3's island 15 mined 46 t and made 33 t of tools locally. B3's island 11 mined 5 t. Neither exported ore. C3 sent 75 t of ore **out** from home to island 15. C1 exhausted its home vein at 132, C3 at 174.

## Need and supply at home

All six first wanted both tools and bricks in minute 1 (below the planner's stock target). No original home entered the Industrialist district shortfall branch at ai_planner.cpp:2821–2827. Stock targets alone are a poor proxy for a blocked upgrade. The table separates first explicit ore bid / mine request / smelter request from the first otherwise eligible ascent short of tools. No home ascent lacked bricks. The first quarry and stonemason requests coincided.

| Arm | Ore bid / mine / smelter | First tools block | First Q request | Tools made / bought / unloaded, t | Bricks made / bought / unloaded, t | Blocked minutes any (wood / tools / bricks) | Saving minutes |
|---|---|---|---|---|---|---|---|
| A1 | – / – / 148 | 148 | 18 | 47 / 97 / 17 | 0 / 54 / 33 | 31 (22 / 10 / 0) | 0 |
| B1 | 56 / – / – | – | 18 | 0 / 106 / 17 | 0 / 11 / 48 | 15 (15 / 0 / 0) | 0 |
| C1 | – / 42 / 76 | – | 18 | 89 / 86 / 17 | 0 / 49 / 46 | 17 (17 / 0 / 0) | 18 |
| A3 | – / – / – | – | 20 | 0 / 95 / 17 | 471 / 0 / 0 | 14 (14 / 0 / 0) | 0 |
| B3 | – / – / – | – | 20 | 0 / 68 / 17 | 0 / 19 / 28 | 13 (13 / 0 / 0) | 0 |
| C3 | – / 68 / – | 117 | 20 | 0 / 98 / 17 | 312 / 0 / 0 | 26 (13 / 13 / 0) | 22 |

Bought counts deliveries at the Kontor. Unloaded counts all own-ship receipts, including external sourcing and cargo returned, so only matched city loads count as intercity supply above. No home bought ore or iron. B1's ore bid preceded its founding by four minutes but brought no ore. B1 and B3 ended 61 and 64 minute samples with zero available bricks. At island 15 in A3, brick shortages did block Citizen ascents in 11 minutes starting at 162. Only A3 showed Citizens in the player samples, first at 167.

Saving holds building materials and delays development, with no special cash reserve. Home never saved for a nonexistent vein. C1 first saved at 50, C3 at 90. Island 15 also triggered saving in A3, B3 and C3 (20, 39 and 11 minutes). That city could become the growth capital under ai_planner.cpp:2618–2647.

## Why and smallest likely change

Paths refer to engine/sim/src/ai at 4f4e8d39. The ore goal is budget-gated. Outside a military goal, without a mine it requires Citizens and no qualifying ore anywhere among owned cities. With a mine it checks remaining finite veins below 80 t (ai_settle.cpp:34,1708–1722,2144–2199). A crop city can therefore satisfy the availability test before a single ton moves. The district tool chain selects a local building (ai_planner.cpp:2439–2442,2821–2831). The mine request rejects a missing vein before the unaffordable-mine wait (3022–3032, ai_sites.cpp:2892–2911), which explains the zero home saving in A/B (ai_planner.cpp:532–537,2610–2616). Local quarry searches exclude gold and protect the ore face (ai_sites.cpp:2040–2052,3421–3428,3501–3505). Stone has no corresponding colony candidate or chain (ai_settle.cpp:1748–1818,1826–1853).

For a first test, let an unmet tool-chain need with no home vein request the existing ore goal before Citizens, retaining the budget check. For persistent brick demand with no usable home slope, add a quarry-and-mason candidate filtered by quarry_slope. Prefer developing and shipping from a suitable owned city before founding another. These maps already acquired suitable islands, so an earlier founding trigger alone would not ensure delivery. No behavior changes here.

## Reproduction and observations

Release warnings-as-errors build, original data, improved computers, seat 1, one run per arm. Use the same first-city checkpoint for all variants to hold the ship search fixed. This tests response after founding, not first-site choice. In PowerShell, with the tool on PATH, repeat for seeds 1 and 3 under separate filenames.

~~~powershell
$env:O1602_AI_LOG='1'
$S=1
$M=5 # use 2 for seed 3
o1602-tool bench --players 4 --seed $S --minutes 1 --ai-phase 1300 --reveal-resources --out w.o1602
o1602-tool aggressor w.o1602 i.o1602 --player 1
o1602-tool bench i.o1602 --minutes $M --out h.o1602
foreach ($arm in 'A','B','C') {
    o1602-tool aggressor h.o1602 "$arm.o1602" --player 1
    o1602-tool bench "$arm.o1602" --minutes 180 --period 1 --per-player --out "end$arm.o1602" 2> "$arm.log"
}
~~~

Both aggressor calls used a local preparation-only copy of savegames.cpp with character 5 in place of 4. The first call changed only seat 1. The first whole minute with its Kontor ended at world minute 6 (founded at 333 s) or 3 (134 s). The second call reserialized each checkpoint without ticking. Before write_game, for seat 1's city only, A/B erased header deposits with ware 2 (80 t at 22,14 or 17,26). B appended a default Deposit with ware 3 and amount 3200 (100 t) for each top-layer rock origin (kind 15, IslandMap::origin_of) without gold, in row order. Seed 1 added (22,11), (22,14), (28,14), (54,16), (18,18). Seed 3 added (5,7), (17,26) and retained gold at (21,25). C left deposits untouched. Readback checked the edits. Extra gold is a possible confound. At first founding, free_deposit and quarry_slope both passed on seed 1 islands 9 and 14 and seed 3 islands 11 and 15, all reached in the runs.

Temporary observers recorded each closed minute's ledger totals divided by 32 and available stock, planner want insertions, need calls above existing counts, need_iron_mine requests, saving_for_mine true and district shortfalls. At engine/sim/src/houses.cpp:412–417, count a minute once per missing ware if rises would pass with materials available and the lock off, excluding locked attempts. The union counts overlap once. These are observed attempt minutes, not elapsed time lost. The observers and preparation edits were removed. All six logged replays with the unmodified tool matched their observed endpoint saves byte for byte.

[Events](../../measurements/industrialist-ore-gap/events.csv) use bid and fail plus ware ID (2 ore, 10 iron, 22 tools, 23 wood, 24 bricks), need plus slot (6 quarry, 7 mason, 23 smelter), S for saving and lockedFail for shortages while locked. [Flows](../../measurements/industrialist-ore-gap/flows.csv) include first minutes and end stocks. [Build log extracts](../../measurements/industrialist-ore-gap/builds.csv) retain world seconds alongside elapsed minutes. [Run hashes and endpoints](../../measurements/industrialist-ore-gap/runs.csv).
