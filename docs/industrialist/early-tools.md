# Early domestic tools

## Tool independence and sales, 6fc72fee

The Industrialist now runs its smith as an ordinary workshop. The old 40 t ceiling could stop it before sales opened above the city's reserve (45 t plus an 8 t margin at ship step two). Full storage naturally stalls production. Missing inputs and cash pressure still matter. The city offers locally produced tools after protecting construction reserves and booked loads. It can skip a purchase when the past quarter hour's output less all outflows covers the gap, inputs are available and stock is above emergency needs.

Two phase-zero runs of 240 minutes compared with af768721. Figures are capital Kontor flows in tonnes from the first ten-minute sample with production through minute 240. Purchases include all sellers. Transfers by own ships are separate. The opening still required 78 t of purchases on seed 17 and 89 t on seed 19 before those samples.

| Seed | Made before / after | Sold before / after | Bought before / after | Construction before / after |
|---|---|---|---|---|
| 17 | 194 / 283 | 20 / 53 | 27 / 26 | 194 / 200 |
| 19 | 151 / 168 | 15 / 44 | 1 / 30 | 91 / 160 |

Lowering the sales reserve in an earlier trial increased purchases on both seeds, so the existing reserve stays. Removing the production ceiling increased sales on both seeds. On seed 19 the capital recorded no tool output in the four intervals ending at minutes 200 through 230 and began buying again. Trace the interruption before drawing conclusions about self-sufficiency. Total gold at the end rose from 1,118 to 1,915 on seed 17 and fell from 1,378 to 669 on seed 19. These figures do not isolate tool revenue.

## Earlier production priority experiment

29 December 2026. The player had ore, a smelter and a toolsmith by minute 50 in both of [their games](human-games.md). In two logged games at 7559c98b the Industrialist made its first tools at minutes 140 and 215. This change moves them to about 75 and 125.

## Why they came late

**Seed 17, a vein on the home island**
* The main city's order (`kMainOrder`) has no ore mine, smelter or toolsmith. They come through `MainRich` and the idle step, once everything else in the list stands and 1,000 gold are in hand.
* The mine unlocks at 120 settlers, reached at minute 60. The tools bought until then, about 8 t in ten minutes, went into markets, farms, mills and a bakery, while food stood near the Kontor's limit. The mine was first asked for at 87 and built at 94.
* It took nearly all the gold. A computer buys only with gold above 1,000 (`kComputerTradeReserve`), so the 6 t of tools for the two workshops did not arrive for another 40 minutes.

**Seed 19, no vein at home, one on the timber outpost**
* Eight new houses had no chapel. The second chapel was held until alcohol, a good for citizens, was in store. The city stood at 114 settlers from minute 60 to 145, six short of the mine.
* The outpost then kept its wood for the mine for 76 minutes. An outpost buys nothing and no ship brings it tools or bricks, so the mine was out of reach. No colony was asked for ore either, because an own city already had a vein.

## What changed

All of it applies only to the improved Industrialist.

1. **Tool chain first** (`tools_first`). In the stages Main, Main 2 and Citizens the growth capital orders the missing mine, smelter and toolsmith before the rest of its list. It waits for the workshops' tools before it pays for the mine, if they come soon. Houses and their chapel go on meanwhile.
2. **Exceptions.** The list goes on as before if food is short, no ore can be had, no site is found, or the toolsmith is locked. While the mine is locked or the income does not carry the chain, the hold ends after 40 minutes in a stage. Mature districts keep their own rule ([tool chain](tool-chain.md)).
3. **Bounded holds** (`within_reach`). A city holds materials or gold for the chain only if the rest comes within 20 minutes at the rate of the last quarter of an hour. A city new at its stage gets 20 minutes. This also limits the older `saving_for_mine`. The material lock of a city without people ends with the hold.
4. **Chapel for pioneers.** It no longer waits for citizens' goods while a pioneer house has none.
5. **Ore on the timber outpost.** If it has the only vein, it becomes a colony once the mine is unlocked and 1,000 gold are in hand. It can then buy what the mine takes.

## Two games, 240 minutes

Industrialist in seat 0 (seed 17) and 7 (seed 19), phase 0, one game each. Base is eeee439e, whose code equals e8c7b461.

