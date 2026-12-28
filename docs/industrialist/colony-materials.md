# Building materials for colonies without people

2026-12-28. A colony without people (every crop colony) got no material runs: `supply_destination` and `supply_ships_wanted` skipped it. It lived on its founding load, and one that landed without bricks built nothing for about an hour. All benches: 64 games, seeds 17–20, 1,200 minutes, against `base-rule-values.csv`.

## What changed (branch `p0mz0r/colony-load`)

1. **Founding load.** The planned colony waits up to 30 minutes for its 20 t of bricks, then sails with what the home city has (`colony_awaits_bricks`).
2. **Pickup cargo.** A ship at the home Kontor that leaves to fetch a colony's goods takes bricks, wood and tools the colony is short of (`colony_freight`).
3. **Starter delivery.** A colony with no farm and less than 8 t of bricks, the price of one plantation, gets up to 20 t from an own city, which keeps 20 t (`awaits_first_farm`). Nothing is bought for it. It is not counted: a second run follows if the bricks went into something other than a farm. In three logged games each of the two colonies served got one run.

## Result

| | Base | All three | Regular runs instead |
|---|---|---|---|
| Collapsed Industrialists, of 64 | 13 | **9** (9 gone, 5 new) | 20 |
| Their residents | 948 | 1,044 (+96 ± 74) | 873 (−75 ± 82) |
| Industrialists in debt | 12 | 6 | 18 |
| Collapsed seats, of 320 | 50 | 46 | 58 |
| Residents of all seats | 1,219 | 1,247 (+28 ± 35) | 1,220 (+1 ± 34) |

It passes the bar of 13. The gain itself is within what chance gives. Conquerors collapse more often (6 to 10), aggressors less (20 to 16); neither is traced. Files: `colony-load.csv`, `colony-materials.csv`.

**Regular runs** to every colony without people (`p0mz0r/colony-materials`) are archived. Ported to `origin/main` (`a2112cc6`), 64 games each way: 113 to 109 of 320 seats collapsed, 989 to 1,000 residents (+11 ± 40, by game), aggressors 19 to 31 collapsed. No clear gain, so no upstream PR.

## Left open

- **Tobacco goods are still missing** in the home city: under 5 t in 25 to 27 of 31 samples in each of the three logged games. The capital's shortage is not solved.
- After its first farm a colony depends on pickup cargo, which is rare (2 to 5 trips a game), because most ships that go to fetch are not at the home Kontor. One colony stood without bricks for over an hour.
- Farms short of bricks hold back the quarry and stonemason behind them in the colony's order (read from the code, not tested). The stonemason costs no bricks.
