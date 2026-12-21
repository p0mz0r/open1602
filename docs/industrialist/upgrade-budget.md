# Improved AI upgrade materials on 9 Gigantes

[Growth scope baseline](growth-scope.md) compared with b510072e. One pair per variant, player 9, 120 minutes. This tests the mechanism on one save.

| Minute 120 | Settler before | Settler now | Industrialist before | Industrialist now |
|---|---:|---:|---:|---:|
| Zwackau residents | 2,286 | 2,283 | 1,923 | 2,147 |
| Zwackau houses | 149 | 151 | 147 | 171 |
| Zwackau merchant houses | 44 | 48 | 22 | 28 |
| All residents outside Zwackau | 3,132 | 2,962 | 3,036 | 2,792 |
| Of whom in Utarsum | 1,267 | 963 | 1,061 | 981 |
| Total residents | 5,418 | 5,245 | 4,959 | 4,939 |
| Gold | 271,700 | 240,399 | 242,782 | 236,397 |
| Net operating income per minute | 4,942 | 5,490 | 2,950 | 3,324 |
| Cities ordering rolling housing | 3 | 3 | 1 | 1 |
| Cities adding houses | 5 | 5 | 3 | 3 |
| Mean CPU microseconds per tick | 24,017.5 | 26,540.3 | 24,347.4 | 27,296.4 |

Zwackau (7/0) led the Industrialist land ranking at minutes 0, 30, 60, 90 and 120. Utarsum (522/0) remained the saved home. Industrialist gained 224 residents in Zwackau and lost 244 elsewhere relative to the old run. Both arms ended with higher net operating income, less gold and fewer total residents. Tick cost rose about 10–12% in these runs. Logging, concurrent diagnostic replays and varying machine load limit timing comparisons.

## What the budget does

Improved AI checks full, growing houses against food, destination satisfaction and services, material lock and storage capacity. It forecasts up to a growth batch per eligible destination class, or one per class without a batch. New lots and their first ascent remain a separate forecast. The simulation still decides who rises after resident transfers. Classic and the save format are unchanged.

For discretionary construction in established districts, each ware retains at most the largest single eligible upgrade cost for that ware. A build spending no tools can proceed during a tools shortage. Replenishment and food producers are exempt from the repeat producer check. This calculation never books stock and releases the floor on loss of eligibility. Purchases, donor limits and district production use the new estimates. Industrialist can prioritize a material run to its growth capital after urgent food.

Zwackau started with 13 merchant houses. Industrialist achieved 15 promotions from 104 eligible attempts, previously 9 from 139. Of the 89 remaining material failures, 36 lacked wood alone, 50 tools alone and 3 both. Settler achieved 35 from 136, previously 31 from 138. Attempts can repeat for the same house. Industrialist produced 170 t of tools locally versus 123 t before, bought 126 t versus 160 t and shipped out none versus 22 t. Tool shortages still limit promotions.

## Is too much held back?

Each diagnostic below keeps buying, production, exports and shipping logic identical. Only the construction check varies. The queued variant requires the actual eligible house to occupy its destination class's upgrade slot. The unprotected variant always returns true from keeps_upgrades.

| Construction rule | Settler houses / merchants | Industrialist houses / merchants | Longest gap in material spending, minutes (S / I) |
|---|---:|---:|---:|
| Unprotected | 136 / 32 | 176 / 34 | 3 / 2 |
| Queued houses only | 134 / 39 | 167 / 31 | 8 / 2 |
| One eligible cost per ware | 151 / 48 | 171 / 28 | 3 / 6 |

The selected rule helped Settler on both counts. Industrialist ended five houses and six merchant houses behind the unprotected control. Restricting the floor to queued houses reduced housing in both arms relative to the selected rule. The controls show a possible Industrialist opportunity cost. They do not establish a universal optimum, since the paths diverge across the entire world.

A second replay counted rejected checks when free stock covered the proposed build's materials. Checks can repeat and other requirements can still fail. In Zwackau, 61 Settler and 62 Industrialist minutes included such a veto. Only four minutes per arm also showed zero construction spending on wood, tools and bricks. The longest consecutive overlap was two minutes for Settler and one for Industrialist. During the six-minute Industrialist gap (minutes 35–40) there were zero such vetoes and zero free tools at every minute end. There was no sustained direct construction freeze from the floor in this trace. Indirect effects remain possible.

## Reproduction and data

Follow the [baseline input hashes and bench procedure](growth-scope.md#reproduction-and-checks) with the Release tool from b510072e, SHA-256 af1344d7e199ab6d77c438065869262dcbcaf09d5a624196c367b74ce3f66f67. Run Settler then Industrialist sequentially with O1602_AI_LOG=1 and `bench INPUT --minutes 120 --period 5 --per-player --out END.o1602`. Read operating income from war_gold_for as in the baseline.

For diagnostics, replay without AI logging. At each minute end sample available stock and one-minute goods ledger flows, in 32 units per tonne. Count queued attempts in houses.cpp at the next-epoch check, categorizing by closed ascent, missing services, transfer below the threshold, lock, missing materials or ready. Count upgrade events separately. Every ready attempt succeeded. The before and observe replays reproduced their respective logged endpoint SHA-256 values. The veto traces also reproduced both new endpoints.

* [Summary and hashes](../../measurements/industrialist-upgrade-budget/summary.csv), [cities](../../measurements/industrialist-upgrade-budget/cities.csv), [districts](../../measurements/industrialist-upgrade-budget/districts.csv), [room and classes](../../measurements/industrialist-upgrade-budget/room.csv), [periods](../../measurements/industrialist-upgrade-budget/periods.csv)
* [Upgrade attempts](../../measurements/industrialist-upgrade-budget/promotions.csv), [construction and stocks](../../measurements/industrialist-upgrade-budget/construction.csv), [Zwackau vetoes](../../measurements/industrialist-upgrade-budget/holds.csv). The observe variant is the selected rule. Below full floor means at least one ware fell short of the combined per-ware maxima.
* Eight focused tests passed. The full suite ran 2,154 tests with the eight known local savegame failures and ten skips. Arena goldens passed unchanged. The warnings-as-errors build, both AI checks and clang-format 18 passed. Clang-tidy 18 reported the existing exception warning in world.hpp at line 591.

See the [tool chain follow-up](tool-chain.md) for the capital's own tool supply and the tick cost.
