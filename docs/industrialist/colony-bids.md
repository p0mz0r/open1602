# Own goods before the free trader

30 and 31 December 2026, `p0mz0r/econ-colonies` from `85bdfdee`. The Industrialist only. Unit tested, with one simulated town and four paired games. It cuts the goods bought for residents. No gain in gold has been shown.

## Cause

In the user's Gigantes game, player 9's town Offenpach bought 126 t of tobacco goods at 75 and 112 t of alcohol at 60 between minutes 405 and 445. Its colony Zaustaden held about 199 t of each good, 53 seconds away, and sold 110 t and 70 t of them at 50 and 40. The town and the colony followed different limits:

- The town's bid (`buy_settings`) asks for ten minutes of what the next rise will use, 82 to 132 t there.
- Own runs (`home_supply_route`) stop at `supply_buffer`, about 47 t there.

Between the two limits the bid stood open and no ship sailed, so the free trader filled the gap. Of 25 bids seen, 24 were open while the colony held at least 60 t, and 19 while the town was above the level where its own runs stop.

## Rule

A bid for alcohol, tobacco goods, spices, cocoa or clothes is left out while own freight covers the town (`Engine::own_freight_covers`). The check sits in `want`, which every buying rule of `buy_settings` goes through: the goods the residents lack, the goods for 170 settlers and for the higher classes, and the goods that hold a rise. One of these must hold:

- **A run is on its way.** It carries or loads at least 10 t of the good, and the stock lasts until it arrives.
- **A ship can be sent.** An own city has a full run of 10 t to spare after its reserve and other runs' bookings, both ports are safe for the ship, and the stock lasts until the ship is back. A ship busy elsewhere counts only while the stock is above the level where own runs stop.

The bid stays open or opens again when:

- the stock would run out before the ship arrives;
- no ship can go, or a port is unsafe;
- the colony is at its reserve;
- no run would be sent for the good;
- own runs stop below five minutes of the next rise's use, which the rise asks for (`ascent_ready`);
- the stock stayed below what the runs fill up to for a quarter of an hour, so a town never waits longer than that for a ship that does not come.

Tools, building materials, food, cloth, ore and jewellery are bid for as before, and so is everything for the other characters.

## Tests

Five tests in `tests/unit/test_ai.cpp` named `ai: an Industrialist's town ...`. All five failed on `85bdfdee`. The checks that a bid must stay open (low stock, colony at its reserve, no ship, unsafe port, other characters, another player's goods) passed there and still do.

The last test plays Offenpach's case for 40 minutes: 7 t of tobacco goods and 8 t of alcohol used a minute, 199 t of each in the colony, two ships, and a free trader that fills every open bid each fourth minute. The distances are the test map's, not Offenpach's.

| | Bought | Least in store |
|---|---|---|
| `85bdfdee` | 578 t | 36 t |
| Now | 0 t | 34 t |

## Paired games

Seeds 3, 17, 18 and 19, phase 0, five players, one Industrialist in the same seat, 300 minutes, one game at a time. Goods are the five above, for the whole game.

| Seed | Bought, t | Own freight, t | Share of demand supplied | Residents at 300 | Mean gold | Gold at 300 |
|---|---|---|---|---|---|---|
| 3 | 135 → 141 | 592 → 1,235 | 44 → 56 % | 712 → 875 | 1,293 → 1,242 | 3,999 → 2,904 |
| 17 | 263 → 162 | 702 → 818 | 40 → 30 % | 634 → 812 | 1,748 → 1,734 | 4,172 → 5,911 |
| 18 | 237 → 180 | 440 → 400 | 34 → 25 % | 769 → 748 | 2,307 → 1,805 | 5,870 → 882 |
| 19 | 350 → 227 | 853 → 1,075 | 44 → 54 % | 802 → 900 | 1,851 → 1,618 | 7,896 → 3,147 |
| Sum | 985 → 710 | 2,587 → 3,528 | 40 → 37 % | 2,917 → 3,335 | | 21,937 → 12,844 |

- All purchases together, with materials, went from 251,450 to 236,520 gold.
- The residents got the same amount of goods (3,824 and 3,820 t) but asked for more (9,485 and 10,279 t), so the gap grew from 5,661 to 6,459 t.
- A build that only adds log lines gave the same saves. In it a bid was held back for 2 hours 17 minutes in all, in 85 spells over the four games. The town ran out of the good within 15 minutes of none of them.
- Each pair grows apart after its first difference, and four pairs are few. The lower gold and the larger gap on seeds 17 and 18 cannot be put down to the rule, and the higher number of residents cannot be credited to it.

An earlier version counted any run under way. On seed 17 the colony sent 3 to 4 t at a time, the bid stayed shut and the alcohol ran out five minutes later, hence the 10 t.

## Open

- The games did not reach Offenpach's size: their towns used up to about 4 t a minute, and most of the time the colonies made too little. Only the simulated town covers that case, and the user's save was not played on.
- When a held bid opens again at a Kontor whose buying places are all taken, it takes one refresh longer, because the ware it replaces is switched off after it. That order is older than this change.
- The colony's sales at a low price, the output that `crop_capacity` holds back, brick transfers and higher targets for own freight are not part of this change.