| | Seed 17 base | Seed 17 new | Seed 19 base | Seed 19 new |
|---|---|---|---|---|
| Ore mine, minute | 94 | 70 | not by 240 | 111 |
| Smelter / toolsmith | 134 / 136 | 70 / 72 | 208 / 209 | 116 / 119 |
| Tools made / brought in by 240, t | 134 / 134 | 191 / 140 | 14 / 172 | 171 / 111 |
| Residents at 90 / 120 | 167 / 172 | 192 / 192 | 140 / 140 | 185 / 188 |
| Residents at 180 / 240 | 174 / 399 | 348 / 409 | 188 / 239 | 188 / **208** |
| Longest colony lock while its mine waits | 37 min, to the end | none | 76 min | 20 min |

"Brought in" counts purchases and ships. Two games show the order of decisions, not an average gain.

## Limits

* Still later than the player, by 20 minutes on seed 17 and 70 on seed 19. The capital reaches 120 settlers only at 50 to 60, and seed 19 founds its first city at minute 14.
* **After the chain the gold stays low:** 65 to 550 on seed 17 until minute 120, with 192 residents until 135. Below 1,000 gold the city buys nothing.
* **Seed 19 ends with 31 fewer residents.** From minute 90 to 195 it stays at 185 to 188 with tools in store, and from 200 it has 0 to 4 t of bricks. It has no quarry at home.
* Seed 19's ore colony waited 50 minutes for its mine, because it bought only 1 to 5 t of tools in ten minutes. The capital held up to 16 t, but ships leave a city its last 20 t. That rule is in `ai_logistics.cpp` and was not changed.
* Both veins ran out, at 161 (seed 17) and 200 (seed 19). Tools end when the iron in store does; nothing here finds the next vein earlier.
* No large bench was run for this change alone.

## After the chain: seed 19 to minute 240

29 December 2026, from 9a0f3bc3. The [handoff](handoff-29-dec.md) asked why the lead at minute 180 is gone by 240. The traces of b1ec3c23 show two causes, both now fixed. Goods below are tons.

**The capital stops at 32 houses.** This is the main cause and not special to seed 19.
* The Industrialist built more houses than its order's 32 only once its settlers had alcohol, tobacco goods and spices, all in full. No other character waits for that.
* So the capital stood at 188 to 192 residents from about minute 75 to 165 on seed 19 and from 60 to 135 on seed 17. It had 80 to 100 t of wood and of food in store.
* Taxes were 290 a minute, running costs 250 after the chain. Too little was left to buy the goods the houses waited for.
* The player had 53 houses and 293 residents at minute 90 of seed 17.

**An ore colony's hold ends just before its mine.** On the old seed 19 site only the outpost had ore.
* It became a colony at minute 61 and kept its materials for the mine for 20 minutes. It was short of tools, which came in at 1 to 2 t in ten minutes.
* Then the hold ended. A market and two plantations took 8 t of tools, 16 t of bricks and 800 gold. The mine came at 156.

### What changed

Only for the improved Industrialist.

1. **Houses before luxuries.** Until the first citizens, a stage order's houses wait only for food, cloth, services and an income that is not negative. Where an own city has ore, the toolsmith must stand first. Whole districts still wait for every good.
2. **Ore colony's hold.** A colony without people that is to supply the capital's ore keeps its materials for the mine as long as each one it lacks still comes in at all. If one stops for a quarter of an hour, the 20-minute rule applies again.

### Paired games

Seeds 17, 18, 19 and 21, phases 0, 300, 600 and 900, 240 minutes, logged. Both arms include af768721 (capital on the best land), so seed 19 starts on island 16.

| Mean of 16 games | Before | After | Difference (± SE) |
|---|---|---|---|
| Residents at 90 | 188 | 194 | +6 ± 2 |
| Residents at 120 | 189 | 252 | **+63 ± 8**, up in 16 of 16 |
| Residents at 180 | 309 | 345 | +36 ± 20, up in 11 |
| Residents at 240 | 484 | 584 | **+100 ± 34**, up in 13 |
| Tools made by 240, t | 202 | 224 | |
| Tools bought by 130 / 240, t | 81 / 132 | 81 / 143 | |
| Median gold at 240 | 1,936 | 1,659 | |

| Seed | Residents at 120 | Residents at 240 | Tools made, t | Tools bought, t | First own tools, minute |
|---|---|---|---|---|---|
| 17 | 186 to 273 | 484 to 526 | 210 to 230 | 136 to 152 | 70 to 80 |
| 18 | 193 to 268 | 611 to 709 | 223 to 245 | 130 to 134 | 80 to 90 |
| 19 | 188 to 232 | 452 to 464 | 180 to 184 | 129 to 125 | 80 to 100 |
| 21 | 189 to 234 | 388 to 634 | 194 to 237 | 134 to 163 | 80 to 100 |

