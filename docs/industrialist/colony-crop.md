# Which crop a colony is founded for

2026-12-28. Tobacco goods, and often alcohol, are missing in the capital although the Industrialist founds colonies. Two versions measured, **neither merged**; code on the local branches `p0mz0r/colony-crop` and `p0mz0r/colony-crop-2`.

## Why the colonies grow something else

Read from the code and three logged games (seeds 18–20, 600 minutes):

1. `colony_rank` counts a good only for the houses that would rise with it. People who already use it and go without count for nothing: on seed 20, with 720 citizens short of tobacco goods and alcohol, cocoa for the merchants to come ranked highest.
2. It counts the good even when no known free island grows the crop. The search then drops the crop: on seed 19 a colony ranked for tobacco landed on an island with cocoa and spices.
3. One own island that grows the crop counts as enough (`crop_available`). On seed 20 a tobacco city made about half of what the capital lacked, and no second one followed.

## What was tried

Faults 1 and 2: the rank adds the taxes the good's users would lose one class down, by the share the computer's cities lack, unless an own island grows the crop; and it counts a good only with a known free island for it.

## Result

64 games against `colony-load.csv` (`colony-crop.csv`):

| | Base | Changed rank |
|---|---|---|
| Collapsed Industrialists, of 64 | 9 | **16** (7 gone, 14 new) |
| Their residents | 1,044 | 976 (−67 ± 84) |
| Industrialists in debt | 6 | 13 |
| Collapsed seats, of 320 | 46 | 55 |
| Residents of all seats | 1,247 | 1,243 (−4 ± 40) |

It misses the bar of 9. Seed 20 carries most of it: 2 to 8 of 16 collapse, six of its seven new collapses had under 3,500 gold just before their biggest drop. The cause is not traced. In the three logged games the change had raised the residents by 32 to 92 %: three games do not decide.

Tobacco goods stayed short in those logged games too (25 to 28 of 31 samples), so the change does not reach its aim either.

## Why seed 20 collapses (trace)

Phases 525, 600 and 675 replayed with logs for 600 minutes, with and without the change. Three pairs show how it goes wrong there; they do not explain all 14 new collapses.

1. **The colony for the missing good lands where nothing of it grows.** In all three games with the change, a colony planned for tobacco (525) or sugar (600, 675) landed on island 7 and got sheep and cattle: food and cloth, no alcohol, no tobacco. None of the three games without the change settled there. The rank takes the nearest free island that grows the crop (`colony_island(p, home, crop)`), whatever land is left on it. The islands it had in view had 28 to 157 free tiles; the search refuses an island with another player's city below 300 (`room_beside`), and one where that city has 50 people (`blocker`). It then drops the crop and takes the next island. The change gave those crops a high rank, so it ran into this fault more often. The fault itself is older (seed 19 above).
2. **Citizens leave when tobacco goods and alcohol are both gone.** With one of them, or a small delivery of alcohol, most stay. Both ran out in the games without the change too (7 to 12 of 19 samples, minutes 300 to 480); two of those kept their residents and phase 600 lost 240 and won them back.
3. **Poor computers cannot plant.** `luxury_budget` allows no plantation with a net income below 25 gold per city and less than 7,000 gold. In phase 675 a second sugar colony landed at minute 404 with 2,900 to 7,100 gold and a falling income; it built no farm and made nothing to the end. The budget lets the colony be founded and then not planted (from the code and the log's gold; not tested).
4. **Goods wait in the colonies.** In phase 525 a colony held 15 to 32 t of alcohol from minute 410 to 480 while the capital had none. Supply ships turned back from a danger 24 to 29 times in minutes 300 to 480 without the change and 36 to 57 times with it. Not traced whose ships those are.

## Second version: only islands the search takes

The rank now looks only at islands the search accepts at its least free land (`colony_island_open` with `kColonyFloor`), and none given up lately. 64 games (`colony-crop-2.csv`):

| | Base | First version | Second version |
|---|---|---|---|
| Collapsed Industrialists, of 64 | 9 | 16 | **11** (7 gone, 9 new against the base) |
| Their residents | 1,044 | 976 | 990 (−53 ± 81) |
| Collapsed seats, of 320 | 46 | 55 | 48 |
| Residents of all seats | 1,247 | 1,243 | 1,253 (+6 ± 31, by game) |

The correction repairs seed 20 (8 of 16 collapsed to 1; residents 491 to 864, base 698), so the trace above was right about it. Seed 19 goes the other way (2 to 5 collapsed). Against the base the Industrialist is neither clearly better nor worse; it misses the bar of 9 and shows no gain. Conquerors gain (10 to 4 collapsed, +226 ± 94 residents), traders lose (4 to 8, −194 ± 77); neither is traced.

Two ways to a colony without its crop remain, seen in the replays of seed 20: the planned island is no longer taken when the ship arrives (phase 525; why is not checked), and a colony is founded although no island suits any crop on offer (phases 600 and 675). The second is in the base too.
