# Own goods before more citizens (27 December 2026)

**Verdict: not merged.** Holding every improved computer's ascents until its own workshops make the goods stops the collapses without an enemy,
but there was only one of those, and it costs 40 % of the residents. Code: local branch `p0mz0r/own-goods`.

**The idea.** The [traced falls](main-gate.md) of the small guard's second try held three cities that ran out of tobacco goods and spices. The person
who played [seed 19](human-games.md) makes the goods first and moves houses up later.

**What was there already.** Before a class's first public building `Engine::ascent_ready` asks that the computer makes three quarters
of the goods, or that a partner sells them. Afterwards only the Industrialist has a running check (`supply_hold`), and only once
goods are short.

**The change.** `Engine::own_goods_hold`: from the first citizens on, a city's ascents stay locked while the computer's cities make less than three quarters of
what the top class uses after the next rise, unless the class is content without the missing goods. For all characters.

**Twelve games of 600 minutes, 60 seats** (the set of the small guard, picked for its collapses; both builds with the log):

| | Base | Own goods |
|---|---|---|
| Sudden falls | 11 | 7 |
| · an enemy landed and never met a soldier | 6 | 6 |
| · an enemy landed and met at least one soldier | 4 | 1 |
| · no enemy landing | 1 | 0 |
| In debt at minute 600 | 12 | 11 |
| Residents per game, minutes 180 / 300 / 420 / 600 | 1,290 / 2,923 / 4,094 / 4,655 | 1,188 / 1,912 / 2,440 / 2,813 |
| The Industrialist's residents at 600 | 578 | 394 |
| Median gold, minute 300 | 2,540 | 1,082 |

* 59 of 60 players are held at some time. Held cities pay less tax, so there is less gold for the plantations that would free them.
* The fewer falls are no clear gain: 11 against 7 is within the noise, and the cities are smaller.
* **The diagnosis was too broad.** Added up over all 60 seats, the base makes about as much tobacco goods and spices as it uses (89 to 124 %
  from minute 300 on). Too little own production was the problem of two cities in another build, not of the computers in general.
* **In the base 10 of the 11 sudden falls have an enemy landing.** Raids are the main cause after all, and in six the attacker met nobody.
  Slow declines are not counted here.

Runs: `C:\tmp\baselog`, `C:\tmp\goods1` (all with the log). Classification: a landing of the city's enemy from 15 minutes before the last good sample to
the end of the 30 minutes in which the residents fell.