First own tools are the end of the first ten-minute sample with output. They are the same in both arms in every game. Imports fall from 40 to 39 % of all tools: production grows, but so does use.

**Rejected:** the same rule without the toolsmith condition. Residents rose as much (+68 ± 9 at 120), but the mine slipped from 62 to 121 minutes in the worst game and purchases by minute 130 rose from 81 to 97 t.

**The hold** changed nothing in these 16 games. It was compared on seed 19 without af768721, where the capital has no ore:

| Phase | Mine, minute | First own tools, minute | Tools made by 240, t | Residents at 240 |
|---|---|---|---|---|
| 0 | 156 to 109 | 180 to 130 | 68 to 176 | 188 to 275 |
| 300 | 68, same game | 130 | 126 | 261 |
| 600 | 117 to 107 | 170 to 200 | 93 to 55 | 222 to 196 |
| 900 | 116 to 99 | 190 to 140 | 84 to 132 | 216 to 243 |

At phase 600 the ore came home by minute 120, but the capital had no tools for its workshops. The toolsmith came at 198, with 20 to 30 t of iron waiting.

### Still open

* The first vein runs dry around minute 130 to 155. See the next section for its replacement.
* Still 20 to 50 minutes behind the player's first tools, and almost 40 % of tools are bought.
* A capital without tools does not get its workshops, even with ore in store (phase 600 above).
* Capitals with less than 1,000 land keep the order's number of houses.
* Four maps, four start times each and no game past minute 240: the effect on collapses is unknown. The standard errors treat the games as independent.

## Replacing a worked-out vein

The capital's vein runs out after 45 to 90 minutes of mining. By then 20 to 35 t of iron lie in store, enough for about 40 minutes. Nobody looked for the next ore until iron and ore were both gone and the city was bidding for tools. The next mine then came 73 to 94 minutes after the first ran out on seed 19.

### What changed

Only for the improved Industrialist, once its capital has a toolsmith and none of its cities has an iron mine:

1. **Another vein in the capital** gets its mine at once, if the capital is already growing by districts.
2. **Otherwise the nearest own city with a vein** is asked at once (`capital_needing_ore`). A timber outpost becomes a colony as soon as the gold pays for the mine. The iron in store and the tool bid no longer matter.
3. **Only without any own vein** is an ore colony wanted, still within the colony budget.

One mine or one usable vein ends the request, so nothing is asked for twice. The first tool chain keeps its old rule. Purchases of ore, iron and tools are unchanged.

### Paired games

Base a90413e9, 300 minutes, logged, one game per cell. Samples are ten minutes long.

Seed 19, where the timber outpost has a vein:

| Phase | Vein out | Next ore mine | Tools made / bought / sold after 140, t | Samples under 10 t from 100 | Mean gold after 140 | Gold at 300 |
|---|---|---|---|---|---|---|
| 0 | 139 | 233 to 174 | 201 / 89 / 20 to 230 / 121 / 31 | 6 to 2 | 1,358 to 1,259 | 3,658 to 1,182 |
| 300 | 128 | 212 to 167 | 164 / 159 / 20 to 220 / 96 / 32 | 7 to 3 | 2,250 to 1,264 | 1,440 to 702 |
| 600 | 131 | 204 to 143 | 206 / 132 / 58 to 226 / 114 / 35 | 5 to 3 | 1,318 to 1,340 | 1,316 to 3,164 |
| 900 | 133 | 214 to 155 | 111 / 77 / 25 to 272 / 54 / 40 | 9 to 0 | 901 to 2,078 | -34 to 8,338 |

Mean of the four: 170 to 237 t made, 114 to 96 t bought, 31 to 34 t sold. Residents fall for a while: 433 to 328 around minute 213, then 524 to 512 around 243 and 610 to 627 around 273.

Seed 17, where no own city has a vein left to mine: phases 0, 300 and 600 are the same game in both arms. Phase 900 differs only slightly (203 to 204 t made, 78 to 86 t bought). In phase 0 the toolsmith still makes almost nothing from 210 to 280. An ore colony costs 3,000 gold and up to 420 a minute. The capital holds about 1,000 and earns about 100, so the budget refuses it, however early it is asked.

