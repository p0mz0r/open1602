# Two collapses on seed 17

**Phase 900.** Seat 1's capital ran short of cloth and alcohol before Aggressor 3 destroyed its only colony. Lost imports, falling taxes and defensive recruitment turned the shortage into a cash crisis. The city still cost 489/min against 91 tax at the end. There is no evidence for a permanent mine hold or an ore colony financed in debt.

**Phase 600.** Conqueror 0 razed Trader 7's sole settlement and later sank its ship. Aggressor 1 resettled the site. Industrialist 3 planned trade with the victim and did not attack it.

## Reproduction and reading the tables

[Final checks](final.md) frozen binary from 5951561a, unchanged engine and tool through c2ddda2d. Used the same environment as run.ps1, which itself clears the log flag. Ran the following serially with direct stdout and stderr file redirection, changing only the sample interval and output paths from the original benches.

```powershell
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$env:O1602_AI_LOG = '1'
foreach ($p in 900,600) {
    $s = "s17-m600-p$p-i1"
    Start-Process -Wait -WindowStyle Hidden C:\tmp\industrialist-final\bin\o1602-tool.exe -ArgumentList "bench --players 5 --seed 17 --minutes 600 --period 5 --level 2 --ai open1602 --ai-phase $p --per-player --industrialists 1 --out $s.o1602" -RedirectStandardOutput "$s.out" -RedirectStandardError "$s.err"
    (Get-FileHash "$s.o1602").Hash
}
```

Both exited 0 and matched the original saves byte for byte.

| Phase | End save SHA-256 |
|---|---|
| 900 | `339D4CD1EA9DA6F8DF82285C96998136FACB14ECCE65404D2F39856AFDBF7209` |
| 600 | `2A0D533D8A04412FD5161ADE6789BCCC17403ECED7881A410EA4E74503020BD3` |

L numbers refer to the phase's stderr, one-based, including food lines. [Selected lines](../../measurements/industrialist-collapse/events.txt) retain those numbers. CSVs give all five-minute stdout samples and matching ten-minute AI track lines where available. Net = tax − city running costs − military upkeep, before trade and one-offs (ai_planner.cpp:989–1042). Army costs include trainees, cargo soldiers and towers (missions.cpp:435–472). At minute 250 in phase 900, net uses the AI tick's civil +624 (L20737), three more than the adjacent stdout snapshot. Blank means unobserved. Sales and buys are smoothed rates, not cash paid in the interval (tools/o1602-tool/bench.cpp:180–207). Simulation sources below are under engine/sim/src, AI files in its ai subdirectory.

## Phase 900 · Industrialist 1

[Five-minute data](../../measurements/industrialist-collapse/p900-seat1.csv). The 30-minute peak of 865 misses 901 at minute 320. Both are sampled maxima.

| Min | Cities | Residents | Gold | Tax | City costs | Military | Net | Sales | Buys |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | 1 | 38 | 5086 | 73 | 95 | 0 | -22 | 0 | 58 |
| 60 | 1 | 156 | 637 | 244 | 170 | 0 | 74 | 35 | 140 |
| 90 | 1 | 172 | 608 | 269 | 235 | 0 | 34 | 10 | 66 |
| 120 | 1 | 172 | 1157 | 269 | 190 | 0 | 79 | 21 | 23 |
| 150 | 1 | 172 | 1022 | 269 | 255 | 0 | 14 | 48 | 29 |
| 180 | 1 | 173 | 186 | 332 | 375 | 0 | -43 | 113 | 84 |
| 210 | 1 | 326 | 1696 | 745 | 480 | 0 | 265 | 167 | 114 |
| 240 | 1 | 509 | 3390 | 1219 | 625 | 20 | 574 | 132 | 425 |
| 250 | 1 | 527 | 3080 | 1266 | 645 | 45 | 579 | 126 | 450 |
| 270 | 2 | 583 | 3383 | 1394 | 790 | 53 | 551 | 222 | 455 |
| 300 | 2 | 805 | 3756 | 1866 | 924 | 107 | 835 | 253 | 771 |
| 320 | 2 | 901 | 2261 | 1987 | 1079 | 157 | 751 | 188 | 941 |
| 330 | 2 | 865 | 5160 | 1575 | 1093 | 185 | 297 | 359 | 819 |
| 340 | 2 | 762 | 6388 | 1351 | 889 | 255 | 207 | 338 | 582 |
| 350 | 1 | 637 | 4539 | 1087 | 869 | 269 | -51 | 359 | 583 |
| 360 | 1 | 425 | 2020 | 868 | 884 | 269 | -285 | 226 | 424 |
| 370 | 1 | 345 | 1078 | 698 | 879 | 269 | -450 | 411 | 366 |
| 380 | 1 | 481 | 1198 | 981 | 849 | 269 | -137 | 369 | 225 |
| 390 | 1 | 317 | -3983 | 647 | 679 | 101 | -133 | 189 | 115 |
| 400 | 1 | 234 | -3928 | 437 | 674 | 40 | -277 | 204 | 59 |
| 410 | 1 | 186 | -6633 | 344 | 634 | 35 | -325 | 110 | 30 |
| 420 | 1 | 137 | -6291 | 260 | 719 | 35 | -494 | 243 | 15 |
| 450 | 1 | 105 | -16569 | 196 | 589 | 20 | -413 | 32 | 1 |
| 480 | 1 | 83 | -26712 | 151 | 449 | 20 | -318 | 5 | 0 |
| 510 | 1 | 72 | -36451 | 128 | 449 | 20 | -341 | 14 | 0 |
| 540 | 1 | 63 | -46886 | 110 | 459 | 20 | -369 | 10 | 0 |
| 570 | 1 | 57 | -57723 | 97 | 469 | 20 | -392 | 6 | 0 |
| 600 | 1 | 54 | -67711 | 91 | 489 | 20 | -418 | 51 | 0 |

