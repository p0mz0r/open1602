# Towers against raiders (27 December 2026)

**Verdict: recommended for merging.** Fewer cities fall to small raids, for every character. Over 64 games of 1,200 minutes the
collapsed seats drop from 68 to 47 of 320 and the seats in debt from 51 to 34. The Industrialist alone goes from 17 to 13 of 64,
which by itself is within chance.

**The idea.** Two to four soldiers erased cities that had none ([traces](main-gate.md)). The person who played [seed 19](human-games.md)
keeps no army: a stone tower goes up where the soldiers are, behind buildings, with trees around it against infantry, and if need be
with the cannons of a ship.

**The change** (`Engine::raid_towers`, every 6 seconds, improved computers, cities of 50 people or more):

* Calm times: ships lying at the Kontor leave one tower's two cannons in the city and keep two themselves.
* Enemy soldiers inside the city: ships give up all cannons, up to two towers' worth. A stone tower goes to the nearest allowed site, with
  closed neighbour tiles deciding between sites about as near; saplings follow if all raiders are infantry or cavalry. Two towers at most.
* `Engine::cannons_kept`: ships no longer take a tower's cannons after its ordinary site search has failed twice.

**The game's rule decides the distance.** Open1602 refuses a tower while an enemy soldier stands within its range and two tiles more (10 tiles;
`OriginalBugs::towers_near_enemies` allows it as in the original). A first version searched closer and never built a tower.
The tower now stands just beyond, and the soldiers walk into its range.

**64 games** (seeds 17 to 20, all eight phases and the same shifted by 75, one Industrialist per game, same maps and phases as the base):

| | Collapsed, base | Collapsed, towers | Residents, base | Residents, towers | Change per game (± SE) |
|---|---|---|---|---|---|
| Industrialist | 17 | 13 | 910 | 985 | +75 ± 96 |
| Aggressor | 19 | 11 | 1,064 | 1,220 | +156 ± 110 |
| Conqueror | 6 | 8 | 1,296 | 1,198 | -98 ± 82 |
| Settler | 14 | 9 | 1,125 | 1,207 | +82 ± 93 |
| Trader | 12 | 6 | 1,143 | 1,202 | +59 ± 77 |
| All (320 seats) | 68 | 47 | 1,108 | 1,162 | +274 ± 171 for the game's five seats |

| All 320 seats | Base | Towers |
|---|---|---|
| Lost 40 % of the residents within 30 minutes, before minute 600 | 51 | 20 |
| The same after minute 600 | 28 | 19 |
| In debt at the end | 51 | 34 |
| No residents left at the end | 21 | 7 |

* Early sudden falls drop for all five characters. That is the effect the change was made for.
* 55 collapses of the base are gone and 34 new ones came (sign test over seats p = 0.03; seats of one game are not independent, so the
  real certainty is lower).
* The residents are higher but not beyond doubt. The Conqueror, the usual attacker, loses a little, also within chance.
* By map the Industrialist gains on seeds 18, 19 and 20 and loses on 17 (1,170 to 927 residents, 2 to 4 collapsed).
* Twelve of the games were used while building the change. Without them: 51 to 40 collapses, 40 to 17 early falls.

**What the towers do** (twelve logged games of 600 minutes): ten raid towers. In three cases one tower killed a landing of four cavalry
within about two minutes. In another, three raiders stood out of its range for more than ten minutes.
The version that built no raid tower already cut the falls in those games from 11 to 5; cannons left ashore probably also pay for ordinary towers. How much each part
gives was not measured separately.

**Left open:** cities without two tools or 300 gold at the landing still have no answer; no line of fire is traced; the raid tower may stand
where the soldiers never go.

Seats: `measurements/bench/raid-towers.csv`; base `merge-2820.csv` and `merge-2820-phases75.csv` (games with an Industrialist). Runs: `C:\tmp\tower64`, logged
`C:\tmp\tower2`.