**Rejected:** letting the capital's list also hold its gold for the colony's mine while iron is left. Seed 19 made 197 t instead of 237 t on average, and in phase 300 less than the base (107 against 164 t).

### Still open

* Seed 17's case, no own vein, is the next section.
* The second vein lasts only about an hour. The next source is the deep mine in the capital, which must be unlocked and paid for.
* The colony's mine waits for tools. In phase 0 it took 33 minutes while the capital held 30 to 40 t and sold some.
* When the colony's mine is gone, its last 10 t of ore stay there.
* Two maps and one game per cell. The effect on collapses is unknown.

## An ore outpost for a capital without a vein

On seed 17 no own city has a vein left after about minute 150. The budget refused every ore colony, because it weighed it as an average colony: 3,000 gold, and a minute what the player's other colonies lose (`colony_deficit`). There the only other colony grows spices and tobacco with their workshops.

### What an outpost really costs

| | Gold | Running costs a minute | Tools / wood / bricks, t |
|---|---|---|---|
| Kontor | 100 | 15 | 3 / 6 / 0 |
| Market | 200 | 10 | 4 / 10 / 0 |
| Small ore mine | 1,000 | 60 | 10 / 20 / 5 |
| **Outpost** | **1,300** | **85** | **17 / 36 / 5** |
| Estimate before | 3,000 | 165 to 455 | |

The materials come from the capital's store: 20 t each of wood and tools with the ship, the rest of the wood later. Bricks go along only for a colony without people. Roads and the ship's upkeep are not counted.

The new cities agree with the 85. After taxes they cost 72 to 109 gold a minute at the first report, 13 to 28 minutes after founding, and up to 206 later, once they add houses and fields. Each of those passes its own check. One city earned more than it cost for a while.

### What was wrong and what changed

Only for the improved Industrialist, when its capital has a toolsmith and no own city has a mine or a usable vein:

1. **The bill.** The colony is weighed and its gold set aside with the outpost's own bill (`ore_outpost_commitment`). The checks for now, delivery and 30 minutes ahead and the cushion stay. No income from its ore is counted.
2. **The crop.** The crop was chosen again while the ship loaded. With little gold for a moment, the ore colony became a tobacco colony. The planned ore now stays until the city is founded.
3. **The gold set aside.** Two plantations of the other colony spent it while the ship sailed, and the Kontor could not be paid. No city plants luxury crops while an ore outpost is planned.

### Saving earlier or importing

* **Saving earlier** would not have helped under the old estimate. With 365 to 455 a minute against an income of about 100, the check 30 minutes ahead failed even at 7,396 gold in phase 0. It passed once, at minute 287 in phase 900. With the outpost's own bill the gold is there at minute 158 to 199 in three of four phases.
* **Imports** arrive late because the capital asks for ore and iron only above 2,000 gold (`buy_settings`). It holds about 1,000. In three of four base games nothing came between minutes 150 and 210. At the usual price, tools from bought ore need about 34 gold of ore a ton, against 105 for bought tools, before the workshops' running costs. A lower limit was then tried and rejected, see [below](#rejected-buying-ore-below-2000-gold).

### Paired games

Base 44ab68f0, 300 minutes, logged, one game per cell. Weak samples are ten minutes with less than 10 t made, from minute 100.

| Seed, phase | Outpost founded / mine | Tools made after 140, t | Bought, t | Sold, t | Weak samples | Gold, lowest after 140 | Gold at 300 |
|---|---|---|---|---|---|---|---|
| 17, 0 | none | 137 to 128 | 67 to 98 | 10 to 10 | 8 to 8 | -82 to -82 | 2,044 to 1,774 |
| 17, 300 | 161 / 172 | 177 to 272 | 137 to 153 | 23 to 23 | 7 to 0 | 249 to 42 | 5,908 to 3,019 |
| 17, 600 | 186 / 190 | 185 to 221 | 98 to 165 | 10 to 10 | 5 to 3 | 56 to 56 | 1,045 to 1,212 |
| 17, 900 | 200 / 208 | 204 to 209 | 86 to 93 | 40 to 30 | 4 to 4 | 17 to 167 | 2,516 to 1,617 |
| 19, 0 | 295 / none | 230 to 257 | 121 to 115 | 31 to 31 | 2 to 0 | 377 to 377 | 1,182 to 2,020 |
| 19, 600 | 270 / none | 226 to 257 | 114 to 88 | 35 to 35 | 3 to 1 | 3 to 3 | 3,164 to 2,853 |