### What failed, in order

* **The mine wait ended.** Seat 1 founded 22/0 at 643 s (L696). The ship-only sorter ranks land, quarry and ore (ai_settle.cpp:294–331). The 172-person plateau includes repeated material and affordability failures for 22401 (L5040, 5253, 6697, 8816). The planner can lock ascents and stop district work while that mine waits (ai_planner.cpp:530–537, 2616–2626, 2881–2892). The material lock is on at 70 and 120 and off at 130 (L5413, 8727, 9565). Its reason is not logged. The mine went in at 7545 s, depleted at 11087 s and 22405 followed at 13299 s (L9233, 13505, 17532). There was no second city to hold during the plateau. The capital then grew to 764 by minute 320 (L28855).
* **Expansion was solvent.** At 15000 s gold was 3080 and net +579. The plan picked tobacco field 46 ahead of ore 2 and founded 15/0 at 15268 s (L20736–37, 20839–49, 21189–91, engine/assets/include/o1602/assets/game_data.hpp:29,60). The B1 shortage exception did not fund an early ore colony (ai_settle.cpp:2028–38, 2150–66). The supplier path requires a tool-buying capital without a vein or owned mine (ai_planner.cpp:2634–76). At minute 330 the colony had 144 residents and net civil +58, made cloth, and showed no local tobacco output in that window (L30234). A crop goal is no guarantee of production.
* **Growth outran dependable imports before war.** At 300 the capital's alcohol and cloth ratios were both 128/128. At 310 both stocks were zero and ratios 59 and 29. At 320 class 3 satisfaction was 103 (L26218, 27414, 28855). Cloth output was only 320 plus 544 inbound in that ten-minute window, against 1346 used at 300. Ship 11 was sent for 17 t of colony cloth and turned back for danger (L27780, 28439, ai_logistics.cpp:1417). Earlier cloth, alcohol and tobacco assignments appear at L22711, 22751, 25668. These are orders, not receipts. The log combines purchases and freight in inbound quantities (ai_core.cpp:220–30). Growth depends on the selected populated capital, food and nonnegative net, with a restricted satellite fallback (ai_planner.cpp:2678–2746). This does not guarantee continued consumer supply.
* **Seat 3 destroyed the supplier.** The Aggressor targeted 15/0 and declared surprise conquest at 19754 s, landing three against no soldiers or towers there (L29747, 30082–85). Houses fell to one (L31614–32018). At 20508 s its war freed island 15. Trader 7 founded there at 20762 s (L32052, 32496, 33293). A freed island credits soldiers present, distinct from ownership (ai_core.cpp:1224–33). Seat 1 retained 22/0. It neither declared nor joined an offensive war. Slice A limits its own level-2 targets and B2 exempts attacks on it (ai_strategy.cpp:695–711, 745–760).
* **Defense and shortages consumed the margin.** Recruitment continued through 20448 s while cash was positive, from 11 to 19 in the army log, even above budget (L28745, 30108–31920, last upkeep 255 + 14 against budget 173). Intruders allow emergency recruits beyond budget (ai_military.cpp:993–998). At 340, 424 class-3 residents had satisfaction 92. At 360 none remained in that class, 411 class-2 residents had 58, and food was fully supplied while tobacco/alcohol/cloth ratios were 0/3/33 (L31658, 34394). Satisfaction at or below 107 puts a house on the decline path (houses.cpp:735–765). Plagues around minutes 247, 301, 337 and 390 and fires around 297, 339 and 350–355 aggravated the losses, including two lost houses during the last fire cluster (L20491–20531, 25917–66, 26529–609, 31240–408, 31584–32005, 33274–33947, 38289–38546). They cleared. The supply gaps persisted.
* **Debt came in waves.** At 360 civil was −16, military 269, smoothed trade −198. First negative strategy sample at 22003 s (366:43), another at 22043, positive at 370, negative at 22363, positive at 375–385, then negative from 23163 s (386:03) onward (L34393, 35301, 35367, 36135, 37890, ai_strategy.cpp:254–273). These are observations every 40 s, not exact transaction times. At 380 taxes still covered city costs by 132 but military took 269. At 385 only 136 gold remained. Ships fetching cloth and tobacco had turned back again (L37663–37781).
* **Recovery cost money immediately.** Below −1000 with falling gold outside the war economy, 16 disbands took the army from 19 to 3 in 91 s. Logged cash fell from −1153 after the first to −4203 after the last (L38124–38451). The change includes other flows. The test allows a 30-minute payback and the command charges a lump sum except for spearmen (ai_military.cpp:844–880, military.cpp:234–236, engine/assets/include/o1602/assets/figure_table.hpp:187–191). By 400 there were zero field units but still 40 military upkeep, plus a 237 civil deficit. Seat 3 also attacked 22/0 from L38520, landed at 23824 s (L39158–64), then landed nine more at 24334 s against zero soldiers and eight towers (L40284–95). The latter parties died after a tower loss (L40383–40483). This pressure followed the cash break and continued to the final war review (L67052, 67748–49).

