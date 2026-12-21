# Industrialist growth scope

**Zwackau (7/0) was the Industrialist growth capital for the full 120 minutes.** All 41 rolling housing orders went there. Supply and defense kept their saved home in Utarsum (522/0). Compared with the previous saved-home run at e63c4cb7, choosing by land added 197 residents in Zwackau, 431 across the empire and 282 gold per minute in operating income. Settler still finished ahead in population and income. This is one matched pair on one save.

## Decision

[The planner](../../engine/sim/src/ai/ai_planner.cpp) uses `district_growth_allowed` for rolling districts, [frontier markets](../../engine/sim/src/ai/ai_sites.cpp) and the extra houses requested when stage orders scale with land. Ordinary stage orders still establish supplier towns. Farms, mines, materials, home selection and save data are unchanged. Settler keeps rolling growth in every eligible town and its existing frontier checks. Other characters retain their old choices.

On each growth decision `growth_capital` ranks populated, owned cities by surveyed usable land (`CityPlan::land`) plus four tiles per existing house. The survey already includes built lots. Adding the 2 by 2 footprint gives established housing a preference over undeveloped land. The survey estimates terrain capacity and does not guarantee a connected road or a serviced lot. Cities within one district footprint of the maximum (48 houses times four tiles) tie. Lowest island ID, then lowest city ID wins regardless of visit order. No selection is stored. A change across the margin can move the choice.

The Industrialist checks food, consumer coverage and occupied houses' services in that growth capital, and requires nonnegative operating income across the empire. It can expand outside the capital only when the capital has a district core and its house slot has reached `kNoSiteLevel`. Repeated failed site searches set that level. Unaffordable houses never enter the search, and building a house clears the failure. This measures a placement stall. The terrain count includes the city's own buildings and cannot show remaining lots. A new market or road may reopen space.

Only the largest eligible satellite by house count can expand, with plan order breaking ties. It must have food in stock, pass `supplies_growth` and afford a house locally. A healthy idle ship with a free hold must be available. The normal batch and market budgets still apply. The test is recomputed each visit. It neither reserves the ship nor proves long-term supply independence. A shortage or a change in the leading satellite can change the decision.

## Paired 9 Gigantes run

Player 9 (magenta) began with 3,189 residents and 63,867 gold. Its saved AI home remained Utarsum in both arms. For comparison the capital row uses the same island for both characters. Settler has no exclusive growth capital.

| Minute 120 | Settler | Industrialist |
|---|---:|---:|
| Growth capital Zwackau (7/0) | 2,286 | 1,923 |
| All other residents | 3,132 | 3,036 |
| Of whom in Utarsum (522/0) | 1,267 | 1,061 |
| Total residents | 5,418 | 4,959 |
| Gold | 271,700 | 242,782 |
| Operating income per minute | 4,942 | 2,950 |
| Cities queuing rolling housing | 3 | 1 |
| Cities with a net house increase | 5 | 3 |
| Mean CPU microseconds per world tick | 24,017.5 | 24,347.4 |

Zwackau led the [room ranking](../../measurements/industrialist-growth-scope/room.csv) at minutes 0, 30, 60, 90 and 120. Its Industrialist population progressed from 1,308 to 1,480, 1,659, 1,803 and 1,923. It was the only city with [rolling batch reports in each five-minute interval](../../measurements/industrialist-growth-scope/districts.csv). The 363-resident gap to Settler remained despite nearly equal house counts (147 versus 149). Industrialist had 22 merchant houses there against Settler's 44. This run does not isolate the cause of the promotion gap.

Utarsum stayed at 50 houses and Offenpach at 83 for the Industrialist. Basic orders established 36 and 14 houses on 521 and 487. Neither new settlement received rolling housing. The second-region exception was exercised in the fixture only. The previous Industrialist run at e63c4cb7 ended with 1,726 residents in Zwackau, 1,381 in Utarsum, 4,528 total and operating income of 2,668. The Settler endpoint save matched its previous SHA-256 exactly.

## Reproduction and checks

* Freeze the Release warnings-as-errors tool from 12865e6c, SHA-256 `ae0ade5a3f46685a2444d16a9411a69ee484c0ab47e6c1d9e90fc20c41a1801b`.
* Use a copy of `giants.o1602` (SHA-256 `fddba221b8f15ea1074cd98b53923b1168f30fa8b11c74cbdd1d2665425d9b87`) unchanged for Settler. For the other arm use a preparation-only build with the target constant in `cmd_aggressor` changed from 4 to 5. Run `aggressor giants.o1602 industrialist.o1602 --player 9` and verify the characters by reopening both with the unmodified tool. The Industrialist input SHA-256 was `c9b130b6706b4ee46dc18e83dfb7f1ff36869b9d8f7a807366d8d01e08a97ace`.
* Run Settler first, then Industrialist sequentially with the same frozen executable, `O1602_AI_LOG=1` and `bench INPUT --minutes 120 --period 5 --per-player --out END.o1602`. Timing includes logging. The build checks and suite ran during part of the Settler arm. The 1.4% timing difference is descriptive only. Count distinct cities in player 9's `district batch` lines ending in `housing`. Orders can fail. Check totals against `state END.o1602 --towns`. For a read-only endpoint check, print player 9's `home_island`, `home_city` and `m_engine->war_gold_for(p).net_income` inside `ComputerPlayers::view()` when listing characters. Net subtracts city costs and military upkeep from taxes, excluding trade.
* Recompute the room ranking from each player 9 `report city` line using land and house slot count. Group batch lines by elapsed five-minute interval from the first report. Blank order cells mean no rolling housing queued. The summary counts everyone outside Zwackau in `other_people`, including Utarsum.
* [Summary and endpoint hashes](../../measurements/industrialist-growth-scope/summary.csv), [city counts and trace totals](../../measurements/industrialist-growth-scope/cities.csv), [five-minute samples](../../measurements/industrialist-growth-scope/periods.csv). No saves or raw logs are included.
* The [two-island fixture](../../tests/unit/test_ai.cpp) failed eight checks under the saved-home gate and passed with the land ranking. It covers conflicting food coverage, reversing plan order, a one-tile lead changing sides, established housing and unchanged saved home. Existing Settler, second-region and economy tests passed. The full suite ran 2,151 tests with the same seven local data failures and one History Edition failure, plus ten skips. Classic and Improved arena goldens passed unchanged. Both AI scripts and clang-format 18 passed. Clang-tidy 18 reported only the existing exception warning in `world.hpp:591`.

See the [upgrade budget follow-up](upgrade-budget.md) for promotion counts and construction reserve controls.
