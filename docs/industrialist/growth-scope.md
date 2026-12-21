# Industrialist growth scope

At minute 120 the Industrialist had **1,381 residents in the capital**, 114 more than the Settler. It had 1,004 fewer residents elsewhere and earned 2,274 less per minute. This single pair demonstrates concentration. It offers no evidence of an economic advantage.

## Decision

[The planner](../../engine/sim/src/ai/ai_planner.cpp) uses `district_growth_allowed` for rolling districts, [frontier markets](../../engine/sim/src/ai/ai_sites.cpp) and the extra houses requested when stage orders scale with land. Ordinary stage orders still establish supplier towns. Farms, mines, materials, home selection and save data are unchanged. Settler keeps rolling growth in every eligible town and its existing frontier checks. Other characters retain their old choices.

The Industrialist checks the current home, population, food, consumer coverage, occupied houses' services and nonnegative operating income. It can expand outside the capital only when the capital has a district core and its house slot has reached `kNoSiteLevel`. Repeated failed site searches set that level. Unaffordable houses never enter the search, and building a house clears the failure. This measures a placement stall. The terrain count includes the city's own buildings and cannot show remaining lots. A new market or road may reopen space.

Only the largest eligible satellite by house count can expand, with plan order breaking ties. It must have food in stock, pass `supplies_growth` and afford a house locally. A healthy idle ship with a free hold must be available. The normal batch and market budgets still apply. The test is recomputed each visit. It neither reserves the ship nor proves long-term supply independence. A shortage or a change in the leading satellite can change the decision. There is no new threshold or persisted choice.

## Paired 9 Gigantes run

Player 9 (magenta) began with 3,189 residents and 63,867 gold. Its saved AI home was **Utarsum, 522/0**, with 602 residents, and remained so in both arms. The giant island Zwackau (7/0) was already a separate city with 1,308 residents. Comparing only the largest island would misidentify the capital.

| Minute 120 | Settler | Industrialist |
|---|---:|---:|
| Capital residents | 1,267 | 1,381 |
| All other residents | 4,151 | 3,147 |
| Of whom on 7/0 | 2,286 | 1,726 |
| Gold | 271,700 | 241,959 |
| Operating income per minute | 4,942 | 2,668 |
| Cities queuing rolling housing | 3 | 1 |
| Cities with a net house increase | 5 | 3 |
| Mean CPU microseconds per world tick | 21,758.9 | 21,654.6 |

All 45 Industrialist rolling housing orders were in Utarsum. Its houses rose from 50 to 92. The other original cities went from 111 to 105 and 83 to 83. Both runs founded towns on 521 and 487. Ordinary orders added 34 and 18 houses there for the Industrialist, with no rolling batches. The second-region exception was exercised in the fixture only. Capital selection on older saves and whether to reduce ordinary supplier housing remain separate questions.

## Reproduction and checks

* Merge 687ba95d into beed8263 (00fd3aaa). The sole conflict was the constants allowlist. Both additions were retained. Freeze the Release warnings-as-errors tool from 929ff3f4, SHA-256 `0ac649158943ae1af73e85735ccae246bd54ff0fd917406d89d3b6ae90ff628a`.
* Use a copy of `giants.o1602` (SHA-256 `fddba221b8f15ea1074cd98b53923b1168f30fa8b11c74cbdd1d2665425d9b87`) unchanged for Settler. For the other arm use a preparation-only build with the target constant in `cmd_aggressor` changed from 4 to 5. Run `aggressor giants.o1602 industrialist.o1602 --player 9` and verify the characters by reopening both with the unmodified tool. The Industrialist input SHA-256 was `c9b130b6706b4ee46dc18e83dfb7f1ff36869b9d8f7a807366d8d01e08a97ace`.
* Run both arms concurrently with the same frozen executable, `O1602_AI_LOG=1` and `bench INPUT --minutes 120 --period 5 --per-player --out END.o1602`. Timing includes logging and competition for CPU. Count distinct cities in player 9's `district batch` lines ending in `housing`. Orders can fail. Check totals against `state END.o1602 --towns`. For a read-only endpoint check, print player 9's `home_island`, `home_city` and `m_engine->war_gold_for(p).net_income` inside `ComputerPlayers::view()` when listing characters. Net subtracts city costs and military upkeep from taxes, excluding trade.
* [Summary and endpoint hashes](../../measurements/industrialist-growth-scope/summary.csv), [city counts and trace totals](../../measurements/industrialist-growth-scope/cities.csv), [five-minute samples](../../measurements/industrialist-growth-scope/periods.csv). No saves or raw logs are included.
* Before the change the [fixture](../../tests/unit/test_ai.cpp) failed both Industrialist allowances. It now passes, including missing transport, busy transport, exhausted local stock, lost coverage, negative income, third-city exclusion and Settler scope. The merged baseline ran 2,149 tests and the result ran 2,150. Both had the same seven local data failures and one History Edition failure, with ten skips. Classic and Improved arena goldens passed unchanged. Both AI scripts and clang-format 18 passed. Clang-tidy 18 reported only the existing exception warning in `world.hpp:591`.