### Why it stayed in debt

The last build decision with a nonzero price was for iron at 21452 s (L34163). The last tool shipment plan at 20906 s priced the load at 1470 (L33045). At 360 the capital still made and imported tools, at 390 it held 1984 internal units of tools while tobacco and alcohol were empty (L34394, 38306). Supply plans continued even at deep debt (L58511–13). Their costs are estimates (ai_logistics.cpp:1942–59). Actual purchases are cash-limited (trader.cpp:174–183, ships.cpp:1964–71, 2025–34), and past purchases decay (simulation.cpp:1401–02). A positive construction bill fails without cash (construction.cpp:1145,1342). There is no general production or repair shutdown. Ship repair uses yard materials (shipyards.cpp:69–92,224–33). At 520 the city still made 608 food and 256 cloth with food stock 4756 and 264 consumed, but had no alcohol or tobacco, and tax 122 against cost 459 (L56544).

* The normal broke test is negative cash or falling operating income under 2000 gold. A qualifying war economy tolerates down to −2000 (ai_strategy.cpp:61–64,497–517). It stops starting wars and ends an owned war plan (634–670,747), but cannot end the attacker's plan. The computer retires without city and ship. The −1001 bankruptcy counter is human-only (simulation.cpp:1422–44). Debt does not transfer a city.
* The strategy calls restructure when broke, but below −5000 it protects home, largest and essential suppliers (ai_strategy.cpp:386–390,413–494). By then there was only home. Emergency tax increases require sustainable satisfaction (ai_planner.cpp:489–523). Negative net also closes district expansion.
* Nine full producers switched off at 23315 s, two were torn down at −5038 and two unused public buildings went around −10000 (L38128, 40070–71, 42908–32). Further cuts continued (L49350, 55641). The rules protect needed wares, farms, recent sales and the food chain, and public buildings while their classes remain (ai_planner.cpp:32–35,694–799,818–872,930–944). At 600 the city still made 2712 food against 204 consumed, with a net deficit of 418 before sales of 51 (L67878–79). The remaining tax base could not carry the remaining buildings. This is a fiscal spiral driven by lost supply and population, with upkeep continuing even after purchases stop.

## Phase 600 · Trader 7

[Five-minute data](../../measurements/industrialist-collapse/p600-seat7.csv). The 30-minute sample peaked at 208, the five-minute sample at 209. The disaster log briefly shows 225 (L18016).

