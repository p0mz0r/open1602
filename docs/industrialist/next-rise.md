# Supply for the next rise, and recovery

28 December 2026, from `43b41e2b`. Improved Industrialist only. The player's rules are in [human games](human-games.md) (food ran out unseen while 28 houses rose) and the [playbook](playbook.md). **The triggers are unit tested. Four paired games show the mechanism, not a gain.** The corrections marked (R) came after those games, from a review of `1054a003`; no game has run with them.

## What was there and what changed

| Behaviour | Before | Now | Tests (`test_ai.cpp` unless named) |
|---|---|---|---|
| Forecast | `demand_ahead`: half of each class rises, with the same number of people; food did not count | `rise_use`: the risen houses fill up too, so food and goods of the new people count. The class above the top one counts once a house has the services for it | "pauses its rise", "holds the next class back" |
| Pause | `supply_hold`: only imported goods that people already go short of | Also before a shortage: production plus reliable imports miss the forecast, and the stock, not growing, covers the gap for less than 15 minutes (at most a quarter of the Kontor). Food always counts, goods only if the class is not content without them at the normal tax | same |
| Resume | After a quarter without shortage | Covered; or that stock while it grows; or twice that stock | same |
| Imports | Any delivery in the quarter | The lower of the averages of the last 30 and 60 minutes (`reliable_imports`) | "counts on imports only while they are reliable" |
| Home production | Food for present use | Also for the next rise, while gold is not negative and lasts an hour (R: before, only with an income, so a pause could hold the houses that would pay it) (`rise_food_behind`); the capital's district forecast uses `rise_use` | "makes food for its next rise", "a food pause orders farms" |
| Purchases, reserve | By present use; reserve 15 minutes of `demand_ahead` | Both by the next rise; purchases only while gold lasts an hour | "plans, buys and keeps" (the reserve through `planned_use`) |
| Supply of a pause (R) | Bids and ships stopped at their own targets, below the stock that ends the pause | Both fill the city up to that stock (`pause_stock`, at most half the Kontor) with what holds the rise, while gold lasts an hour. Such a run comes after everything that runs out within ten minutes; donors keep their reserves | "buys what holds its rise", "supply runs fill" |
| Distress | Bricks and tools ran on until 1,000 gold of debt | At 10 t they and their raw materials stop once gold lasts less than an hour, on again below 4 t; not what sold in the last hour, nor (R) what the same city bids for | "whose gold runs out", "near debt makes the tools" |
| Lost capital | A new home at the hourly new start | At once, by `choose_home` | "lost its capital" |
| Only colonies left | They never built houses | The home colony, with 600 tiles or more, takes settlers. While nobody lives elsewhere it is not given up for growing slowly (R): after 20 minutes it was torn down with its farms and stores. A first town and a bare Kontor still are | "left with colonies alone", "never gives up the last colony" |
| War after a loss | Allowed at any stage of the new home | Not before the home is at the main stage | same, and `test_ai_landing.cpp`, "below the hardest level" |
| Taxes, prices | Highest rate that keeps a class content; offers at half, bids at three quarters of the base price | Unchanged | existing |

No pause: before the citizens (the first workshops wait for those rises), in the first 15 minutes of a city's ledger, and for a good that nothing made or brought for an hour. The other characters and Classic are unchanged.

## Games

`o1602-tool bench --players 5 --minutes 600 --period 30 --level 2 --ai open1602 --per-player --industrialists 1`, one game each, two at a time.

| Seed / phase | Residents at 600, base / now | Gold at 600, base / now |
|---|---|---|
| 17 / 0 | 1,715 / 1,841 | 35,691 / 95,428 |
| 17 / 300 | 1,050 / 886 | 103,077 / 83,115 |
| 19 / 0 | 742 / 796 | 6,265 / 101,697 |
| 19 / 300 | 933 / 999 | 2,415 / 35,057 |
| Mean | 1,110 / 1,130 | |

* With `--industrialists 0`, phase 0 of both seeds ends in the same save as the base, byte for byte.
* Three earlier versions were worse, and the rules above come from them. Tobacco alone held a content capital at 50 merchants for five hours. 49 t of cocoa, which nobody used yet, held one for two hours. The same games were used to correct the rule and to compare it, so the table is no independent test.

## Open

* No large bench: collapses and residents against the bar of 9 of 64 are not measured. Seed 20 was not used.
* The older `supply_hold` still held seed 19, phase 0 for 260 of 600 minutes at about 770 residents. The base stands at the same size.
* No game showed a lost capital or a last colony; both are tested in fixtures only.
* A pause orders food farms, bids and runs, but no farm or workshop for another good. The existing luxury and colony rules do that.
* A good that holds the rise takes its turn for the Kontor's few buying places after food and building materials, and its run needs a source with goods to spare. A pause without either lasts.
* Near debt the pause gets the usual supply only. The older `supply_hold` (people already go short) has no such target either.
* Below 1,000 gold of debt (`kLeanMoney`) makers still stop at 10 t while the city bids for more, as every improved computer's do.
* Offers just below the usual buying price are not tried.
