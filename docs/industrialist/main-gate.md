# Leaving the main stage earlier, and what the collapses are (2026-12-26)

**Not merged.** The Industrialist's city leaves its main stage earlier, but has no more residents at minute 150, 300 or
1,200. The code is only on the local branch `p0mz0r/main-gate` (`3f5f6a4b`). Two findings matter more than the change:

1. **The base's 6 collapses of 32 were a lucky draw.** The same build with other start phases has 11. Together 17 of 64.
2. **The sudden collapses are raids by two to four soldiers** on a city without soldiers. They hit every character.

## The change

A city left stage `kMain` with 170 settlers and 2,000 gold, or with 3,750 gold. In the logged games it waited there for
82 to 172 minutes with 130 to 190 residents. With the change an Industrialist's city moves on, through `kMain2` too, once
the citizens' goods are there and its income is positive. In eight logged games it left at minutes 100 to 154.
It then lacks the gold for tavern and school: at about 1,000 gold it often buys other buildings first.

## Results

32 games per column, seeds 17–20, five computers, 1,200 minutes, one Industrialist in each. "Base, other phases" is the
same program as the base with the start phases 75, 225, … 1,125 instead of 0, 150, … 1,050.

| Industrialist | Base | Base, other phases | Change |
|---|---|---|---|
| Collapsed, of 32 | 6 | 11 | 13 |
| In debt at the end | 6 | 9 | 10 |
| Residents, minute 60 | 131 | 133 | 131 |
| Residents, minute 150 | 188 | 198 | 189 |
| Residents, minute 300 | 509 | 580 | 532 |
| Residents, minute 600 | 755 | 894 | 686 |
| Residents, minute 1,200 | 930 | 890 | 787 |
| Collapsed, all 160 computers | 30 | 38 | 35 |

Against the 17 of 64 of both base sets, 13 of 32 is 1.4 standard errors more, so the change is not shown to be harmful,
and it is not shown to help either.

**Consequence for the rule "no more than 6 of 32":** it is too strict and too noisy. The [wood colony](wood-colony.md)
(11 and 13) was judged against the lucky 6 as well; it still has no gain to set against its cost. The fall from 14 to 6 in
the [second merge](merge-2820.md) is partly luck. To tell 27 % from 40 % collapses reliably takes about 200 games per
build; 32 games only show large effects.

## What the collapses are

Five sudden falls were run again with the log, two of the base and three with the change. In all five, enemy soldiers
landed on a city whose player had no soldier at the 30-minute mark before.

| Game | Attacker | Soldiers landed | Residents |
|---|---|---|---|
| Base, seed 19, phase 450 | Aggressor, surprise raid | 4 | 467 → 150 in 9 minutes |
| Base, seed 20, phase 750 | Aggressor, surprise raid | 4 | 620 → 108 in 8 minutes |
| Change, seed 18, phase 300 | Aggressor, surprise raid | 2 | 275 → 58 in 16 minutes |
| Change, seed 18, phase 750 | Conqueror, war plan | 4 | 218 → 14 in 14 minutes, then none |
| Change, seed 19, phase 1050 | Aggressor, surprise raid | 2 | 388 → 372; repelled by new recruits, fell later (not traced) |