On seed 17 the mean rises from 176 to 208 t made and from 97 to 127 t bought. Residents around minute 273 rise from 527 to 631, and gold at 300 falls from 2,878 to 1,906. The base founded no ore colony with a mine there: only one at minute 290 in phase 900. Without corrections 2 and 3, two of the three outposts sailed for tobacco, and one failed twice for lack of gold.

### Still open

* **Phase 0 of seed 17 is not solved.** The outpost was affordable from minute 212, but the capital had 6 to 15 t of tools, less than the 18 t the ship waits for. The shortage of tools prevents its own cure. From about 240 the capital has the deep mine unlocked and waits for its materials.
* Outposts work small veins, which last about an hour. Then the next one costs 1,300 again.
* Bought tools rise on seed 17, because the larger city uses more.
* Two maps and one game per cell. The effect on collapses is unknown.

## Rejected: buying ore below 2,000 gold

Tried on `a341a0c2`, 300 minutes, seeds 17 and 19, phases 0 and 600. The capital bid for ore up to 10 t of ore and iron together. It needed a smelter and toolsmith, no own mine and no food shortage, and spent only gold left after the colony reserve, the cushion and urgent tool purchases.

Net cost is tools bought less sold from the first own output, plus ore and iron at the default prices of 67 and 97 gold a ton. The ore and iron part is an estimate, because the logs give only tons.

| Seed, phase | Net cost, gold | Tools made, t | Gold at 300 | Ore outpost founded, s |
|---|---|---|---|---|
| 17, 0 | 16,914 to 17,272 | 256 to 374 | 851 to 2,884 | 16,181 to never |
| 17, 600 | 18,370, rule never fired | 382 | 970 | 10,646 |
| 19, 0 | 13,837 to 16,358 | 314 to 306 | 3,184 to 2,654 | 17,203 |
| 19, 600 | 18,885 to 15,665 | 323 to 326 | 1,415 to 1,190 | never to 15,845 |

The total fell by 0.5 %. The only cheaper game bought as much ore as its base, so the ore does not explain the saving. Part of the extra output on seed 17 phase 0 comes from a deep mine at home. With 1,090 to 1,400 gold in the gap, most bids were for 1 to 2 t. One game per cell. The code is not in this branch.

## Whole games: the gap closes, but late

Four logged games of 1,200 minutes at `439144bc` (`C:/tmp/tools-439144bc/runs`, read with [tool_ledger.py](../../measurements/bench/tool_ledger.py)). The gold is tools sold less bought at the own Kontors. Ore, iron, wages and purchases by own ships are not in it.

| Seed, phase | Minutes 0 to 240 | 240 to 480 | 480 to 1,200 | Whole game | Last tools bought, minute |
|---|---|---|---|---|---|
| 17, 0 | -17,080 | -33,670 | +56,945 | +6,195 | 1,050 |
| 17, 600 | -10,850 | -33,110 | +67,025 | +23,065 | 670 |
| 19, 0 | -10,430 | -35,490 | +82,810 | +36,890 | 460 |
| 19, 600 | -12,005 | -20,230 | +81,935 | +49,700 | 490 |

From about minute 480 to 600 on, the toolsmith makes about 205 t in two hours, nearly all of the rest is sold, and hardly any tools are bought. The Industrialist is then a net seller of tools. Seed 17 also sells spare ore. Seed 19 still imports its ore, about 600 t from minute 480 to 1,200 at phase 0, so there it is independent of bought tools, not of bought ore.

**The gap between about minute 240 and 480 is the expensive part.** On seed 17 the deep ore mine in the capital ends it. That mine unlocks with the citizens: in both games it was first tried when the capital reached about 450 of them (read from the logs, not from the game data). At phase 600 that was at minute 262. At phase 0 it was at about 400, and the mine stood at 433.

**Why phase 0 waited.** The capital stood at 405 citizens, three houses short, from about minute 250 to 350. In most reports of that time the stock paid for the rise (about 12 t of tools, 107 t of wood, 30 t of bricks at minute 310), but the ascents were locked. Spices covered only a sixth to a third of what the city wanted, and `supply_hold` stops ascents while the top class goes short of a good. One game shows this, so how often it happens is open.

