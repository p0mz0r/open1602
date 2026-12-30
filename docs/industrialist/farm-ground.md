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

Residents are neutral. 9 against 5 collapses (eight gone, four new) is within chance. Residents lag slightly at minutes 240 and 360 (−43 ± 20 and −66 ± 33) and catch up by minute 600.

## No fade: the first 12 games were not typical

An earlier version of this page said that the gain came early and faded by minute 1,200. It does not fade. The 12 games all started at AI phase 0. The other 70 pairs were then played to minute 600 as well. Differences per 100 farms, new less base, with the standard error:

| | Phase 0 (10 pairs) | Other phases (70 pairs) | All 80 |
|---|---:|---:|---:|
| Farms with 6 or more tiles lost, minute 600 | −3.3 ± 2.1 | −0.3 ± 0.6 | −0.7 ± 0.6 |
| The same, minute 1,200 | −2.3 ± 1.4 | −0.3 ± 0.5 | −0.5 ± 0.5 |
| House tiles, minute 600 | −18 ± 9 | 0 ± 4 | −3 ± 4 |
| Public tiles, minute 600 | −20 ± 11 | −6 ± 5 | −8 ± 5 |

The phase 0 games keep most of their gain to the end, and the others never had one. Over all 80 pairs the rule has no proven effect on farm ground. Mean farm use is 2.6 ± 1.2 points higher at minute 600 and 0.6 ± 1.3 at minute 1,200.

## What still takes the ground

20 games of the merged code (`ef7a5c21`), 1,200 minutes, phases 0 and 600, with every placement logged (`trace.patch`, `an.py`). Of the 495 farm tiles under houses or public buildings at the end:

| Share | Cause |
|---:|---|
| 55% | A public building chosen by its score, not on a reserved plot |
| 30% | The farm was built beside houses (27%) or public buildings (3%) that already stood |
| 11% | A house on the last search |
| 5% | Farms or buildings the trace did not see, or ground that was clear at the time |

- Of 583 houses and public buildings placed after minute 300, 90 went on farm ground. After minute 600 it was 18 of 230.
- 128 of 131 public buildings placed there by score, and 98 of 101 last-search houses, went up while the city still had ten or more clear 2 x 2 lots. Whether a road reached those lots, or a larger building fitted, was not checked.
- Fire station, doctor, school, bath house and tavern account for 106 of the 138 public buildings on farm ground.

To try next: refuse public buildings farm ground until the last search, as houses are, and charge a farm site for the houses and public buildings inside its circle.

Per game in `measurements/bench/farm-ground.csv`, scripts in `measurements/farm-ground/`.

## Measuring

`o1602-tool state --city-metrics` counted growing crops and grazed grass as producers in a farm's way, so older "blocked by producers" and "worst" figures are far too high. It now counts them as the farm's raw material.