* The first buildings to go are mostly markets (in the Conqueror's case taverns and the Kontor). A few minutes later most
  residents are gone. How the houses fall is not traced: the log's list of destroyed buildings also counts surf tiles.
* No tower stood in any of the five.
* The defence starts too late. The first castle needs 350 residents and 2,000 gold beyond its price, or a near rival with
  the stronger army. In two of the games that second rule fired within a second of the declaration of war: at the
  landing in one, two minutes before it in the other. A third city had a castle but recruited its first soldier two
  minutes before the landing. The other two never planned a castle or a soldier in the logged time.
* The seed 19, phase 450 city had 18,869 gold at minute 300 and still no castle. Its houses and a colony waited for wood,
  as in the [lone home](lone-home.md#cause) report. That this also held the castle is likely, not proven.
* All characters suffer. In the base 23 of 160 computers lost 40 % or more of their residents within 30 minutes between
  minutes 210 and 600, 20 of them without a soldier; with the other phases 27, 18 of them without one.
* Debt is not the usual start: 1 of those 23, and 2 of the 27, were in debt before the fall.

Only five games were traced, so raids as the cause of the other falls are likely, not shown.

**Next:** a first guard before the raid comes, not after the declaration. The [lone home](lone-home.md) guard tried this
with a full set (castle, smith, foundry, tower) and failed on debt; a smaller one (castle and two or three soldiers once
the city can pay for them) is not tested.

**Small guard, first try (27 December 2026, unproven, local branch `p0mz0r/small-guard`).** Every improved computer's home builds
its first castle from the settler stage (without the usual 350 residents), with 500 gold in reserve instead of 2,000. Twelve games
of 600 minutes, 60 seats, six of them picked because they had collapsed: castles at minute 240 rise from 13 to 42 seats, seats with soldiers from 9 to 38,
but sudden falls stay at 12 (11 before). Eight of the 12 fallen seats had no soldier, four of those an empty castle.

**Why the castles stay empty:** a unit needs swords, and swords come only from the own chain: ore mine, smelter, smith (450 gold).
The computers never buy swords (`Engine::buy_settings` has no entry for them). The first soldier comes a median of 30 minutes after the first castle,
for a quarter of the seats 60 minutes or more (samples every 30 minutes); in the base there is no gap, because the castle comes late.
Buying swords is no way out: no computer offers them (`Engine::sell_settings`), and the free trader only resells what it bought.

**Second try, the same twelve games (`6ffa39fc` on the same branch).** Smelter first, the castle only once iron is there or being made, then the
smith; the Aggressor keeps its 2,000 gold in reserve.

| 60 seats, minutes 0 to 600 | Base | First try | Second try |
|---|---|---|---|
| Seats with a castle at minute 240 | 13 | 42 | 34 |
| Seats with soldiers at minute 240 | 9 | 38 | 29 |
| Median minutes from castle to first soldier | 0 | 30 | 0 |
| Sudden falls | 11 | 12 | 14 |
| In debt at minute 600 | 12 | 7 | 14 |
| Residents per game at minute 600 | 4,655 | 4,642 | 4,420 |

The castles are no longer empty, but no fewer cities fall. Of the 14 fallen seats seven had no castle, one an empty castle and six had
6 to 25 soldiers at the sample before (the base: two of 11 with soldiers). So a few early soldiers are not shown to protect a
city. Not merged, no 64-game bench.

**The six falls with soldiers, traced.** The games were run again with the log. Half are raids, half are cities that ran out of
goods.

| Game | Player | Cause | What happened |
|---|---|---|---|
| Seed 19, phase 0, minute 511 | Industrialist | raid | 4 soldiers land on its second city, which has none; 493 → 101 residents in about 20 minutes. Its 8 soldiers were not on that island |
| Seed 19, phase 450, minute 287 | Aggressor | war plan of the Industrialist | 6 land against 5; two more were on a raid of its own, and four had been disbanded as over budget one to two minutes before |
| Seed 20, phase 750, minute 273 | Settler | raid | 4 land against 3 on the island; 557 → 63 residents within 20 minutes |
| Seed 17, phase 0, minutes 500 to 540 | Aggressor | goods, after a war | the Conqueror takes a city defended by 4; the player drops from four cities to one, tobacco goods and spices stop coming, 881 → 309 |
| Seed 17, phase 0, minutes 540 to 600 | Settler | goods | no enemy landing in the hour before; tobacco goods and spices far below demand in both cities from minute 480 on, 1,494 → 585 |
| Seed 20, phase 0, minutes 560 to 600 | Settler | goods | no enemy landing; tobacco goods missing from minute 500 on, cloth and in the end spices too, 650 → 282 |

* In the three falls from missing goods the shrinking city makes no spices and at most a little tobacco goods itself. It lives on what is shipped
  in or bought, and that is often zero to a third of what its people ask for. Debt and disbanding come after the residents leave.
* In the three raids the attacker always met fewer soldiers than it landed. The army's total did not help: it was elsewhere or
  just cut.
* Why the goods stop coming, from the logs of the same games:
  * **Too little made (seed 17, Settler).** At minute 460 the player's cities use 2,130 units of tobacco goods per log interval and its own workshops make 528,
    a quarter. At minute 400 it was about half. Its residents grew from about 1,100 to 1,600 in that hour. Its spice island is
    gone from the log after minute 400, and no spices are made until minute 570.
  * **Too little made and not fetched (seed 20, Settler).** The colony makes about half to two thirds of the tobacco goods the capital needs and keeps
    320 to 440 units in store while the capital has none. Around minute 580 it even sells some. The two supply ships wait because they
    do not outgun a danger on the way; one is down to 1 of 128 health.
  * **Lost with a war (seed 17, Aggressor).** The Conqueror's war costs it the city that made all its spices, and the tobacco island goes too.

Holding ascents for this was tried and [not merged](own-goods.md): in the base only 1 of 11 sudden falls has no enemy landing.

**How often attacks succeed.** In the five logged games 12 attacks hit a city of 100 or more residents and could be followed for 20 minutes: 11 cut it by 40 %
or more. Nine of the 12 met no soldier at all, the other three met fewer than landed. The five games were picked because they had falls,
so the share is too high for games in general; the lack of any defence in most attacks is the finding.

**What to count from now on.** Losing to a stronger attacker is part of the game and no fault of the computer. Two things are faults: a city
that two to four soldiers erase without meeting anyone, and a city that collapses without an enemy. The sudden falls above mix all three.

Seats: `measurements/bench/main-gate.csv`, `merge-2820-phases75.csv`. Runs: `C:\tmp\gate1`, `C:\tmp\base-b`, logged games in
`C:\tmp\crash`.