| Min | Cities | Residents | Gold | Tax | City costs | Military | Net | Sales | Buys |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | 1 | 64 | 2644 | 112 | 105 | 0 | 7 | 0 | 114 |
| 60 | 1 | 137 | 1218 | 221 | 140 | 0 | 81 | 48 | 88 |
| 90 | 1 | 172 | 681 | 269 | 220 | 0 | 49 | 11 | 59 |
| 120 | 1 | 172 | 1111 | 360 | 295 | 0 | 65 | 4 | 31 |
| 150 | 1 | 192 | 615 | 402 | 400 | 0 | 2 | 23 | 45 |
| 180 | 1 | 204 | 805 | 427 | 450 | 0 | -23 | 68 | 14 |
| 200 | 1 | 208 | 1779 | 437 | 470 | 0 | -33 | 118 | 24 |
| 210 | 1 | 208 | 5 | 437 | 540 | 0 | -103 | 127 | 27 |
| 220 | 1 | 209 | 589 | 440 | 605 | 0 | -165 | 175 | 14 |
| 230 | 1 | 194 | -300 | 429 | 475 | 0 | -46 | 117 | 7 |
| 240 | 0 | 0 | -265 | 0 | 0 | 0 | 0 | 59 | 3 |
| 310 | 0 | 0 | -265 | 0 | 0 | 0 | 0 | 0 | 0 |
| 600 | 0 | 0 | -265 | 0 | 0 |  |  | 0 | 0 |

* Seat 7 founded only 20/0 at 73 s (L55,60). It had already dipped into debt at 9433 s (L11383). At 200 minutes it had 1779 gold but negative net. A small yard decision at 12009 s reserved 1100 with listed upkeep 100 (L15622–26, game_data.hpp:460). City costs rose from 470 to 560 by 205. Cash bounced from 5 at 210 to 589 at 220 (L16592,17753). It had no units, castle or landing defenses.
* Conqueror 0 declared at 13157 s with nine soldiers, strength 13 vs 2, and immediately targeted 20/0 (L177,17602–04, ai_strategy.cpp:755–821). A plague started after declaration, reached five cases without a doctor and cleared by 13632 s (L18016–18582). Four soldiers landed at 13460 s against zero soldiers and towers (L18226–28). The markets fell, all four attackers were still ashore with six residents left, and only one house remained at 14253 s (L18699,19054,19116,19982–89). At 14266 s seat 0 logged the island freed and ended the war eleven seconds later because the target was gone (L20007,20052).
* There was no immediate transfer. The minute-14 landing follow-up says “city 5 owner 2” (L20064), but that is a vector position recorded at landing and read after removal compacts the vector (ai_military.cpp:5192–95,5269,5398–5400, world.cpp:611–12). At 240 minutes seat 2 held only 12/0 and nobody held 20/0 (L20192, stdout). The trader failed to rebuild for lack of gold at 14348 s (L20121), stayed at −265 and Aggressor 1 founded at the same coordinates at 15706 s (L702,22686,23257). Seat 0 sank ship 5 at 18813 s (L29156, ships.cpp:1085–87). That removes the ship-only route back (simulation.cpp:1422–29).
* Industrialist 3 founded on 13 and 18, sought tobacco from the trader and was a source for the trader's alcohol and food orders (L432,437,10737,15317,17014,19905). No declaration, allied entry, attack or landing by 3 against 7 appears. It finished with 693 + 144 people on 18 and 9 and 1125 gold (L66849–53). The off pool redeals characters including seats 0 and 7 ([final checks](final.md)). It cannot isolate indirect trade, site competition or timing effects. There is no evidence for a direct Industrialist cause.

## Smallest candidates to test, in order

1. **Protect supply before another ascent.** Reuse the material lock for an Industrialist capital with a persistent shortfall in current-class cloth or alcohol while relying on imports. Test a fully fed, profitable capital with failed cloth trips, then restore deliveries and require the lock to clear. Replay 900 and compare class losses, tax and cash at 320–400. Check the other phases for stalled growth.
2. **Limit emergency recruitment when defense is already above core.** Test applying the existing affordability check to above-core reinforcements when trade-adjusted income cannot pay the next unit. Keep immediate defense. Recreate an invaded satellite and solvent home, then check whether the colony or capital falls earlier, peak military cost, disband charges and minimum cash. A cheaper army that loses the home is a regression.
3. **Reduce surplus upkeep sooner.** Test the existing producer shutdown on excess food-chain capacity when stores are full and output persistently exceeds consumption, preserving a reserve and restart threshold. Use the minute-520 surplus, then interrupt supply and verify restart before hunger. Compare the late deficit and food ratio. This addresses persistence, not the initial attack.
4. **Trader control.** Test deferring the small yard when net is already negative and its upkeep deepens the deficit. Compare cash available for defense or refounding in phase 600 and fleet growth in peaceful games. Even perfect budgeting may leave an undefended city vulnerable. Do not change Industrialist war or ore rules on this evidence.

No behavior changed. No pre-existing phase-900 start matched. The frozen directory's t0, t1 and t1c hashes differ from a fresh one-minute phase-900 save (`6568F46A6E242C61…`), which still reports all five characters undealt. Forcing seat 1 then can change the other draws (ai_strategy.cpp:222–252). Skipped a Settler comparison. A controlled follow-up would fix the other four characters too and first verify that the Industrialist control reproduces the original trajectory.
