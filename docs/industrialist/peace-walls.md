# Walls at peace from the budget

30 December 2026, `p0mz0r/econ-wall-fix` from `85bdfdee`. **Affects every improved character** (Trader, Conqueror, Settler, Industrialist, Aggressor). The original's computers and the pirates are unchanged. Verified on synthetic towns and on the saves of one recorded game. No games were run.

## Cause

From the citizens' level on, a computer walls its towns at peace. `wall_item` asked only for more than 4,000 gold and more than 40 t of bricks. In the user's Gigantes game, player 11 (Magenta) built 73 walls after its budget had begun to refuse, and 56 more at minutes 240 to 245, when one large sale lifted it out of debt for a few minutes. Walls caused neither collapse in that game: all defence was under 5% of the gold lost.

## Rule

At peace an improved computer also needs its budget's consent (`peace_walls_affordable`):

- **Income:** the lower of the budget's income and taxes less running costs and army. Sales do not count, purchases do.
- **Reserves:** the gold of a founding planned or under way, and of the first small shipyard while it saves for one.
- **Cost:** the five walls or gates one sweep may order, at the dearer price of the two. They are paid together after the last check.

The budget does not apply (`under_threat`) during a war with a human or another computer still playing, for 30 seconds after an attack on the town being visited, or while enemy soldiers stand in one of its towns. The pirates' war alone does not count: they are at war with everyone who does not pay.

The wartime rule (16 t of bricks), raid towers and market towers are untouched. The peacetime conditions of 4,000 gold and 40 t of bricks remain. Gates a computer would add at peace follow the same rule as walls.

## Evidence

Four tests named `ai walls:` in `tests/unit/test_ai.cpp`. The first three fail on `85bdfdee`; the fourth is the control for the original's computers and the pirates.

The saves were loaded read-only, and `wall_item` was asked about every tile of player 11's and player 9's towns. No tick was run.

| Minute | Player | Gold | Income without sales | Sites before | Sites now |
|---:|---:|---:|---:|---:|---:|
| 100 | 11 | 53,861 | -780 | 169 | 169 |
| 105 | 11 | 45,331 | -881 | 116 | 116 |
| 110 | 11 | 32,332 | -1,091 | 140 | 0 |
| 115 | 11 | 24,041 | -1,293 | 107 | 0 |
| 120 | 11 | 13,108 | -1,484 | 106 | 0 |
| 380 | 9 | 7,447 | 897 | 46 | 0 |

At the nine snapshots of player 9 from minute 375 on where its budget allowed walls, the number of sites is unchanged.

## Limits

- **The walls of minute 240 are only partly prevented.** No save shows the moment of the sale, so it was replayed on the save of minute 240 by setting the gold, the trade figures and 60 t of bricks. With 4,500 gold no wall is built. With 12,500 the budget still allows them, because the income of that minute was only -284 with most producers switched off: from about 10,000 gold on, 30 minutes of it are covered. Five minutes later the income was -1,524 and walls are refused at both amounts.
- A computer whose taxes do not cover its costs but whose steady exports do builds walls only from its gold in hand.
- Bricks are not priced. Only the gold cost of the walls counts.
- Walls that stand are not removed.
- The effect on a whole game is not measured. The recorded walls the rule might have prevented cost about 2,900 gold and 324 t of bricks, which would not have saved either player.
