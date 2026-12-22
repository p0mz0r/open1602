# An ore colony before Citizens

On the seed 1 layout with a large vein on island 17, the Industrialist chose ore instead of tobacco. Both colonies were founded in minute 49. The ore colony opened its mine in minute 66 and sent 25 t home in minute 92. Home bought 35 t fewer tools and had 20 fewer minutes with an ascent blocked on tools. The player ended with 66 fewer people and 220 more gold. One run per layout and revision shows how the rule can work. The other layouts show why an ore goal alone does not guarantee delivery.

## Decision

In `122032ae`, `capital_needing_ore` (engine/sim/src/ai/ai_planner.cpp:2634) shares the [owned supplier](ore-supply.md) trigger. Only an Improved Industrialist qualifies. Its growth capital buys tools, has no mineable vein and needs the mine next in `tool_link`. No owned city has an iron mine. If no owned city has a mineable vein either, `needs_ore_colony` (2652) asks for ore through `goal_crop` (ai_settle.cpp:2150) before Citizens. An owned vein still goes to `ore_supplier` (ai_planner.cpp:2657).

The colony competes in the usual ranking and search. At negative operating income the plan treats this ore like a current crop shortage (ai_settle.cpp:2032-2036). Both the goal budget and the candidate's `Budget::refusal` still apply. An ore colony for a mine running low still waits at negative income. Classic, other characters and saved AI state 27 are unchanged.

## Matched runs

Minutes start at 1 after the checkpoint. Home means the original city throughout, island 16 on seed 1 and 9 on seed 3. The founding column uses the AI log's `decision found` candidate. Ore is the first own-ship receipt and total unloaded at home. Purchases are home Kontor receipts. Blocked counts distinct minutes with an otherwise eligible home ascent short of tools while unlocked. A dash means no event through minute 180.

| Layout | Code | Founded at minute / island / reason | Mine | Ore home minute / t | Tools bought t | Blocked | End people / gold / cities |
|---|---|---|---|---|---|---|---|
| e1 | base | 49 / 14 / tobacco | - | - / 0 | 114 | 20 | 438 / 1054 / 2 |
| e1 | new | 49 / 17 / ore | 66 | 92 / 25 | 79 | 0 | 372 / 1274 / 2 |
| 1 | base | 49 / 14 / tobacco | - | - / 0 | 114 | 20 | 438 / 1054 / 2 |
| 1 | new | 49 / 13 / ore | - | - / 0 | 87 | 0 | 324 / 468 / 2 |
| 3 | both | 35 / 15 / sugar | - | - / 0 | 101 | 0 | 434 / 1593 / 2 |
| b1 | base | 49 / 14 / tobacco | - | - / 0 | 114 | 20 | 438 / 1054 / 2 |
| b1 | new | 50 / 9 / unrestricted | - | - / 0 | 90 | 0 | 304 / 928 / 2 |
| c1 | base | 49 / 14 / tobacco | - | - / 0 | 134 | 59 | 533 / 1376 / 2 |
| c1 | new | 49 / 13 / ore | 121 | - / 0 | 77 | 0 | 562 / 1059 / 2 |

On e1 the plan changed to crop 2 at 3072 world seconds (minute 46). The log shows `decision found` with `cand 2 city 17/0` at 3270 s and the supplier trace selected 17 for 16 at 3282 s. The mine and its market were unaffordable at 3606 s. The supplier held materials in nine distinct minutes before `mine 22401 at 46,33` at 4281 s. The mine produced 121 t. The ship took ore as its second ware (supply decision 5611 s, ware 2 amount 800). The minute 92 ledgers match 800 units out of 17 and into 16, or 25 t.

The other seed 1 plans also switched to ore in minute 46. On 1 and c1, island 13 became the growth capital once populated. The two cities were within one district of each other and the lower island ID wins (`growth_capital`). No supplier was selected. In 1 the mine still lacked materials. In c1 the colony mined 89 t locally. In b1 the search dropped the ore requirement (`cand 0`) before founding. On seed 3 sugar won and both endpoint saves were byte-identical.

## Reproduction

Use the [ore-gap checkpoints and observers](ore-gap.md) A1 and A3. The home veins are already gone. In a local preparation copy of the tool, keep seat 1 as character 5 and reserialize without ticking. Erase deposits of ware 2 on island 14 for layout 1 and on 15 and 11 for layout 3. Other islands retain ore. For b1 also erase it on island 13 of layout 1. For e1 start from b1 and change the vein at (47,33) on 17 from kind 1, amount 2560 to kind 0, amount 7680. This tests a large vein where the original home can remain the growth capital. The separate c1 cash sensitivity adds 15000 gold to seat 1 on layout 1. No preparation or observer edits are committed.

Run serially with original data, Improved computers, Release warnings as errors, base `06e4d6a6` and new `122032ae`.

~~~powershell
$env:O1602_AI_LOG='1'
o1602-tool bench start.o1602 --minutes 180 --period 1 --per-player --out end.o1602 2> run.log
~~~

[Summary and save hashes](../../measurements/industrialist-ore-colony/summary.csv). The temporary supplier trace logged the selected city and capital in `ore_supplier` and the hold in the supplier branch of `run_stage` on 1, c1 and e1. The trace replays on 1 and c1 matched the ledger-only endpoints. The e1 trace matched the clean branch endpoint.

The existing tests `ai: an Industrialist capital without a vein gets its iron mine from an own city with one` and `ai colony plan: an industrialist at a negative net plans only a colony for a shortage it has` both failed on base with the added checks. They cover the pre-Citizens goal, owned vein, Settler, exhausted cash and the negative-income exception alongside a discretionary colony.
