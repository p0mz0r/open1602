# Playing the bench maps yourself

Prepared 26 December 2026; seed 17 played to minute 150 the same day, seed 19 to minute 281 by 27 December. The [interview](playbook.md) and the three late saves show the player's goal
and finished cities, not the way there. Two early games on bench maps would show it on the same land the Industrialist gets.

**Play.** `powershell -ExecutionPolicy Bypass -File measurements\bench\play.ps1 -Seed 17` (or `19`); add `-Resume` to go on
from the newest kept save. Two to three hours of game time are enough, at any speed. Play as usual and note the why of big
decisions (gold low, stopped bricks because ...).

**What it does.** The person has the Industrialist's seat of the bench games (phase 0): seat 2 on seed 17, seat 3 on seed 19; one ship,
10,000 gold, level 2, four Improved computers. One minute of the game is already over. The script copies every autosave to
`C:\tmp\play-starts\seed<N>\` and puts the player's own `lastgame.o1602` back at the end. The autosave interval is the
game's setting (5 minutes on this machine). The person must quit the game normally for the last copy.

**Making the starts again.** Build the game (`-DO1602_BUILD_GAME=ON`, into `build/game`) and run
`o1602-tool bench --players 5 --seed 17 --minutes 1 --period 1 --level 2 --ai open1602 --ai-phase 0 --industrialists 1 --human-seat 2 (seed 19: 3) --out C:\tmp\play-starts\seed17-start.o1602`.
Do not pipe its output into `Select-Object -First`: that ends the tool before it saves.

The starts were made again on 26 December 2026 after the merge of `2820bfde`, because the seeds give other maps since
#1063; compare with [that bench](merge-2820.md).

**Limits.** The other computers' characters can differ from the bench games, and one of them may be an Industrialist too.
Two games are examples, not proof: take rules and thresholds from them and test those on the four seeds.

**Checked.** The seed 17 start loads and shows the ship and the gold; a changed `lastgame.o1602` was copied and the old one
came back unchanged. `-Resume` loaded the newest
of two kept saves. In the seed 17 game all 30 autosaves were copied.

## Seed 17, minutes 5 to 150

One human game against the Industrialist of the bench on the same seat (8 start phases, one city in all of them).

| Minute | Human: residents / gold / cities | Industrialist: residents, range of 8 games |
|---|---|---|
| 60 | 185 / 728 / 2 | 136–164 |
| 90 | 293 / 5,225 / 2 | 160–192 |
| 150 | 441 / 86 / 4 | 172–367 |

* **Two islands at once.** By the first save (minute 5) the human has the home (island 17) and a second Kontor on island
  13 with five foresters. In phase 0 the Industrialist settles island 16 and has one city at minute 150.
* **Order at home:** cloth by 15, quarry and stonemason by 20, ore mine and smelter by 45, toolmaker by 50. In phase 0
  the Industrialist has no ore mine, smelter or toolmaker at minute 150, but 1 to 8 t of tools from minute 60 on.
* **Low gold is no reason to stop:** 211 to 1,200 gold from minute 25 to 75, and building goes on.
* **Crops get islands of their own:** grain, mills and bakeries on island 0 from 95; tobacco on 13 from 120; spices on
  12 from 135. The home keeps mines, workshops and houses.
* **Goods before houses:** 53 houses from minute 90 to 150. The first citizens come at 140, after food, tobacco goods and
  a tavern and school are there.

**What the player says about it:**

* The gold between 75 and 90 came mostly from selling tools and alcohol, the wares the computers asked for most. The
  player thought this made them bankrupt. It did not: they held 400 to 1,400 gold at minute 150, about as in the bench game.
* The ore mine ran dry and only a deep ore mine would have helped, so it was torn down (gone from minute 130) to save its
  costs. The Improved computers clear dry mines too.
* Citizens waited until there was gold and a stock of the goods they want. The aim is full satisfaction, and then taxes
  as high as they go.

**To test:** tools early enough to sell some. A wood colony right at the start was tested and not merged
([report](wood-colony.md)). One game on one map is no proof.

## Seed 19, minutes 5 to 230

Same seat as in the bench (seat 3), 46 autosaves counted as 5 minutes each. The Industrialist's ranges are from nine bench games with other
start phases. Taxes and costs are from running single saves on for three minutes without orders.

| Minute | Human: residents / gold / cities | Industrialist: residents | Industrialist: cities |
|---|---|---|---|
| 60 | 200 / 180 / 2 | 104–157 | 1–2 |
| 120 | 415 / 660 / 4 | 140–204 | 1–2 |
| 180 | 700 / 13,938 / 5 | 204–329 | 1–2 |
| 230 (Industrialist: 240) | 989 / 39,372 / 5 | 243–533 | 1–3 |

* **Makes instead of buys.** Purchases are 0 to 7 gold a minute in most samples from minute 90 on (56 at 120). The Industrialist pays 168 to 606
  at minute 240.
* **Higher running costs, higher taxes.** At minute 60: costs 385 and taxes 442 a minute, against 115–185 and 165–245.
  The tax rates per class are the same later on; at minute 60 the human's settlers already pay 180, the Industrialist's 132.
* **Few houses, moved up.** 60 houses from minute 90 to 165 while the residents go from 324 to 626; 70 from minute 175 on.
* **The same start as on seed 17.** Two islands by minute 5, five foresters on the second one and never more. Cloth by 20,
  quarry and stonemason by 25, wine by 30, ore mine by 45, smelter and toolmaker by 50, tobacco from 80, spices from 90, grain from 135.
* **No castle and no soldier.** The computers' first castles: Conqueror by minute 135, Industrialist by 185, Trader by 200, Aggressor by 225.

**What the player says about it:**

* Being the supplier of the computers was the defence. (In the code this holds only in part: a trade treaty makes a partner
  for the Trader and the Industrialist, and trade lifts the mood of the others, but the Aggressor leaves trade out when it
  picks the target of a surprise raid. The player's game had one Aggressor.)
* More houses need more of every good at once, which competes for building material and for attention. So the
  houses move up quarter by quarter instead.
* Houses stay inside the range of the chapel; the church widened it, and new houses followed.
* With little gold left: tools are cheaper to make than to buy; a chapel pays back quickly through the taxes of the houses
  that move up; a larger Kontor gives storage without running costs.
* The jumps in gold are sales of tools, spices and alcohol. Offered at the own Kontor slightly below what the computers pay,
  the computers fetch them and the own ships stay free.
* The capital is the island with the most land, the others were picked by the goods they can grow.
* The cannon foundry (minute 210) armed a merchant ship against a pirate; there was no fight.

**To test:** offers of surplus goods at the own Kontor just below the usual buying price; buying less by making more.

## Seed 19, minutes 231 to 281

Same game, seat 3 (`aggressor` lists seats 0, 1, 2 and 7 as computers). Ten new autosaves (`20261227-195133` to `-214014`) and the last old one. The
AI log's clock puts them 300 game seconds apart, from second 13,841 to 16,841. Taxes, costs and purchases: first minute of a run without orders.

| Minute | Residents (citizens / merchants) | Houses, of them merchants | Gold | Taxes | Running costs | Built or changed since the last save |
|---|---|---|---|---|---|---|
| 231 | 989 (959 / 0, 30 settlers) | 70, 0 | 39,372 | 2,428 | 1,740 | |
| 236 | 1,028 (1,019 / 0, 9 settlers) | 70, 0 | 43,328 | 2,525 | 1,895 | one more tavern, school and doctor; cocoa on the ship route |
| 241 | 1,050 (1,050 / 0) | 70, 0 | 48,478 | 2,570 | 1,895 | nothing |
| 246 | 1,050 | 70, 0 | 50,417 | 2,570 | 2,030 | third cocoa farm, two tobacco farms, a tobacco workshop, a market; offers withdrawn |
| 251 | 1,050 | 70, 0 | 51,285 | 2,570 | 2,145 | three vineyards, a market |
| 256 | 1,088 (975 / 113) | 70, 5 | 54,471 | 2,703 | 2,205 | **bathhouse** |
| 261 | 1,175 (855 / 320) | 70, 13 | 54,578 | 2,918 | 2,285 | largest Kontor, third deep ore mine, a vineyard |
| 266 | 1,241 (750 / 491) | 70, 20 | 56,666 | 3,099 | 2,355 | two tobacco farms, a tobacco workshop, a palisade |
| 271 | 1,250 (750 / 500) | 70, 20 | 57,175 | 3,100 | 2,505 | building material locked; large shipyard for the small one; first large warship |
| 276 | 1,250 (750 / 500) | 70, 20 | 60,235 | 3,100 | 2,385 | second large warship |
| 281 | 1,260 (701 / 559) | 70, 23 | 63,319 | 3,201 | 2,385 | material unlocked; two more large warships |

* **Two stops.** 1,050 from 241 to 251: every house full of citizens, only the bathhouse missing. 1,250 from 271 to 276: the city's material lock is on.
* **No new house and no new city.** Still five cities, and all residents live on the capital. Four islands without houses cost 1,615 of the 2,385.

| Player | Residents 231 / 256 / 281 | Gold 231 / 256 / 281 | Cities 231 / 281 | At 281: taxes / costs / purchases |
|---|---|---|---|---|
| **Human (3)** | 989 / 1,088 / 1,260 | 39,372 / 54,471 / 63,319 | 5 / 5 | 3,201 / 2,385 / 0 |
| Trader (0) | 335 / 429 / 513 | 1,142 / 1,224 / 1,481 | 1 / 2 | 1,233 / 854 / 280 |
| Aggressor (1) | 436 / 562 / 756 | 2,115 / 920 / 1,086 | 2 / 3 | 1,477 / 1,225 / 245 |
| Conqueror (2) | 378 / 435 / 519 | 919 / 2,675 / 4,772 | 1 / 1 | 1,226 / 824 / 316 |
| Industrialist (7) | 527 / 577 / 561 | 2,559 / 1,355 / 1,173 | 1 / 3 | 1,152 / 714 / 415 |

**Goods.** Tons made on all islands / used by residents in the last ten minutes, then the capital's stock:

| Good | 231 | 251 (before the bathhouse) | 256 (first merchants) | 281 |
|---|---|---|---|---|
| Cocoa | 0 / 0, 0 t | 33 / 1, **30 t** | 40 / 1, **49 t** | 41 / 32, 94 t |
| Spices | 31 / 38, 39 t | 66 / 44, 58 t | 66 / 44, 69 t | 67 / 59, 104 t |
| Tobacco goods | 38 / 38, 123 t | 38 / 44, 51 t | 46 / 44, 51 t | 76 / 59, 74 t |
| Alcohol | 54 / 52, 48 t | 53 / 58, 44 t | 60 / 58, 39 t | 94 / 72, 90 t |
| Cloth | 96 / 59, 131 t | 74 / 65, 117 t | 65 / 65, 118 t | 95 / 79, 155 t |
| Food | 133 / 112, 124 t | 132 / 123, 119 t | 129 / 123, 120 t | 132 / 146, 141 t |

* **To citizens:** a fourth tavern, school and doctor (231 to 236); the last five settler houses had moved up by 241.
* **To merchants:** church, taverns, schools, doctors and full supply were there; only cocoa and the bathhouse were missing. While the houses rose, bricks
  fell to 3 t (261) and tools to 1 t (266). Under the lock both recovered (140 t and 33 t at 276).
* **Trade:** purchases 0 throughout. Offers at the own Kontor until 241: tobacco goods at 65 (keep 30 t), spices at 40 (keep 50), alcohol at 40, then 54
  (keep 50, then 75). Almost only tobacco goods sold, 41 to 54 t in ten minutes. From 246 there is no offer. Sales, worked back from the game's
  fading counter: about 5,300 gold between 231 and 256, 1,800 of it after 251 for bricks and wood the player sold to the Industrialist; none after 256.
* **Reserve:** 39,000 to 63,000 gold, 23 to 27 minutes of running costs. No sample falls. Near zero only early: 180 at minute 60 and 274 at 100;
  never below 3,000 from 125 on.

**The capital against the collapsed ones** (gold a minute, all cities; smaller human sizes from older saves, run on for three minutes):

| | Residents | Taxes | Costs | Costs per tax | Costs / taxes per resident | Purchases | Gold |
|---|---|---|---|---|---|---|---|
| Collapsed Industrialist (collapses-13) | 467 | 1,101 | 1,144 | 1.04 | 2.45 / 2.36 | one to three goods | about 1,000 |
| Human, minute 126 to 136 | 473 | 1,062 | 865–890 | 0.81–0.84 | 1.83–1.88 / 2.25 | 20–40 | 3,700–5,100 |
| Human, minute 146 | 543 | 1,252 | 970 | 0.77 | 1.79 / 2.31 | 10 | 6,600 |
| Human, minute 281 | 1,287 | 3,201 | 2,385 | 0.75 | 1.85 / 2.49 | 0 | 64,000 |

**Defence.** No soldier, castle or tower in any save; one palisade on the tobacco island. No landing seen: no building lost, no damage from a computer. Peace and trade treaties with all four computers.
* The cannon foundry runs on: 19 t in store at 231, 43 t at 266, 0 at 281, when four large warships carry 14 cannons each.
* The pirates declared war on this seat about every eleven minutes (232, 242, 253, 265). Peace came back each time after some player's ship had
  surrendered; the saves hold no sign of a payment. At 271 this seat opened war on them; by 281 all
  their ships were gone (six sunk). Two of its own merchant ships went between 266 and 281; the player sank one of them itself, because a
  warship had taken over its route.

**Conclusions**

* **The gain is per house, not per head.** A merchant pays about as much as a citizen (2.53 against 2.45), but a house holds 25 instead of 15.
* **It has barely paid so far.** From 241 to 281 taxes rose by 631 and running costs by 490, and about 300 gold a minute of sales ended. 47 houses can still rise.
* **At the collapsed ones' size the margin was small too.** The difference is about 0.6 gold less cost per resident, hardly any purchases and a few thousand gold.
* **The Industrialist (7) lived on this seller.** It makes no tobacco goods. Its ships brought 48 t (236) and 40 t (241) in ten minutes, 10 t after the
  offers ended, then none; its stock went from 48 t to 0 by 266. It also makes only 9 of the 30 t of alcohol it uses and was out by 251, with 3,466 gold in
  hand, so sellers were missing, not gold. Its capital's taxes fell from 1,328 to 938. That its ships loaded at this seat fits time and amount; the log does not name the seller.

**What the player says about it:**

* The offers were withdrawn to save the goods for the coming merchants.
* The bricks and wood were sold to the Industrialist out of kindness, not for the gold.
* The building material was locked so that houses would not rise, use more and suddenly run the city out of food or alcohol. A short lock
  also kept the material for the large shipyard.
* One merchant ship was sunk by its owner, as the large warship replaced it. For the player that is the best ship: large hold, 14
  cannons, fast. It has 8 holds in this game, the original's value. A normal new game gives it 6 and the large merchant ship 8
  (`Rules::large_ship_holds`), but these starts come from `o1602-tool bench`, which sets the rule without applying its values.
* The gold is not saved for anything. It piles up while the economy is kept in balance.

**Rules to try:**

| Rule | Evidence | How sure |
|---|---|---|
| 1. A good that is bought gets its own production, before the gold goes elsewhere; gold alone does not help when the seller stops | the Industrialist (7) ran out of alcohol with 3,466 gold in hand | high for this game, untested as a cure for collapses |
| 2. The next class's good first, its public building last | cocoa from about 236, 30 t in store before the bathhouse; the offers withdrawn for it on purpose | medium |
| 3. Lock the rise while a good is short or its stock falls, and open it again with a surplus | the player's own reason for the lock at 268 | medium; a stricter form, all goods from home first, [cost 40 % of the residents](own-goods.md) |
| 4. A large warship on a supply route needs no escort | the player's practice; computers' supply ships often wait because they do not outgun a danger | low, not measured |

**Not determined:** who bought what at which price; what was built and torn down between two saves. One game is an example, not proof.

## Seed 19, minutes 281 to 306 (end of the game)

Five more autosaves (`20261227-222359` to `-223400`), read the same way. The player ended the game after the last one.

| Minute | Residents (citizens / merchants) | Houses, of them merchants | Gold | Taxes | Running costs | Food made / used in ten minutes, stock |
|---|---|---|---|---|---|---|
| 281 | 1,260 (701 / 559) | 70, 23 | 63,319 | 3,201 | 2,385 | 132 / 146, 141 t |
| 286 | 1,395 (508 / 887) | 70, 36 | 61,244 | 3,526 | 2,380 | 131 / 149, 134 t |
| 291 | 1,460 (435 / 1,025) | 70, 41 | 66,186 | 3,659 | 2,535 | 130 / 159, 115 t |
| 296 | 1,491 (375 / 1,116) | 70, 45 | 71,967 | 3,758 | 2,550 | 126 / 169, 71 t |
| 301 | 1,504 (345 / 1,159) | 70, 47 | 78,268 | 3,812 | 2,430 | 129 / 173, 46 t |
| 306 | 1,560 (285 / 1,275) | 70, 51 | 85,102 | 3,933 | 2,430 | 130 / 177, 27 t |

* **Growth from the same 70 houses.** 28 more became merchants. Taxes rose by 732, running costs by 45: this is where the merchants paid off,
  after the first 23 had barely covered their preparation (section above).
* **Built:** a fourth cocoa farm (by 291), paved roads in the capital, a fifth large warship. No house, no new island, no purchase, no offer.
* **Food was running out.** Production stood still at about 130 t while use rose to 177 t. The stock lost about 4 t a minute at the end, so it would have
  been empty about six minutes after the last save. Cocoa (56 made, 73 used, 47 t left) and spices (67 / 79, 75 t) were also short, but with more time.
  The game ran with the original's values for grain farms and bakeries (1 t instead of the rule's 2), because of the bench tool; a normal new game makes more bread.
* **Wood was at 0 to 4 t** in the capital from 286 on; the houses kept rising, but more slowly.
* **Pirates:** the player's peace was bought at minute 284 and war was back at 293. Two more pirate ships sunk, no further ship lost.

**All players at minute 306:**

| Player | Residents 281 / 306 | Gold 281 / 306 | Taxes / running costs / purchases at 306 |
|---|---|---|---|
| **Human (3)** | 1,260 / 1,560 | 63,319 / 85,102 | 3,933 / 2,430 / 0 |
| Trader (0) | 513 / 595 | 1,481 / 1,221 | 1,228 / 829 / 453 |
| Aggressor (1) | 756 / 914 | 1,086 / 146 | 1,926 / 1,704 / 205 |
| Conqueror (2) | 519 / 591 | 4,772 / 3,331 | 1,413 / 934 / 530 |
| Industrialist (7) | 561 / 619 | 1,173 / 3,172 | 1,272 / 1,009 / 371 |

**The Industrialist's three islands at 306** (the reason for its small capital is still open, the second city is a gap in the "one capital first" rule):

| Island | Houses | Residents 281 / 306 | Taxes / costs at 281 | Taxes / costs at 306 | Tobacco goods, alcohol |
|---|---|---|---|---|---|
| 9, capital | 40, "wanted 40" | 459 / 463 | 938 / 434 | 948 / 444 | no tobacco goods made; 8 t of alcohol in ten minutes, all used; none of either in stock |
| 11, second city | 24, then 32 | 102 / 156 | 212 / 130 | 325 / 410 | none made |
| 6, spices and cotton | 0 | 0 | 0 / 150 | 0 / 150 | none made |

* The capital rose to 533 when a little tobacco arrived (286) and fell back without it.
* The second city went from a gain of 82 to a loss of 85 a minute, and its new production is food, cloth, tools and cocoa. The capital lacks tobacco goods and has too little alcohol.

**Rule to try, added to those above:** before letting houses rise, compare what they will use with what is made, food included. Even the player's city missed this for
25 minutes; the stock hid it.

**What the player says about it:** the falling food went unnoticed. The answer would have been much more production on the grain island, but wood was a bottleneck as well.

## Seed 20

Seat 1, 28–29 December. Start at minute 1, then 68 saves from 6.014 to 335.924 by the saved game clock.
No backwards step across the breaks. Count 116.014 and 116.064 once, using the latter. The last row rounds to 336.
[Four new games on the same seat, decisions and rules to test](seed-20-comparison.md).

| Minute | Pioneers / settlers / citizens / merchants | Gold | Taxes / building costs per minute | What changed |
|---|---|---|---|---|
| 6 | 0 / 0 / 0 / 0 | 9,864 | 0 / 15 | One empty Kontor on 18 |
| 11 | 0 / 0 / 0 / 0 | 7,904 | 0 / 70 | Capital on 20, five foresters on 22 |
| 31 | 14 / 38 / 0 / 0 | 334 | 85 / 145 | Cloth, chapel, fishing and bricks |
| 51 | 24 / 85 / 0 / 0 | 283 | 176 / 195 | Rum on 18, none yet at home |
| 56 | 29 / 105 / 0 / 0 | 94 | 277 / 200 | 7 t of alcohol at home, settlers taxed at 45% |
| 61 | 21 / 132 / 0 / 0 | 9 | 317 / 205 | Building materials locked, 2 t of food |
| 81 | 32 / 135 / 0 / 0 | 186 | 347 / 320 | Making tools, lock off, 1 t of tools in store |
| 91 | 5 / 210 / 0 / 0 | 89 | 451 / 460 | Small shipyard |
| 111 | 0 / 264 / 0 / 0 | 5,803 | 556 / 440 | Fourth Kontor on 10 |
| 141 | 2 / 312 / 0 / 0 | 2,556 | 661 / 715 | Grain on 8, 54 houses at home |
| 146 | 1 / 294 / 44 / 0 | 1,069 | 710 / 885 | School and tavern |
| 186 | 0 / 144 / 449 / 0 | 7,486 | 1,402 / 915 | Cotton and cloth on 13, materials locked |
| 191 | 0 / 144 / 450 / 0 | 5,968 | 1,405 / 1,020 | First deep mine |
| 246 | 0 / 120 / 525 / 0 | 77 | 1,537 / 1,570 | Castle, seven towers at home, cocoa farm on 13 |
| 281 | 0 / 45 / 675 / 41 | 4,491 | 1,839 / 1,795 | Bathhouse and first merchants |
| 321 | 0 / 42 / 384 / 550 | 21,521 | 2,419 / 1,845 | Three cannoneers on 17 |
| 336 | 0 / 42 / 390 / 550 | 30,859 | 2,433 / 1,855 | Six islands, 55 houses, large yard, five ships |

Buildings below are first seen **by** the minute given. Output is the first minute interval with production in the goods ledger
(79 means between 79 and 80). Taxes and costs use the latest closed city samples, summed over all islands, excluding
trade, ships and troops. The player tolerated low cash with a positive balance. There were exceptions even before military costs.

* **Opening.** The one small merchant ship starts with 50 t each of tools and wood and 10 t of food. Wood from 22 by 10,
  on a route to 20 by 16. Two markets and eight houses by 16. Two sheep farms, weaving hut, third market and chapel by 21
  (wool 18, cloth 20). Two fishers, quarry and two masons by 31 (food 28, bricks 31). Third and fourth fishers by 61 and 66.
* **Alcohol for taxes.** The player remembers claiming 18 for tobacco and alcohol. Only sugar and rum appear there.
  Two plantations by 46, distillery by 51 (sugar 47, alcohol 48). The wood ship includes 18 by 46. Alcohol lands in minute 51.
  The settler rate changes from 132 to 180 (33 to 45%) between 51 and 56. Pioneers pay 48% by 21.
* **Tools.** 123 settlers at 58 unlock mining and the small yard. The lock holds at 132 settlers through 76.
  The mine stands by 76, smelter and first smith by 81 (ore 76, iron 78, tools 79), second smith by 86.
  The shallow mine last produces in 156 and is gone by 161. Tools stop after 160. The second deep mine stands by 196,
  ore resumes in 187 and tools in 189. Another smelter and a cannon foundry by 201 (cannons 199).
* **New settlement near two hours.** On 10 a market by 111, two tobacco plantations and two vineyards by 116,
  workshop and third vineyard by 121 (tobacco 116, tobacco goods 118, wine 119). At 116 the smiths have made 106 t,
  8 t remain at home and a ship carries 20 t of tools, 30 wood and 16 bricks. Tobacco grows to six plantations and three workshops by 271.
* **Food before citizens.** Food falls from 19 t at 96 to 4 at 131. Six cattle farms and three butchers at home by 131
  (meat 129). Four grain farms on 8 by 141, two mills and a bakery by 146 (grain 142, flour 143, bread 144).
  Two spice plantations on 22 by 151 (spices 152, first delivery 155), five by 236. Citizens pay 33% at 146 and 38% by 156.
* **Cloth before deep mining.** Cloth falls from 33 t at 151 to 8 at 181. Two cotton plantations on 13 by 181,
  weaving mill by 186 (raw fibre 183, cloth 184), four plantations and two mills by 201. First cocoa farm by 241,
  output in 251, delivery in 260, three farms by 286. Merchants pay 36% by 286. Third grain mill and second bakery by 296.
* **Trade.** At home buy tools at 90 up to 50 t by 21, again up to 60 by 56. Bid 105 at 171, 85 at 176, off by 186.
  Offer bricks at 30 keeping none by 41, alcohol at 56 then 55 keeping 15 t by 71, tools at 97 keeping 60 by 231.
  First recorded home sales in 40, 84 and 229 respectively. Through the end, 153 t of bricks bring 4,590 gold,
  167 t of alcohol 9,185 and 121 t of tools 11,737 against 8,655 paid for 98 t of tools. **+3,082 on tools at home** before costs.
* **The player also sailed to buyers** with all three goods and says no ships were sold. Gold rises from 89 to 3,007
  from 91 to 96 with only 810 of home sales. On 20 a ship loads 8 t of tools and 20 of alcohol in the minutes ending
  92–93. Islands 14 and 19 buy 8 and 12 in total by 96, and the new ship still has 8 alcohol. At 101 it carries 7 tools
  and 15 alcohol. Matching purchases on 19 and 14 by 104 bring 735 and 900. These are likely matches. Buyers' ledgers
  separate free traders but do not identify the other seller. The home figure excludes those trips.
* **End.** Still one residential city. The first large warship joins four small merchant ships by 331.
  Seven cannoneers stand on 17, the original rival city there is gone and the player has placed no Kontor there.
  Still at war with seat 0, at peace with 3 again, allied with 7. The last save establishes no victory condition.

**What the player says.** Before citizens, supply the present class and some of the next, each balance positive unless
the store is full. When close to an unlock, let just enough houses rise despite shortages. Keep industry until housing needs
the space. Relays need several Kontors per city. The [comparison](seed-20-comparison.md) checks those claims against the minute records.
