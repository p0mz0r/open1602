# 9 Gigantes again, with the toolmaker cap (slice C item 3)

**The cap gives the Industrialist's capital 104 more houses and 2,450 more residents, but the
seat as a whole does not grow.** It ends at 18,780 residents against 19,288 before. The capital
now nearly matches the Settler's in residents (8,414 against 8,605). 98% of the remaining gap to
the Settler lies in the other cities.

**The capital stops adding houses at about minute 840, with land, gold and materials to spare.**
From then on some of its people's goods run short, and the planner starts no growth in the
capital unless every good is fully supplied.

One game per seat on one save, so small differences mean little.

## Result

Seat 9, phase 0, 1,200 minutes, unlogged. Old rows are from [final](final.md#9-gigantes-1200-minutes).
All seats: [giants.csv](../../measurements/giant-capital/giants.csv).

| Seat 9 as | Residents at 300 / 600 / 900 / 1,200 | Gold at 1,200 | Cities | Capital 7/0: houses / residents | Smiths / smelters | Free tools there | Peak memory | Wall | End save SHA-256 |
|---|---|---|---|---|---|---|---|---|---|
| Industrialist, new | 7899 / 15878 / 20825 / 18780 | 6860732 | 12 | 433 / 8414 | 4 / 2 | 100 t | 812 MB | 4 h 27 min | `3508A9E4D61A1B33` |
| Industrialist, old | 7922 / 14590 / 17853 / 19288 | 4643527 | 12 | 329 / 5964 | 154 / 13 | 923 t | 853 MB | 3 h 48 min | `87F4A236C44803B5` |
| Settler, new | 7913 / 14814 / 23493 / 28059 | 8953493 | 12 | 522 / 8605 | 5 / 2 | 44 t | 810 MB | 4 h 26 min | `FD20CD136A71FA61` |
| Settler, old | 8216 / 17991 / 26182 / 33064 | 12502981 | 12 | 712 / 13763 | 8 / 2 | 71 t | 854 MB | 3 h 33 min | `1E56240A8FBAB37E` |

- No crash or stall. No seat ends more than 30% below its peak. Only conqueror 12 is in debt, as before.
- All seats together end at 197,140 residents with the Industrialist and 204,589 without
  (old: 211,458 and 221,480).
- The Settler twin also ends lower than before (−5,005 residents, −190 houses in the capital).
  The builds differ by the toolmaker cap, a merge of main and debt recovery. This run cannot say
  which of them, or chance, caused it.
- Wall and tick times are only indicative, because another worker's bench ran alongside. Mean tick
  10.9 ms (Industrialist) and 10.8 ms (Settler), longest 328 and 469 ms, 61% of ticks over 6.25 ms
  in both.

## When the capital stops

| Minute | Industrialist: houses / residents | of them merchants' houses | Settler: houses / residents | of them merchants' houses |
|---:|---:|---:|---:|---:|
| 300 | 266 / 3865 | 62 | 228 / 2981 | 67 |
| 600 | 399 / 5360 | 67 | 344 / 4930 | 76 |
| 720 | 437 / 5798 | 73 | 444 / 5860 | 76 |
| 780 | 444 / 7213 | 162 | 488 / 6291 | 76 |
| 840 | 448 / 7769 | 200 | 513 / 6596 | 76 |
| 900 | 446 / 8142 | 229 | 550 / 6855 | 77 |
| 1,080 | 439 / 8440 | 262 | 531 / 7844 | 104 |
| 1,200 | 433 / 8414 | 263 | 522 / 8605 | 131 |

Every hour: [hourly.txt](../../measurements/giant-capital/hourly.txt). The Industrialist's capital
slows after minute 720, peaks at 840 and then loses a few houses. The Settler's peaks at 900.

## Why

Ruled out for the Industrialist:

- **Land:** 25,260 free ground tiles on the capital's land at minute 900, 26,091 at 1,200.
- **House sites:** the house slot shows no failed search. No house was even tried in the logged half hour.
- **Materials and tools:** about 1,050 t each of wood and bricks and 66–106 t of tools free from 900 on.
- **Money:** 4.1 million gold at minute 840 and still rising.
- **Public services:** no house lacks one at 600, 720, 900, 1,080 or 1,200.

What is left is supply. `district_growth_allowed` (`ai_planner.cpp:2777`) refuses growth while any
good of any class living in the capital is supplied below 128/128.

| Capital's goods at minute | Industrialist | Settler |
|---|---|---|
| 300, 480, 600, 660, 720, 780 | all full | 600: tobacco goods, alcohol and cloth short; 720 and 780 full |
| 840–870 (logged, 4 samples) | short in all 4: cloth in each, alcohol in 3, tobacco goods and spices in 2 | – |
| 900 | spices 81, cocoa 86, cloth 85 | full |
| 960, 1,080 | – | full |
| 1,020 | tobacco goods 124, spices 84, cocoa 92, alcohol 89, cloth 106 | – |
| 1,200 | spices 118, cocoa 106, cloth 94 | tobacco goods 122, spices 96, alcohol 100 |

128 is fully supplied. Settlers and citizens, who need cloth, live in both capitals throughout. Raw values, with food:
[gate.txt](../../measurements/giant-capital/gate.txt).

- **Trigger, likely:** merchants' houses rise from 73 to 200 between minutes 720 and 840, and they
  use more of these goods. The number of spice, tobacco, cotton and wine farms hardly changes from
  720 to 1,080, while cattle farms go from 37 to 65.
- **It may hold itself in place:** the step that adds processing and luxury crops in
  `develop_district` comes after the same check. Other paths can still order them, so this is a
  reading of the code, not a measurement.
- **Food also limits it:** the capital makes less than it eats in every sample from 480 on. In both
  reports of the logged half hour `supplies_growth` is 0, which stops the other route to houses.
- **The other cities stay small too:** ten of the eleven stop at 46 houses. The rule that lets the
  largest of them grow waits for failed house searches in the capital, and none happen while
  growth is refused. The Settler's others hold 19,454 residents, the Industrialist's 10,366.

**Not explained:** the slowdown from 720 to 780, when goods were full at both samples, and the
Settler's stop at 900, whose goods were full at 900, 960 and 1,080. The samples are single moments,
so shortages between them would not show. The refusal itself writes no log line. It is inferred from
the goods values and from the missing `district batch` line, which every completed pass writes.

## Next

Not built or tested:

1. Let the capital order missing processing and crops while housing is refused for lack of goods.
2. Let the second city grow when the capital is held by goods, not only when it has no sites.
3. Log which check refuses growth. That is needed to explain the two open points above.

## Method

Exe `C:\tmp\debt-recovery\cand\bin\o1602-tool.exe` (SHA-256 `2110939e…`). `git diff f67c01fd b1a6fea2 -- engine`
is empty. Inputs `giants.o1602` (`fddba221…`) and `industrialist.o1602` (`c9b130b6…`).

- **Played as 20 × 60 minutes**, each step from the last one's save, instead of one 1,200-minute
  command, so the capital can be read hourly without logging. At 300 and 600 the seat and capital
  totals equal the toolmaker cap's 300-minute steps, and the replay below equals the main game at
  minute 870 in seat residents and gold. No uninterrupted 1,200-minute run was made to compare end saves.
  Peak memory is the highest of the 20 processes.
- **Logged: 46 game minutes in all**, in side copies: 30 from the minute-840 save, and one minute
  from each of 16 hourly saves.

```powershell
python -I measurements/giant-capital/queue.py now      # both games, C:\tmp\giant-capital\runs
python -I measurements/giant-capital/collect.py measurements/giant-capital/giants.csv
python -I measurements/giant-capital/hourly.py         # hourly.txt
bash measurements/giant-capital/probe.sh               # gate.txt
$env:O1602_AI_LOG = '1'                                # the half hour from minute 840
o1602-tool bench C:\tmp\giant-capital\runs\industrialist-0840.o1602 --minutes 30 --period 30 --per-player --ai-phase 0 --out i870.o1602
```
