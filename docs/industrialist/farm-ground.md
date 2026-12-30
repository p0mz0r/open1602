# Farm ground

In the Gigantes game of 30 December the user saw houses crowding the Industrialist's farms. The saves confirm it for a few farms. Most kept 23 of their 28 tiles, the rest being road. In Krokau two early sheep farms had lost 38 and 32 of 48 tiles, and on island 372 a sheep farm had lost 32 of 48 and a cattle farm 14 of 28. Most of those buildings came after the farm.

## Cause

- The town plan (`plan_zone`) read the farms' work circles only from 48 houses on, so `protect_fields` did nothing in smaller towns.
- `search_public` never looked at the circles.
- New roads are laid only when no lot scores at all. A lot on farm ground always scored, so a town whose roads led past farms filled their ground.

## Change (Industrialist only)

- The circles are known from the first town plan on (12 houses).
- A house takes a lot on farm ground only on the last search before the slot is given up. The failed searches before it lay new roads. The town zone's bonus does not count there.
- A public building's score is halved on farm ground.
- Markets are unchanged.

## Result

Control `ad3b1b03`, candidate `0796ca3c`, five computers, one Industrialist. The later merge with `82deea27` passed the tests but was not benched.

| | Base | New |
|---|---:|---:|
| 12 games, minute 600: farms with 6 or more tiles under houses or public buildings | 30 of 495 | 16 of 408 |
| Same games: mean farm use | 71.3% | 76.4% |
| Same games: houses | 922 | 759 |
| Four of the seeds, minute 600: farm tiles taken by houses after the farm | 71 | 30 |
| 80 games, minute 1,200: farms with 6 or more such tiles | 123 of 3,259 | 119 of 3,269 |
| Same games: mean farm use | 69.2% | 69.8% |
| Same games: houses | 5,534 | 5,088 |
| Same games: residents (difference +22, standard error 57) | 1,029 | 1,051 |
| Same games: collapses | 9 | 5 |

The gain is early and gone by minute 1,200. Why it fades was not traced. Residents are neutral. 9 against 5 collapses (eight gone, four new) is within chance. Residents lag slightly at minutes 240 and 360 (−43 ± 20 and −66 ± 33) and catch up by minute 600.

Per game in `measurements/bench/farm-ground.csv`, scripts in `measurements/farm-ground/`.

## Measuring

`o1602-tool state --city-metrics` counted growing crops and grazed grass as producers in a farm's way, so older "blocked by producers" and "worst" figures are far too high. It now counts them as the farm's raw material.
