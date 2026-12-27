# The 13 collapses left after the raid towers (27 December 2026)

The 64 games of the [raid towers](raid-towers.md) leave 13 collapsed Industrialists. All 13 were run again with the log, for the full 1,200 minutes.

**Result:** eight run out of goods and gold by themselves, four are lost to landings, one is emptied by payments to the pirates.
Once a city shrinks, its running costs stay, so the debt never ends (ten of the 13 end between -9,000 and -304,000 gold).

| Game (seed / phase) | Residents, peak to end | What starts it |
|---|---|---|
| 17 / 150, 17 / 750, 18 / 300, 20 / 225, 20 / 375 | 573-773 to 36-260 | own economy; no landing on a populated city before the fall |
| 18 / 0 | 530 to 49 | own economy from minute 430; a landing at 486 finishes it |
| 19 / 525 | 743 to 260 | own economy: cloth, alcohol and tobacco goods short from minute 760; it then disbands its army of 38 |
| 20 / 525 | 927 to 615 | own economy with 10,000 gold in hand: tobacco goods and alcohol missing, then cloth. No debt |
| 17 / 525 | 1,163 to 155 | war: eight landings between minutes 962 and 1,086 |
| 18 / 150 | 214 to 0 | raid at minute 250; gold at -233, so no raid tower |
| 19 / 300 | 1,097 to 106 | five landings of four between minutes 504 and 644, no defender |
| 19 / 900 | 581 to 186 | eleven landings between minutes 688 and 781 |
| 17 / 600 | 1,241 to 517 | 51,000 gold gone within 80 seconds at minute 743, to the pirates; from 780 on it cannot buy spices and cocoa |

## How the own economy tips over

1. The capital has 450 to 600 residents. It pays about as much for its buildings as it takes in taxes (467 residents: 1,101 taxes, 1,144 costs) and
   lives on sales at its Kontor. Gold stands at about 1,000 for hours.
2. It buys one to three of the goods its citizens want (spices, alcohol, tobacco goods).
3. Often one-off spending, buildings included, takes it below zero: about 3,000 gold in ten minutes at 17 / 150 and 20 / 375, 4,000 at 20 / 225.
   At 17 / 750 it is the running loss alone.
4. Below zero gold it buys nothing. The goods run out, citizens leave, taxes halve within 30 to 60 minutes.
5. The costs stay. At 17 / 150 28 residents pay 55 gold a minute against 694.

## Why the costs stay

`Engine::needed_wares` answers yes or no per good. While 28 people want cloth or alcohol, every farm and workshop built for 470 counts
as needed. `may_shed` also never tears down a farm with fields. The dying capital of 17 / 150 still has seven tobacco farms, six
farms for alcohol, four tobacco workshops and eight markets. The [surplus shutdown](surplus-shutdown.md) switched such producers off
in debt and did not lower the collapses, so this explains why no city recovers, not why it falls.

## Payments to the pirates

`Engine::buy_pirate_peace` runs every six seconds. It pays whenever the price is above 1,000 and about 9,000 gold remain. It does not
ask whether there is peace already or whether it has just paid. A second payment only renews the first one's effect (`Diplomacy::add_event`).

| 13 games, 65 seats, 1,200 minutes | |
|---|---|
| Seats that paid | 55 |
| Payments | 2,408 |
| Gold paid | 4,100,085, about 75,000 per paying seat |
| Payments while already at peace | 1,275 (53 %) |
| Gold paid within ten seconds of the last payment | 754,765 |
| Most by one seat | 514,400 (17 / 600, Aggressor); Industrialist 328,800 (20 / 525) |

This concerns every character, upstream too. Most of the 13 collapsed Industrialists are too poor to pay; for them it is no cause.

## Proposed, in this order

1. Improved computers pay the pirates only without peace, and not again while the last payment still counts. Small, and a plain fault.
2. Below a reserve for the goods it has to buy, a computer puts up nothing but what makes those goods or defends the city.
3. In debt, count how much of a good is needed, not whether, and let farms go too.

Not proven yet: each needs its own bench. The bar is 13 of 64.

Runs: `C:\tmp\coll13` (logged), `C:\tmp\pir13` (with a log line for the payments; all 13 end saves are identical to the first).
The games were picked because they collapsed, so their shares do not describe games in general.
