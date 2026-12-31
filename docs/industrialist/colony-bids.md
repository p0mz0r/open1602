# Own goods before the free trader

30 and 31 December 2026, `p0mz0r/econ-colonies` from `85bdfdee`. The Industrialist only. Unit tested, replayed on the user's save and played in four paired games. On the save it halves what the town in question buys of the goods its colony makes. In fresh games the effect is small, and a gain in gold is not shown there.

The [partial delivery and ship eligibility fixes](#a-small-load-and-damaged-ships) came after the replay and paired games. Those measurements have not been repeated.

## Cause

In the user's Gigantes game, player 9's town Offenpach bought 126 t of tobacco goods at 75 and 112 t of alcohol at 60 between minutes 405 and 445. Its colony Zaustaden held about 199 t of each good, 53 seconds away, and sold 110 t and 70 t of them at 50 and 40. The town and the colony followed different limits:

- The town's bid (`buy_settings`) asks for ten minutes of what the next rise will use, 82 to 132 t there.
- Own runs (`home_supply_route`) stop at `supply_buffer`, about 47 t there.

Between the two limits the bid stood open and no ship sailed, so the free trader filled the gap. Of 25 bids seen, 24 were open while the colony held at least 60 t, and 19 while the town was above the level where its own runs stop.

## Rule

A bid for alcohol, tobacco goods, spices, cocoa or clothes is left out while own freight covers the town (`Engine::own_freight_covers`). The check sits in `want`, which every buying rule of `buy_settings` goes through: the goods the residents lack, the goods for 170 settlers and for the higher classes, and the goods that hold a rise. Both of these must hold:

- **Enough goods.** Count current stock and timely deliveries of at least 10 t each. If they fall short of the bid target, a colony must have enough to cover the balance after its own reserve and other ships' bookings.
- **Enough time.** If another trip is needed, both ports must be safe and the town's stock plus timely deliveries must last until the ship returns. A ship bringing part of the order can fetch the rest after unloading. Its estimate includes both the time to unload and the next round trip. A ship busy elsewhere counts only while current stock meets the usual delivery target.

Ships under repair never count. When the player has a yard, the check requires at least 75% hull health for a new trip. A ship already en route can still finish its delivery at 25% hull health or above. Without a yard, damage alone does not disqualify a ship.

The bid stays open or opens again when:

- the stock would run out before the ship arrives;
- no ship can go, or a port is unsafe;
- the colony is at its reserve, or has less to spare than the bid asks for;
- no run would be sent for the good;
- own runs stop below five minutes of the next rise's use, which the rise asks for (`ascent_ready`);
- the stock stayed below what the runs fill up to for a quarter of an hour, so a town never waits longer than that for a ship that does not come.

Tools, building materials, food, cloth, ore and jewellery are bid for as before, and so is everything for the other characters.

## What counts as on its way

A run is followed as `Fleet::route_city_stop` moves goods: each stop unloads first, then fills the ship up to the stop's amount from what the Kontor holds.

- **Booked loads.** The first version counted the amount a run was sent for. The planner's own runs can get that wrong: the colony may use up or sell the goods before the ship arrives, be lost, or have an enemy off its port, and another run may load first. Now a booked load counts only at an own port that is safe for the ship, and only as far as the stock there and the other own runs' bookings leave it any. If two runs are booked for more than is left, neither gets the benefit of the doubt.
- **Partners' goods** count once they are aboard. The seller, the treaty or the gold may be gone by then.
- **Unloading on the way.** Cargo for an earlier stop no longer counts for a later one. No run the computer plans does this with a residents' good: supply runs unload only cannons and building materials before the last stop, a selling trip ends at another player's Kontor, and patrols carry no orders to unload. The route format allows it, so the check follows it and a test covers it.
- **Few tonnes.** A run with less than 10 t does not count. On seed 17 runs of 3 to 4 t followed each other while the alcohol ran out.

## Tests

Six tests in `tests/unit/test_ai.cpp` named `ai: an Industrialist's town ...` came with the first versions, three more with the [correction](#a-small-load-and-damaged-ships). Of the six, five failed on `85bdfdee`, the sixth (what a run can still bring) on the first version of this change. The checks that a bid must stay open (low stock, colony at its reserve, no ship, unsafe port, other characters, another player's goods) passed on `85bdfdee` and still do.

The test `... lives on its colony's goods without the free trader` plays Offenpach's case for 40 minutes: 7 t of tobacco goods and 8 t of alcohol used a minute, 199 t of each in the colony, two ships, and a free trader that fills every open bid each fourth minute. The distances are the test map's, not Offenpach's.

| | Bought | Least in store |
|---|---|---|
| `85bdfdee` | 578 t | 36 t |
| Now | 0 t | 34 t |

## A small load and damaged ships

The review of `3004904c` combined with `75fbe100` found two errors on 31 December 2026. The following results come from synthetic unit tests.

- **A partial delivery closed the bid.** A timely 10 t load let the planner count distant stock without checking travel time, port safety or the five-minute supply requirement for house upgrades.
- **Damaged ships counted.** The bid check relied on ships that `pick_logistics_ship` would skip while the yard was servicing the fleet.

The town starts with 50 t of each of two goods and uses 7 and 8 t per minute. A ship at one eighth of its usual test speed delivers 10 t of each from a nearby city after 154 seconds. A distant colony holds another 199 t of each. Free traders call at 120 and 600 seconds.

| | Bid at 120 s | Without a good |
|---|---|---|
| `75fbe100`, no check | open | 0 s |
| `3004904c` merged with it | closed, 35 t in store | 161 s, from 440 s on |
| After the fix | open | 0 s |
| No trader before 600 s | No visit | 161 s in all three |
| Only 14 t in the distant colony | open in all three | 0 s in all three |

Frequency in games is unknown. The check is conservative when a yard lacks repair materials. Dispatch may still send a damaged ship then, so the town can keep a bid open even when that ship could deliver.

## Replay of the user's save

The recovery save of the Gigantes game at minute 405 (`20261230-193704.o1602`), played on for 40 minutes without a human's hand. Both arms are private copies of the source that recorded it (`ceddda39` with the four fixes). `buy_settings` there is the same as in `85bdfdee`, and this change applies to it without a conflict. The control ran twice and ended in the same state. The save stayed as it was.

| Player 9, 40 minutes | Control | Now |
|---|---|---|
| Offenpach, tobacco goods bought | 64 t, 4,800 gold | 10 t, 750 gold |
| Offenpach, alcohol bought | 53 t, 3,180 gold | 47 t, 2,820 gold |
| Offenpach, both by own ship | 474 t | 567 t |
| Offenpach, both used | 538 t | 552 t |
| Offenpach, lowest stock of tobacco goods / alcohol | 30 / 18 t | 23 / 28 t |
| Offenpach, residents (1,131 at the start) | 1,160 | 1,221 |
| All towns, both bought | 156 t, 10,605 gold | 88 t, 5,430 gold |
| All towns, the five goods bought | 380 t, 28,373 gold | 180 t, 15,630 gold |
| All towns, the five goods by own ship | 2,097 t | 1,992 t |
| Zaustaden, both sold | 169 t, 7,350 gold | 180 t, 7,300 gold |
| All wares bought / sold, gold | 57,207 / 94,491 | 51,690 / 94,481 |
| Residents (4,561 at the start) | 5,448 | 5,522 |
| Gold (52,840 after the first minute) | 60,779 | 80,035 |

- **Coverage:** neither Offenpach nor the main town ran out of any of the five goods for a second in either arm. Only new towns were empty, until their first delivery.
- **Gold:** the change saves about 5,200 gold on the two goods and 5,500 on all purchases. The rest of the 19,000 gold between the arms was not traced to it. The two games differ from the second minute on, and one replay cannot say more.
- **Clothes** are 3,000 gold of the smaller bill for the five goods. No bid for clothes was held back, so that part is chance.
- **Alcohol** is still bought: Offenpach's bid was open at the end of 20 of the 40 minutes, against 39 in the control. Which condition opened it was not traced.
- **Player 11**, the other Industrialist, had no bid held back. It ends with 1,102 residents and 1,181 gold, against 1,122 and 2,378 in the control.

## Paired games

Seeds 3, 17, 18 and 19, phase 0, five players, one Industrialist in the same seat, 300 minutes, one game at a time. Goods are the five above, for the whole game. "Supplied" is what the residents used against what their number needs, taken every ten minutes. A town that never runs out shows about 94 %.

| Seed | Bought, t | Own freight, t | Supplied | Residents at 300 | Mean gold | Gold at 300 |
|---|---|---|---|---|---|---|
| 3 | 135 → 160 | 592 → 638 | 86 → 86 % | 712 → 774 | 1,293 → 1,064 | 3,999 → 287 |
| 17 | 263 → 248 | 702 → 709 | 86 → 78 % | 634 → 638 | 1,748 → 2,080 | 4,172 → 6,726 |
| 18 | 237 → 171 | 440 → 349 | 83 → 75 % | 769 → 727 | 2,307 → 1,923 | 5,870 → 2,773 |
| 19 | 350 → 184 | 853 → 1,165 | 86 → 88 % | 802 → 901 | 1,851 → 1,976 | 7,896 → 3,521 |
| Sum | 985 → 763 | 2,587 → 2,861 | 86 → 82 % | 2,917 → 3,040 | | 21,937 → 13,307 |

All purchases together went from 251,450 to 248,120 gold. A build that only adds log lines gave the same saves. In it a bid was held back for 1 hour 51 minutes in all, in 52 spells.

**An earlier version of this record was wrong about the shortages.** It gave 40 and 37 % supplied and a gap of 5,661 and 6,459 t, from the ledger's `Demand`. `consume` books the whole outstanding amount there again at every city tick, so an empty store multiplies it: 32 t of alcohol in ten minutes became 233 t. The figures above do not use it.

**What the drop on seeds 17 and 18 shows:**

- **Not a store that ran dry behind a closed bid.** On both seeds no held spell was followed by an empty store within 15 minutes.
- **Seed 18:** bids were held for 4 minutes in all, the last at minute 223. Supply fell behind the control's only after minute 250. By then both games had founded a town on the same island. The control's grew spices and made 57 t, the other's made 45 t of wool and no spices. Why they chose differently was not logged. No town made tobacco goods in either game, and 102 t against 64 t came from traders after minute 200.
- **Seed 17:** bids were held for 11 minutes in all. The colony made about 11 t of alcohol in ten minutes and the town used 31. In the second version a hold of 4 minutes was followed by 16 minutes with an open bid and no trader, and then by an empty store. That is why a bid now waits only for goods that fill it.
- **So** both towns lived on more than their colonies made, and small changes in when a trader called or what a new town grew decided the outcome. A missed trader visit during a hold may have played a part and cannot be ruled out from one pair per seed.

On seed 19 three lows of alcohol were flagged within 15 minutes of a held bid in one small colony. They were two drains, and only one emptied the store, for one to two minutes. Both times an own ship took 21 and 27 t to the capital while other players bought about as much. The bid was open during both lows, and before them the stock was above what it asks for. An earlier version of this record counted three stockouts.

## Open

- The replay covers Offenpach's size once. The fresh games do not reach it.
- When a held bid opens again at a Kontor whose buying places are all taken, it takes one refresh longer, because the ware it replaces is switched off after it. That order is older than this change.
- The ledger's `Demand` is also read by the computers (`ai_budget.cpp`, `ai_build.cpp`, `ai_planner.cpp`). Whether the repeated booking misleads them was not looked at.
- `inbound`, which the bids for tools use, still counts booked loads in full. The tool rules were to stay as they are.
- The colony's sales at a low price, the output that `crop_capacity` holds back, brick transfers and higher targets for own freight are not part of this change.