### Milestones before goods

The player's answer (29 December): short of an important milestone, just enough houses move up to reach it, goods short or not. The deep mine pays for itself by ending the purchase of tools, and the tools then make the missing goods. The numbers named (ore mine and small shipyard 120 settlers, deep ore mine 450 citizens, big shipyard 500 merchants) match the game data.

`rises_for_milestone` lifts the ascent holds for the Industrialist's growth capital while the last fifth of the people is still to be housed, for two cases. The deep ore mine: a toolsmith stands, no mine works, and the only vein is a deep one. The big shipyard: the small one stands. Never in debt or short of food. Once enough houses stand, the holds return. The 120 settlers need no rule, because no hold applies below the citizens. "Just enough" is approximate: while the hold is lifted, other houses of the capital can rise too.

The same four games with the rule (`C:/tmp/milestone-1/runs`), before / after:

| Seed, phase | First deep ore mine, minute | Tool gold, minutes 240 to 480 | Tool gold, whole game | Residents at 1,200 | Gold at 1,200 |
|---|---|---|---|---|---|
| 17, 0 | 433 / 247 | -33,670 / -9,030 | +6,195 / +27,230 | 1,261 / 1,052 | 369,184 / 189,236 |
| 17, 600 | 262 / 262 | -33,110 / -36,575 | +23,065 / +30,170 | 1,220 / 1,242 | 268,050 / 870,148 |
| 19, 0 | none / none | -35,490 / -34,650 | +36,890 / +41,580 | 1,288 / 1,304 | 699,782 / 772,309 |
| 19, 600 | none / none | same game | same game | 1,199 / 1,199 | 724,855 / 724,855 |

The rule does what it is for in the one game that was stuck: the mine stands three hours earlier. That game nevertheless ends with fewer residents and less gold. Four games cannot say whether that is chance. Seed 19 builds no deep mine and buys ore, so its expensive stretch stays.

**64 games** ([CSV](../../measurements/bench/combined-1cfd1184.csv), against `439144bc`): 5 collapses instead of 3, mean residents 1,145 instead of 1,168 (paired -23, standard error 40), mean gold 365,499 instead of 334,189. Seed 17 loses its one collapse, seed 18 gains three, at phases 300, 375 and 450.

**Seed 18 at 16 further timings** (phases 37 to 1,162, `C:/tmp/mile18b`):

| Build | Collapses | Mean / median residents | Mean gold |
|---|---|---|---|
| Without the rule | 0 | 1,265 / 1,280 | 215,683 |
| With it | 1 (phase 337) | 1,243 / 1,310 | 253,678 |
| Deep ore mine half only | 1 (phase 337) | 1,250 / 1,331 | 271,635 |

Over both sets of seed 18 that is 1 collapse in 32 without the rule and 5 with it. The one without also falls with it, so four are new and none is saved. Four to none can still be chance (sign test, p = 0.125). All four new ones lie between phases 300 and 450. The big shipyard is not the cause: phase 337 falls without it, and at 375 and 450 the rule only ever acted for the mine.

**What the logs of 300, 375 and 450 show** (`C:/tmp/mile18`). The rule overrode a supply hold for about 15 minutes, 15 seconds and one minute. It gained nothing there: the first deep mine came at minute 250, 283 and 225, against 250, 284 and 205 without it. The falls follow hours later, when tobacco goods and spices stop arriving. At 375 the colony founded at minute 301 without the rule is never founded. At 450 it comes at 391 instead of 361. At 300 the colonies are the same. So the early rise may have cost the gold for the colony that brings the missing goods, which is not shown.

**Kept**, because it is the player's own way and freed the stuck game on seed 17. It is not proven safe on seed 18. What is missing is the other half of the player's reasoning: once the mine stands, its tools go into making the goods the capital lacks. Next: put the colony for a missing good ahead of further houses after a milestone, and compare with the player's seed 20 game.

## Tests

`tests/unit/test_ai.cpp`: the order and its exceptions with the four other characters and the original's computers, the chapel, the bounded hold, the lock and the outpost. Also the houses before luxuries, with the toolsmith, food, income, citizens and the four other characters, and the ore colony's longer hold. And the replacement of a worked-out vein: with iron in store and no tool bid, the outpost, the ore colony, a second vein, a surviving mine and the four other characters. And the ore outpost: its bill, the solvency check, the kept crop, the gold set aside, the first chain and the other characters.
