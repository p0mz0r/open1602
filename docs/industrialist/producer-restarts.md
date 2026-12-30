# Restarting idle producers

30 December 2026, `p0mz0r/grez-restart` from `82deea27`. Industrialist only. The case comes from [Grez](grez.md). Verified on synthetic fixtures and in four pairs of games, which led to a [correction](#only-in-debt-or-just-out-of-it). No game has reached a debt like Grez's yet.

## Cause

`production_switches` runs for one city at each refresh (`refresh_city`, its only caller, at most every 5.1 seconds, the towns [in turn](refresh-turns.md)). Below −1,000 gold with a negative income it stops full producers (`lean`), and while the gold runs out it stops what no city needs (`saving`). Both holds depend on the gold and income of that moment:

- Once a sale lifts the gold past −1,000, `lean` ends, and wares that sold in the last hour or that the next class will want count as needed again.
- When everything is off, the income without the running costs can reach zero, which ends `saving` as well.

Nothing then asked what a restart costs. Every idle producer with room in store started in the same visit. The costs brought the debt back, the holds returned, and the next sale repeated it. That fits the short jumps of Grez's building costs from 989 to 1,579 a minute.

`goods_short` cannot limit this: a producer that is off keeps the statistics of its last minutes, so it still counts as supply.

## Rule

The rule applies in debt, and in the hour after a deep debt ([below](#only-in-debt-or-just-out-of-it)) if gold and income would not carry all idle producers of the city for an hour (`heading_for_debt` with what they cost running beyond standing idle). Otherwise nothing changes. Where it applies:

1. **Needed producers start** (`wanted_producers`), in debt too. They also stay on when the debt rules would stop them, so the next visit does not undo the restart.
2. **All others wait** until the gold is at least 0 and the income, less the cost of all needed restarts in every city, pays for them one by one. While in debt, a surplus pays off the debt first.

The income already contains what earlier visits started, in this city and the others, so repeated visits cannot add up to more than it carries. No counter is kept, and nothing is saved.

### Only in debt or just out of it

The first version applied whenever the gold would not carry the restarts for an hour. That is the normal state of a new town, whose costs outrun its taxes. In three of four games it kept a butcher or foresters off at minutes 14 to 27, with 769 to 3,296 gold in hand, and the Industrialist had 211 fewer residents on average at minute 300.

`sold_out_of_debt` now looks back through the last hour of the cities' books (`city_history`, already saved) and works out what the gold was: the gold now, less taxes and trade since, plus running costs and the army. The trade figures are averages that fade by a fifteenth a minute, so what they still hold is added. That covers a sale of the running minute, before its books are closed, and recent sales by ship. The rule applies if the gold was below −1,000 (`kLeanMoney`, where the debt starts to switch producers off) and either

- nothing was built since, so the sum is close to exact, or
- taxes fell short of costs since, so only sales can have lifted it.

The books do not show what buildings cost, so a town that builds looks poorer in the past than it was. In the openings of the four games this error came to several hundred gold. The two conditions and the −1,000 keep it from counting as debt there.

### What counts as needed

| Use | Amount |
|---|---|
| Food and goods | What the inhabitants use now |
| Wood, tools, bricks the city bids for | The bid's limit within a quarter of an hour, since making them costs less than buying |
| Wood and tools otherwise | Up to 4 t in store, urgently below that |
| Tools once they may be sold | All toolsmiths, as before (`tools_pay`) |
| Swords, muskets, cannons | As wood, during a war, while arming, or under threat |
| Exports | Only what sold in both of the last two half hours, and only if those sales pay for the whole chain they add. One large sale starts nothing |

Each use is met by running producers of the city first, then by what ships landed in both half hours (not once less than 1 t is left), then by idle producers of the city, and then by other cities. Each chosen workshop adds its raw materials as a further use, down the chain. A workshop whose raw material nobody can bring covers nothing.

Idle producers start for a use when the store holds less than 30 minutes of it, or less than 4 t. They remain needed up to 60 minutes, or 10 t. Between the two nothing switches. No producer starts for a good that lies in another city in sufficient amount, because more of it there would not reach the people any sooner.

There is no fixed cap. The number of restarts follows from use and income.

## Evidence

Seven tests named `ai restarts:` in `tests/unit/test_ai.cpp`. The first five fail on the engine of `82deea27` and pass with the change. The Settler in the first one is the control. The last two came with the correction: the solvent town fails with the first version, and the Grez sale fails if only actual debt counts.

| Test | Before | Now |
|---|---|---|
| 81 idle producers (54 plantations, 27 workshops), gold from −3,000 to −900 and 600, store full | All 81 start, 1,080 a minute | None starts |
| The same with the goods used up | All 81 | Three plantations and three workshops, 75 a minute. Six further visits on both sides of the limits switch nothing |
| Settler, same fixture (control) | All 81 | All 81, unchanged |
| One sale of 52 t for 6,208 gold, or a steady ton a minute at 10 gold | All 81 | None |
| A steady ton a minute at 100 gold | All 81, 1,080 a minute | Two workshops, 20 a minute, which stay on in debt. The leaves in store last, so no plantation starts |
| Income of 201, two cities, repeated visits | All 81, income −879 | 15 start, income 1. Later visits add none, and more start after taxes rise. None while in debt |
| Food, wood, tools, iron and ore at zero, gold −3,000, −900 and 600 | Smith waits for 4 t of iron | Fisher, forester and mine start at once, smelter and smith as their material arrives. No tobacco |
| 27 stopped mills, no cloth, 114 t of wool, gold from −20,000 to 600, with and without earlier deliveries | All 27 start | One mill starts at the first visit and stays on |
| New town: 769 gold, −15 a minute, four foresters and a fisher idle, 10 t of wood and food; books empty, of losses, of growth with building, or with a sale of 1,500 | The first version starts none | All five start |
| Grez's sale: −2,605 gold, −270 a minute with everything off, 6,208 from a sale, wood built with at once | | None starts, seconds after the sale or in the next 38 minutes (6 for a sale by ship) |
| The same with an income of 30 | | Three workshops, which that income pays for |

Gold of 1,000,000 still starts all 81.

### Games

Four games of 300 minutes, seeds 3, 17, 18 and 19, phase 0, five players, one Industrialist in the same seat. Control `ef7a5c21`; first version `149e7b1e`, which also has the [crop](crop-capacity.md) and [housing](deficit-housing.md) changes; corrected version on top of `49e85de8`.

| At minute 300 | Control | First version | Corrected |
|---|---:|---:|---:|
| Residents, seed 3 | 913 | 747 | 852 |
| Residents, seed 17 | 545 | 622 | 642 |
| Residents, seed 18 | 972 | 535 | 874 |
| Residents, seed 19 | 789 | 471 | 802 |
| Residents, mean difference to the control | | −211 ± 111 | −12 ± 43 |
| Taxes less running costs a minute, mean difference | | −245 ± 130 | +98 ± 91 |
| The same, averaged over the whole game | | −24 ± 28 | +64 ± 28 |

(± is the standard error of four pairs.)

- **Openings are those of the control.** The first difference comes at minutes 157.7, 186.2, 107.6 and 146.6 instead of 13.7, 186.2, 26.6 and 22.6. In seeds 3, 17 and 18 the restart rule is not the cause: the control orders a plantation there or has just done so, and the new version does not go on with the crop. In seed 19 it is the restart rule.
- **The rule applied in 1, 12, 0 and 2 minutes** of the four games, none before minute 145. No sampled gold was below zero, so these are not real debts. They are towns that lived on sales while taxes fell short, and whose building costs the books do not show.
- Four games show that the clear loss is gone. They do not show a gain.

First version, build: `ci` preset as Release with `O1602_WARNINGS_AS_ERRORS=ON`, LLVM-MinGW clang, 2 jobs. All unit tests: 2,519 run, 1 failed. The failure (`history edition: Game.dat and the savegames…`) also occurs in the build of `82deea27`. `check_ai_view.py origin/main` and `check_ai_constants.py origin/main`: both pass.

## Limits

- No measured game reached a deep debt. The effect on Grez itself, on collapses and on tick time is open.
- An hour after the debt the protection ends. If everything is still off and the gold is above zero, all may start together once. The next hour is protected again if that leads below −1,000.
- A sale that lifts a debt of less than 1,000 gives no protection. The restart may then bring one deeper debt.
- Sales by the own ships show only in the fading average, so their protection lasts about ten minutes in the Grez case and not an hour.
- Heavy building paid by sales while taxes fall short can still look like a past debt, as in the games above.
- A treasury that carries all of a city's restarts for an hour still starts them together.
- A producer is counted at half its full rate at least, because old statistics say little. Where plantations with few fields make less, too few may start, and people can go short of a good while the computer is poor. For food this does not apply once less than a quarter of an hour is in store.
- Cargo already at sea is not counted.
- A producer that already runs is stopped by the rules as before. This change does not reduce surplus that never went off.
- Building orders and `shed_producers` are untouched. A producer kept idle longer by this rule still costs its idle upkeep, and `shed_producers` may judge it by its own rules.
