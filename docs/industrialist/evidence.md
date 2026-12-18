# Evidence from three games

[Reference index](README.md) · [Decision guide](playbook.md) · [All 31 active routes](routes.md)

## Scope and method

These are snapshots of one player's mature games, not a population sample. Monsterland Kontor (Open1602 slot 2) supersedes the abandoned Monsterland slot 1. Slot 4 is 9 Gigantes. History Edition's maximus.gam was last written on 4 December 2026, later than maxxxxxx.gam on 24 November. Use player slot 0 in each. Files remain outside the repository.

| Saved state | Monsterland Kontor | 9 Gigantes | Maximus |
|---|---:|---:|---:|
| Game clock, hh:mm | 41:27 | 18:24 | 36:01 |
| Treasury | 24,269,761 | 6,230,020 | 5,962,230 |
| Settlements / with housing | 21 / 2 | 4 / 1 | 13 / 1 |
| Houses / aristocrat houses | 566 / 563 | 418 / 359 | 248 / 247 |
| Residents in houses | 22,595 | 14,724 | 9,900 |
| Kontors | 68 | 11 | 13 |
| Large warships / active routes | 30 / 17 | 10 / 3 | 19 / 11 |
| Land units | 0 | 1 | 16 |

All 59 ships were large warships. Residential population excludes workplace inhabitants counted in city history. Maximus has 16 cannoneers, 14 on Callina and two on Bramen. Their origin in an earlier campaign is the player's interpretation.

For an available save, run `o1602-tool state <file> --wares --production --buildings --towns --city-metrics` with the original data directory configured. Add `--town-instances` for Open1602 footprints. The original analysis checked decompressed CRCs and used temporary unpacked copies for a build without zlib. Read [Open1602 sections](../formats/o1602-save.md) CITY, FLEE, GLDG, DIPL, ARMY and SCOR for details beyond the tool summary. Join cities by island **and** city index, never just island. Identify ships by record, since names repeat. For [History Edition](../formats/gam.md) use STADT4, KONTOR2, SHIP4, SOLDAT3, SIEDLER and [island tiles](../formats/scp.md) with original building sizes and rotations.

Historical rates below use the last 60 closed game minutes. GLDG flows use 1/32 t for goods and gold for values. Longer windows use 48 rounded quarter-hour averages. Maximus lacks those ledgers. A route records intended actions, not each visit. The saves cannot reproduce a click history, every rebuild, the individual dock used, or a full battle log.

## Spatial evidence

![The three cathedral cores](residential-atlas/cores.png)

[Residential atlas](residential-atlas/index.html). Each cathedral core uses 24 tiles for the cathedral, 12 for the bathhouse and nine for the theatre. Zwackau and Abemsberg fill the remaining three tiles with monuments. Zwackau has a 5 × 6 service site at (23, 40). In northern Grez, blocks at (867, 295), (867, 302) and (867, 309) illustrate the fire station, doctor and road variants.

| District | Houses | Exact eight-house blocks |
|---|---:|---:|
| Zwackau | 351 | 20 |
| Disseldorf | 215 | 13 |
| Grez cathedral | 176 | 9 |
| Grez north | 157 | 12 |
| Grez west | 35 | 1 |
| Abemsberg | 248 | 16 |

The atlas excludes 50 decorative southern settler houses in Grez. Seven settlers embedded in mixed districts remain. Of 71 disjoint blocks, 49 have road openings, 17 doctors and five fire stations. These cover 568 houses. Adapted blocks are intentionally outside that strict count.

![Grain, tobacco and cotton access](farm-atlas/fields.png)

[Farm atlas](farm-atlas/index.html). Exact matches below count 11 matching crop tiles and one road around a grain farm, or 26 and two around other farms. The 2 × 2 building is excluded. Reach is geometric. Shared tiles may serve multiple farms and do not prove actual harvests.

| Crop | Farms | Exact matches |
|---|---:|---:|
| Grain | 462 | 436 |
| Vineyards | 335 | 275 |
| Tobacco | 330 | 259 |
| Cocoa | 233 | 192 |
| Cotton | 199 | 142 |
| Spices | 214 | 176 |

## Production and rules

Monsterland Kontor and 9 Gigantes both enabled [revised bread](../../data/balance/revised_bread.toml). Grain output and bakery output double per cycle. Bakery upkeep rises from 5 to 15. Use the actual building table before comparing layouts.

| Settlement | Grain farms / mills / bakeries | Observed grain / flour / food, t per minute |
|---|---|---|
| Offenpach | 108 / 78 / 53 | 324.0 / 162.3 / 162.5 |
| Vellach | 50 / 39 / 34 | 191.7 / 95.9 / 96.3 |
| Grez | 86 / 52 / 40 | 284.1 / 141.5 / 156.2 including fishing |
| Argenhall | 146 / 70 / 46 | No ledger |
| Barlin | 60 / 31 / 21 | No ledger |

Ossnobrück had 78 tobacco plantations and 37 workshops. Essix had 26 and 13. Lemburg had 51 cotton plantations, 31 weaving mills and 41 tailors. Grez had 50, 25 and 35. These are counts, not prescribed ratios.

### Controlled measurements from the interview

A temporary adaptation of [the food-chain test](../../tests/data/test_food_chains.cpp) measured production after 25 minutes of warmup for 60 minutes with the finished good removed each minute. Layouts used short local trips, 11 grain fields or 26 plantation fields per crop farm. Raw materials and cart access affect results. These approximate measurements used Open1602 with original tables, not a History Edition executable. The temporary harness is not part of this package. The stock test uses different field counts.

