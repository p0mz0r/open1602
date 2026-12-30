# A quarry for the tool chain

31 December 2026, `p0mz0r/econ-tools` from `85bdfdee`. Industrialist only. One replay shows the effect; four generated games never reach the case.

## Cause

The ore mine, smelter and toolsmith need 14 t of bricks. The quarry and stonemason that make them stand in the main stage's order. A city above a quarter of the rich threshold leaves that stage before it reads the order, and the next order (`kMain2Order`) names no quarry. `tools_first` counted the missing bricks but asked nobody to make them.

In the player's Gigantes game, Turquoise (seat 9) had rock in its land from about minute 50 and more than 80,000 gold. It got a quarry at minute 98 and its first own tools at 102.

## Rule

In `tools_first`, once the chain is unlocked and does not lead into debt, a growth capital without a stonemason whose store holds fewer bricks than the chain needs asks for:

1. a quarry, if a slope beside rock lies in its own land (`owns_rock_slope`) and the slot's search is not spent
2. a stonemason, once the quarry stands

The visit belongs to the rule only if that placed a task. Missing gold, tools or wood, a locked building and a spent search hold nothing, and the list goes on as before. The shared orders are unchanged, so other characters and the original's computers are too.

### Why it looks for rock first

The first version asked without looking. The quarry has one search until the hourly restart. In seed 19 the rule spent it at minute 70, before the ore mine's market brought rock into the town, and the quarry the list would have built at minute 94 came at 120. Residents at minute 240 fell from 760 to 626. With the check, that game is the same as the base again, and Turquoise builds 11 minutes earlier than with the first version.

## Evidence

The test "ai: the Industrialist's main city gets a stonemason when its tool chain lacks bricks" covers three stages, the stonemason after the quarry, and as controls: stonemason present, either search spent, no rock in town, too few tools for either building, too little gold, quarry or toolsmith locked, 14 t of bricks against 13 t, the four other characters and the original's computers. The four checks that expect an order fail without the rule; the one for rock fails with the first version.

### Replay

A copy of the recording at minute 45, played for 90 minutes on its own engine (`ceddda39`) with and without the rule. The player's seat stands still in both.

| Turquoise, minute of the first | Without | With |
|---|---:|---:|
| Quarry and stonemason | 95 | 50 |
| Bricks | 96 | 51 |
| Ore mine | 82 | 53 |
| Toolsmith | 82 | 57 |
| Own tools | 83 | 61 |
| Tools made by minute 90 | 14 t | 50 t |
| Tools bought by minute 90 | 8 t | 8 t |
| Residents of the capital at 90, 120, 135 | 204, 243, 313 | 225, 409, 537 |
| Residents of all its towns at 135 | 610 | 537 |
| Gold at 120, 135 | 36,948, 22,142 | 38,572, 724 |

One of the two Industrialists is affected. Magenta had both buildings before minute 45. Without the rule Turquoise founded a second town, with it none, so it ends with fewer residents overall. From minute 120 its gold went into plantations and tobacco workshops. No food shortage was reported in either run. After minute 50 the games drift apart for every seat, so later differences of one run prove little.

### Games

Seeds 3, 17, 18 and 19, phase 0, 240 minutes, five players, one Industrialist in the same seat of both arms. The rule never applies, and the final states are identical, so there is one row a game.

| Seed (seat) | Own tools within 10 min before | Tools bought | Residents at 120 | at 240 | Food shortages | Collapse |
|---|---:|---:|---:|---:|---:|---|
| 3 (0) | 90 | 149 t | 177 | 532 | 0 | no |
| 17 (0) | 120 | 196 t | 192 | 613 | 0 | no |
| 18 (7) | 70 | 153 t | 293 | 755 | 0 | no |
| 19 (7) | 90 | 159 t | 184 | 760 | 0 | no |

These towns are too poor to skip the main stage's order, or have no rock in their land while they lack the bricks. Food shortages are those in the periodic city reports of the log.

## Open

- The benefit rests on one replay of one opening. Rich starts on giant islands are the case to measure.
- `owns_rock_slope` scans the island's map at each visit while the case lasts and no rock is found. It showed no cost: the four games' mean tick did not change, and 15 minutes of the giant-island replay took 49 s against 48 s.
- A city whose rock lies just outside its land still waits for a market to bring it in.
