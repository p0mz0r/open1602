# No second town, and a base with the game's values (28 December 2026)

## New base

`o1602-tool bench` set the rules of a new world but never put their values into its tables. Bread (1 t instead of 2), the hunter's
radius and the holds of large ships were the original's. **Fixed and merged** (`d5abfbc8`); a new world of the bench now has the same values as a new game.

64 games on the fixed tool (seeds 17 to 20, 16 start phases, 1,200 minutes, one Industrialist per game):

| | Old values (`pirate-payments.csv`) | Game's values (`base-rule-values.csv`) |
|---|---|---|
| Collapsed, all 320 seats | 50 | 50 |
| Collapsed Industrialists, of 64 | 15 | **13** |
| Residents, all seats / Industrialist | 1,175 / 1,007 | 1,219 / 948 |
| Median gold, all seats | 167,574 | 222,200 |
| Seats in debt | 44 | 44 |

**The bar is 13 of 64 Industrialists, 50 of 320 seats, 948 residents.** Compare new builds only with `base-rule-values.csv`.
The characters are drawn during the game: with the new values 96 of 320 seats play another character than before, so the two columns cannot be paired per character.
`measurements/bench/pair.py` compares two builds seat by seat and refuses such pairs.

## No second town: measured, not merged

**The idea.** In [seed 19](human-games.md) the Industrialist founded a second town with houses while its capital stood at 40. That breaks
"one capital first", and the player asked why it is no crop colony. **The change** (`becomes_colony`, code only on `p0mz0r/no-second-town`): the Industrialist's new cities
get no houses until its capital reaches the aristocrats or finds no more house sites. The rule worked as written: 5 instead of 48 games end with two or more housed cities.

| 64 games, same seats and characters | Base | No second town |
|---|---|---|
| Collapsed Industrialists | 13 | **22** |
| Its residents | 948 | **609** (-339 ± 73 per game) |
| Its largest city | 705 | 601 |
| Its other cities | 242 | 8 |
| Its median gold at the end | 65,412 | 7,377 |
| Its sudden falls before / after minute 600 | 7 / 5 | 15 / 11 |
| All collapsed seats, of 320 | 50 | 60 |

* **Clearly worse, on all four seeds.** Residents fall on each map; the collapses rise on 17, 18 and 19 and stay at 3 on seed 20.
* **The capital does not gain what the second town no longer takes.** It ends smaller too. So the second town is not what holds the capital back.
* **What seems to hold it** (three logged games of 600 minutes, `C:\tmp\town-log`): goods. On seeds 18 and 20 the capital wants 66 to 90 houses and stands at about 50.
  On seed 20 it holds 44,000 gold at minute 480 with no tobacco goods and no alcohol, while its two colonies have 335 and 471 tiles. Only on seed 19 does it stop at the 40 houses it wants.
* **Probable, not checked:** the second town also pays taxes and makes food and cloth for the capital (`grow_for_home` asks only cities with people), and it is a
  second home when the first falls.

**What follows.** Do not forbid the town. Give the cities that exist the goods the capital lacks: tobacco goods and alcohol first.

Seats: `measurements/bench/base-rule-values.csv`, `measurements/bench/no-second-town.csv`. Runs: `C:\tmp\base-rv`, `C:\tmp\town64`.