| Configuration | Finished t/min | Active building upkeep |
|---|---:|---:|
| One vineyard | 1.18 | 35 |
| Two vineyards | 2.32 | 70 |
| Two sugarcane farms and distillery | 2.32 | 65 |
| Two sheep farms and weaving hut / mill | 2.00 / 2.00 | 20 / 30 |
| Two cotton farms and weaving mill | 3.22 | 70 |
| Two cattle farms and butcher | 2.40 | 15 |
| Four grain farms, two mills, bakery, original | 3.03 | 35 |
| Same, revised | 6.33 | 45 |
| Three grain farms, two mills, bakery, revised | 6.32 | 40 |

Grez produced 5,534 t of alcohol from 79 vineyards in the recorded hour, about 1.17 t per minute per vineyard. Cotton won on throughput here, sheep on cost. Two vineyards saved the distillery footprint and trips. Sugarcane saved five upkeep. The fourth revised grain farm added little in this trial. Compare equal demands and operating costs before generalizing.

## Maritime logistics

Original large merchant / warship stats are 6 / 8 holds at 50 t, 400 / 600 speed, 10 / 14 cannons, 80 / 120 health, 1,800 / 2,400 price. Both Open1602 games used original holds. Healthy fully loaded ships then travel at half speed. [Revised holds](../../data/balance/large_ship_holds.toml) give merchants eight holds and no load penalty, warships six. See [ship movement and docking](../../engine/sim/src/ships.cpp). A city target can use whichever accessible Kontor offers the cheapest course.

* **Monsterland Kontor.** Eighteen of 21 settlements have multiple Kontors. Prahag has nine, Durtmond and Disseldorf six each. Alcohol flows from Adfael via Prahag, Durtmond and Ditroit toward Disseldorf. The last ship also calls at Vellach. Durtmond received and forwarded 2,654 t of alcohol. Erford received and forwarded 1,466 t of tobacco products on the Essix → Erford → Ossnobrück → Zwackau chain. The two residential centres met all recorded goods demand during the last hour.
* **9 Gigantes.** Bochom and Innsbrück feed jewellery into Gronewald. Another ship delivers wood and jewellery to Grez. Grez met all residential demand but consumed about 518 t more food and 441 t more tobacco products than local output during that hour. Full demand satisfaction can conceal falling stocks.
* **Maximus.** All eleven active routes deliver to Abemsberg. Lasca and Roll Off duplicate the Argenhall food run. Nova and one Brilania duplicate the Barlin and Bielachen circuit. The original format has three entries per stop. That alone does not establish a 100 t per-good limit.

## External trade

Active sell offers below are gold per tonne. Parentheses give a nonzero amount kept locally in tonnes, rounded. Every other reserve was zero. There were no active buy offers in these snapshots.

| Settlement | Offers |
|---|---|
| Pares | Ore 44, iron 64, tobacco products 49, alcohol 39, jewellery 625, tools 95, wood 20, bricks 30 |
| Meinz | Spices 29, clothes 100 |
| Prahag | Bricks 25 |
| Grez | Ore 50, iron 70, spices 35 (529), cocoa 30 (506), tools 95, wood 20, bricks 30 |
| Argenhall | Ore 45, iron 65, tools 90 (127) |
| Abemsberg | Tools 104 (30) |
| Uhlburg and Avenaria | Bricks 32 each |
| Barlin | Food 18 (104) |

In the last hour Monsterland Kontor earned 83,967 gold, including 43,222 from free traders. Meinz sold 532 t of clothes for 53,200 and 140 t of spices for 4,060. Pares sold 40 t of ore, 170 t of iron, 108 t of tobacco products and 225 t of alcohol. Three older quarter-hour samples show roughly 67 t of jewellery sold for about 41,850 gold, with none attributed to free traders. Grez sold 288 t of spices for 10,080 gold in the last hour.

All four residential cities displayed 35% aristocrat tax. Disseldorf and Abemsberg displayed 36% merchant tax, Grez 32%. Grez settlers had a stored rate of 179, displayed as 44% after integer division by four. Open1602 resets an empty class to 128 (32%). Pioneer and citizen targets come from the interview.

## Blue in 9 Gigantes

The player describes two invasions, all but seven cocoa farms destroyed and retaliation to remove nearby bases while allowing the distant capital to survive. The session logs do not preserve a battle replay.

| Game time | Surviving evidence |
|---|---|
| 09:34:23–09:44:29 | Blue broke trade and declared war. The player offered peace and trade. Blue offered peace at 09:44:23. A declaration against Blue followed six seconds later. An attack order can produce it automatically. |
| 09:50–10:37 | Yellow also declared war, offered peace and declared again. |
| 11:45–12:15 | Grez booked roughly 78 t of cannons for construction. 35 surviving tower timers cluster around 12:00–12:01. Timers also update on firing. |
| 12:37–13:08 | Gronewald last recorded building damage at 12:37, with three tower timers around 12:46. Grez last took building damage at 13:04. The surviving cannoneer last fired at 13:07. |
| 14:26–14:28 | Lemburg last recorded building damage at 14:26:35. The player offered Blue peace at 14:28:29 and trade a second later. |
| 15:09–18:24 | Further trade cancellations and offers. At save time peace and trade were signed and Blue had offered an alliance. |

Campaign totals across all opponents were 100 soldiers killed, 14 lost, 53 ships sunk and one lost for the player. Blue's totals were 14, 96, zero and 52 respectively. These counters cannot assign every loss to this pairing. Soldiers aboard sinking ships count and voluntary disbandment does not. Blue retained one small merchant ship and Lemburg. The player retained 42 towers in Grez, three in Gronewald and one cannoneer. Grez held 1,700 t of cannons, 1,646 t of tools, 2,050 t of wood and 896 t of bricks.
