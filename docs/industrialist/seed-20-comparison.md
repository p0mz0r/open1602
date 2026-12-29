# Seed 20 compared with the Industrialist

[Player timeline](human-games.md#seed-20) · [Decision list](behaviour.md#decision-list-29-december) · [Early tools](early-tools.md)

**Test the choice of capital first.** All four Industrialists put their capital on the player's timber island.
They get the first smith about as early as the player. Their only local vein lasts about 55 minutes.
They then buy both ore and tools, grow spices and cotton at home and depend on other players for drink and tobacco.
The player chooses a capital with a longer domestic supply of iron, starts with three ports and uses the next
three for goods. The difference is visible long before the first merchant. One game on one map cannot establish a general rule.

## Same start, different decisions

Four fresh runs of `1cfd1184` with `O1602_AI_LOG=1`, one per phase P, separate stage directories D and final saves F.

```
o1602-tool bench --seed 20 --players 5 --level 2 --ai open1602 --industrialists 1 --ai-phase P --minutes 336 --period 1 --per-player --out-stages D --out F
```

All four draw **seat 1**, checked with `aggressor`. A separate one-minute start check with phase 1200
(delayed first step) matches the player's MAPW and RULE sections byte for byte and ship 2 at (465,97).
The AI has already sailed to (440,191) by minute 2 in phase 0. Same opportunity, different neighbours.
Seats 0/2/3/7 are Settler/Trader/Aggressor/Conqueror in the benches and Trader/Conqueror/Aggressor/Industrialist
in the player's game. Prices, available sites and attacks after sailing are not controlled.

| Phase | 120 settlers | Mine / smith, built | Vein spent | Small yard | First citizens / 450 | Third / fourth port | Tool gold through 336 | End residents / gold |
|---|---|---|---|---|---|---|---|---|
| Player | 58 | by 76 / 81 | last ore 156 | by 91 | 144 / 187 | by 11 / 111 | +3,082 | 982 / 30,859 |
| 0 | 50 | 66 / 70 | 121 | 140 | 172 / 237 | 276 / 302 | −18,165 | 873 / 17,017 |
| 150 | 53 | 81 / 83 | 138 | 160 | 149 / — | 305 / — | −22,855 | 622 / 545 |
| 300 | 46 | 65 / 69 | 120 | 100 | 184 / 286 | — / — | −7,910 | 538 / 9,709 |
| 450 | 50 | 73 / 75 | 128 | 155 | 173 / 266 | 305 / — | −16,170 | 732 / 6,202 |

AI building times round the log seconds. Tool gold is sales less purchases at own Kontors only.
Sum `track tool gold` through 330 and add the last six closed minutes of each final ledger.
All four retain their capital. None has merchants or a deep mine by 336. No use of the milestone override
appears in the logs. Reaching 450 cannot turn a spent small vein into a deep one.

**Reading the saves.** Use `state --summary --town-instances --town-maps --city-metrics` for ownership,
sites and buildings. [save_ledger.py](../../measurements/bench/save_ledger.py) on a directory of copies
checks the overlapping minutes and prints tons and gold. For this player take city 0 on 18, 20, 22, 10, 8 and 13.
The last interval is incomplete and contains no further home trade. META gives milliseconds, CITY stocks,
rates and lock, GLDG the closed minutes of goods and city history, FLEE the offers, cargo and stops,
ISLE the deposits and fertility, DIPL the treaties and remembered events, ARMY the troops.
A save shows a setting still in force, not the click that changed it. Cases below use phase 0 unless marked.

## When houses rose

Home stores in whole tons at the end of the given minute. Goods in order are food, cloth, alcohol, tobacco goods,
spices and cocoa. The next column gives production across all cities, including output withheld for full stores,
less resident use over ten minutes, rounded to 0.1 t. This checks the player's stated rule. It omits trade and
transport, so a surplus away from home can still leave the capital empty.

| Player minute | Stores | Ten-minute balance | Tools / wood / bricks | What happened |
|---|---|---|---|---|
| 58 | 4 / 38 / 6 / 0 / 0 / 0 | −1.8 / −5.3 / +17.5 / 0 / 0 / 0 | 8 / 19 / 32 | Passed 120, food falling, two more fishers by 66 |
| 144 | 82 / 39 / 85 / 45 / 0 / 0 | +62.7 / +3.0 / +32.5 / +18.7 / 0 / 0 | 22 / 16 / 65 | First six citizens, no spices yet |
| 187 | 113 / 0 / 108 / 62 / 43 / 0 | +80.9 / −5.0 / +27.1 / +1.2 / +9.8 / 0 | 5 / 85 / 16 | 450 citizens despite cloth shortage |
| 278 | 131 / 131 / 133 / 81 / 91 / 13 | −4.6 / +45.8 / +18.1 / +27.5 / +14.0 / +12.1 | 76 / 114 / 4 | First 25 merchants, food just below the 135 t limit |
| 318 | 135 / 156 / 147 / 150 / 110 / 73 | +0.1 / +8.2 / +3.4 / +12.3 / −1.2 / +10.3 | 90 / 157 / 5 | 500 merchants, spices falling |

* **Ascension.** The player has a margin on the four goods already made at 144. Waiting for every new good
  would miss this case. The AI also stocks up. On the first citizen saves in phase order it has 108/108/98/88 t
  food, 54/52/66/36 cloth, 37/7/32/8 alcohol, 34/32/35/44 tobacco goods and 58/39/28/39 spices.
  None has made alcohol or tobacco goods by then. At 180 phase 150 is back at 33% on settlers and citizens,
  with 569 in taxes against 610 running costs. It had 45% on settlers at 149.
* **Milestones.** The player locks with 449 citizens at 186, fills the last place and holds 450 through 201.
  At 206 the lock is off with 473 citizens and 17 t of cloth. At 211 cloth is gone again despite 24 t on 13
  and a large production surplus. The cloth ship was down to 704/1,600 health at 206 and off its route at 211.
  The other two stops are less exact. 132 settlers by 61 and 550 merchants by 321, locked by 326 when
  the large yard replaces the small one. The saves support a temporary stop near an unlock, not an exact cap.
* **Merchant services.** By 256 a second school and tavern break a long plateau at 525 citizens. Locked at 271,
  open with a bathhouse at 276. Phase 450 has the bathhouse by 304 and church by 316. At 330 services pass
  but the lock is on, alcohol supply is 22/128 and one material is missing. In phase 0 at 330 the church
  and bathhouse are both absent, with alcohol at 23/128 and tobacco goods at 4/128. Opening the lock alone
  would leave the next class poorly supplied.

## Other decisions

* **Founding.** The player takes 18 near the spawn, then 20 and 22. The initial deposit records give 20 a
  large and a small vein, 18 a large vein and gold, 22 and 16 one small vein each. All AI phases scout,
  rank 22 first and settle at (41,13) after 318–340 seconds. Timber follows on 16 only 25–26 seconds later.
  In phase 0 the ship scouts 20 at 538 seconds, after the choice. The player's two deep mines flank the
  same large deposit at (32,47). The starting map alone cannot tell us what either side knew.
* **Wood and crops.** The AI ships 18 t of wood out of 16 by 10 and has three foresters there at 6.
  It also cuts at home. The player leaves all five on 22 and adds spices there. Both exploit full fertility.
  Island 18 supports tobacco and sugar, 10 tobacco and wine, 13 cotton and cocoa. The AI also converts timber
  land to crops. By 336 phase 450 has cotton and cocoa on 16. Phase 0 puts two vineyards on 10 at 276
  and cocoa on 9 at 302. It still buys tobacco goods. Phase 300 never founds a third city.
* **Opening economy.** AI fisher at 322 seconds, chapel at 538, sheep at 672 and 694, weaving hut at 1,232,
  stone chain at 1,553–1,554. The player starts cloth before the first fish output. The AI's first ten-minute
  windows with tools end at 80/100/70/90. It buys through the opening too. At 121 phase 0 clears its mine,
  tries 16 at 128 and again at 133, 180 and 240 without establishing a mine. Through 240 it makes 262 t
  and buys 144 against the player's 402 and 98. All AI capitals end with one smith, the player with two.
  Phase 0 sells 30 t of tools for 2,100 at home through 240, all to free traders. No equivalent of the
  player's early mixed export trip was identified. The AI does have foreign supply runs.
* **Production and taxes.** At 60 the AI still has 1,363 gold, taxes 288 and costs 135. Its budget refuses
  a 3,000 gold colony estimate despite positive net income. By 70 it has only 20 gold and a smith.
  Low cash alone stops neither side. The AI first reaches the player's 45% settler rate at 113/110/150/167.
  Phase 0 buys 4 t of drink in 110–120 and drops below 45% again at 115. At 240 it has bought 148 t
  and shipped in 88 t. All four finish with zero at home. At 330 phase 0 sells 26 t of cloth in ten minutes
  while buying 10 t. It ends with 3 t and an offer at 25 keeping 17. The player sells no cloth at home.
  Sale and purchase within a window do not establish which came first.
* **Freight.** The player adds merchant ships by 96, 111 and 151. By 156 the first loop picks up rum on 18,
  wood and spices on 22. Another collects tobacco goods and wine on 10, bread on 8 and by 186 cloth on 13.
  A separate cloth and cocoa run is active by 266. At 276 one ship carries 50 t each of food and alcohol
  plus 26 tobacco goods. Phase 0 dispatches for 8 t of alcohol on 20 at 147 and 10 t of tobacco goods on 19 at 157.
  It can combine cargo too, as in phase 300 at 184 from 18. Phase 450 ends with bricks out to 10 and wine back.
  No test of a relay between opposite coasts is possible with one Kontor per city. Multiple pickups are a different operation.
* **Capital and districts.** Both keep everyone in one city. At home the player has three fire stations by 126,
  doctor by 151, church at (38,27) by 221, bathhouse at (38,31) by 276. Three of four chapels disappear
  by 226. At the end four 6 × 6 grids have eight houses and one side gap, starting at (25,20), (38,20),
  (25,32) and (25,39). All 55 houses touch roads. The smiths flank the smelter at (32,42).
  Cattle and butchers disappear in stages by 251, sheep and weaving hut by 286. The house count stays 55
  from 221. No evidence that this clearance bought house sites. Phase 0 has one eight-house grid at (36,16),
  57 of 63 houses on roads, six chapels and crops still at home. Phase 450 retains six chapels even with a church.
* **Farms.** Count standing field tiles on single-crop plots, not output. The player has 44 grain tiles for four farms
  on 8, 153 tobacco for six plantations on 10 and 125 spice for five on 22. Mills at (7,24) and (10,24)
  are near grain at (13,24) and the bakery at (5,24). Phase 0 places 11 fields each on four grain plots,
  but its first four spice plantings get 21, 19, 17 and 23. Its mills at (57,11) and (57,13) are near
  eastern grain and far from (16,5). Counts cannot tell which farm a mill actually visited.
* **Recovery.** No capital loss on either side. The player gets through 9 gold at 61 with a lock and positive taxes
  less building costs, and 77 at 246 with a small deficit and exports. Phase 450 has 8 at 180 and keeps growing.
  Neither tests the choice of a replacement capital or deliberate permanent losses.
* **Diplomacy.** Trade signed with all four by 36. Seat 7 declares war at 57, the player offers peace within
  half a minute, trade is back by 66 and they are allies by 326. Seat 0 cancels trade at 130 and shares 22
  by 131. Seat 3 cancels at 240 and shares 18 by 241. Both later declare war. Phase 0 accepts alliances
  with 0 and 3 at 219 and 238. All four benches end at peace and trading with all four rivals.
  Different opponents make this a weak comparison of willingness to fight.
* **Defense and fleet.** Pirate hostility appears repeatedly from 183. Three ships are damaged at 201.
  First home tower by 206, four by 216, eight at the end. At 276 a merchant ship is down to 64/1,600,
  at 286 back to full health. No evidence of a fixed withdrawal threshold. At the end the player keeps
  95 t of cannons at home and none in the other stores. Phase 0 has twelve stone towers at home, one on 10,
  two castles, five small merchant ships and two small warships. At 330 a ship leaves two cannons on 9 for a tower.
  The saved positions cannot establish deliberate cover or coordinated fire.
* **Landing and siege.** A pirate base appears on 13 by 186. A single cannoneer moves from 20 at 236 to 13
  at 241 when the base is gone. Seat 0 declares at 294. Four cannoneers on 22 by 301, rival port gone by 316,
  four aboard ship 11 at 316, three on 17 by 321 and seven there at the end. Seat 3 declares at 316,
  with three cavalry on 13. It offers peace at 326 and the player has offered trade again by 331.
  No comparable AI expedition established in these runs. The intervals hide target order, losses and who fired first.

## What to try first

Ranked by how much they change the sequence of decisions. These are inferences to test, not changes made here.
Use matched situations on other maps, keeping seed 20 as an example. Check the four other characters as controls.
Record the decisions first, then survival, residents, cash flow and runtime.

1. **Choose a capital for continuing iron supply.** Phase 0 already knows the large deposit on 18 at minute 2.
   The discovery mask for 20 excludes seat 1 at 6 and includes it by 13. In `ai_settle.cpp`, when the best
   otherwise suitable site has only a small vein, let `scouts_first_site` inspect one more nearby candidate
   while solvent. In `first_site_order` prefer a known usable large vein within the existing land and quarry band.
   The existing `View::fertility` distinguishes large (128) from small (64), where `free_deposit` alone cannot.
   Never read hidden deposits or pass up the fallback under pressure. Test comparable large and small veins,
   then hide the large one, obstruct access or shrink its plain. Verify the chosen port and the later mine site.
2. **Make alcohol pay for growth early.** At the first settlers without reliable drink, compare the sustainable
   tax increase on those settlers with the cost of the smallest working chain and delivery. Use the happy rate
   from `ai_planner.cpp` and let `ai_settle.cpp` (`raw_colony_value`, `colony_plan`) fund a paying vineyard or a
   reachable sugar or wine supplier before optional growth. Charge for the actual opening buildings, freight
   and upkeep. Preserve food, timber and the first tool chain. Test the same poor treasury with and without
   fertile land and a spare pickup. Check delivered drink and sustained 45%, with imports allowed when cheaper.
3. **Fund a second smith and take surplus to buyers.** At 81–101 the player goes from 1 t in store to a second
   smith and mixed export loads. In `ai_planner.cpp` (`tool_capacity_short`, `sell_settings`) count reachable
   firm bids after construction and colony commitments. Add a smith only if iron and the margin cover it.
   In `ai_logistics.cpp` use a free ship for a profitable sale to a known trading partner, combining spare
   bricks or alcohol. Never divert relief or sell the next building load. Test a buyer with a short-lived bid,
   a dry vein and an urgent colony shipment separately. Count foreign receipts separately from home sales.
4. **Build the next supply island while there is still stock.** The player opens 10 before citizens and 13
   as cloth falls. In `choose_colony_crop` and `colony_plan` compare time to depletion at the planned population
   with time to build and deliver, including dependable imports. Start one affordable supplier when the margin
   disappears. Prefer extending an existing route or timber colony when feasible. Suppress duplicate projects
   and do not freeze ascension for lack of domestic production. Test falling cloth with a full supplier,
   a reliable import and no supplier. Expect freight, no build and a new chain respectively.
5. **Keep the service centre and finish the housing blocks.** In `ai_sites.cpp` (`plan_services`, `search_houses`,
   `search_farm`) prefer completing a reachable side-opening block beside reserved permanent services before
   scattering houses or putting a farm there. Relax on broken coasts or for essential supply. Keep old chapels
   until coverage works. Compare equal flat and coastal sites for eight road-served houses, church and bath
   access and fields lost. Keep the existing last-resort industry clearance rule pending the player's answer.

## The player's answers, 29 December

* **6–11, why 20 as capital.** Flat land, and two ore veins, which raise the chance that one is a deep one. Going back
  across the whole map was not worth it to the player, who wanted to get started. The AI need not copy that: it may sail back.
* **61–76, the lock at 132 settlers.** Both: saving tools for the mine and protecting the food.
* **144, citizens without spices.** To get the deep ore mine before the first vein ran out. It was not fast enough, so
  some tools had to be bought. A milestone again came before full supply.
* **278, food at 131 t and slightly falling.** Close enough. Merchants were rushed for the big shipyard, because the
  pirates became a threat. The big yard is therefore a goal of defence, not only of trade.
* **196–286, clearing cattle, sheep and weaving.** To save running costs, since other islands made enough or had the stocks to
  grow later. Cattle was a stopgap from the start. It was not about house sites.
* **294–336, war with 0 and peace with 3.** No two wars at once. The landing of 3 is a grudge that could be settled later.
