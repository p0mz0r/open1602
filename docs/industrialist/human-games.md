# Playing the bench maps yourself

Prepared 26 December 2026; seed 17 played to minute 150 the same day, seed 19 to about minute 230 by 27 December. The [interview](playbook.md) and the three late saves show the player's goal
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
