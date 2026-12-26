# Playing the bench maps yourself

Prepared 26 December 2026; seed 17 played to minute 150 the same day. The [interview](playbook.md) and the three late saves show the player's goal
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

**To test:** a wood colony with five foresters right at the start (also in the [playbook](playbook.md)), and tools early
enough to sell some. One game on one map is no proof.
