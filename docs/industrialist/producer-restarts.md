# Restarting idle producers

30 December 2026, `p0mz0r/grez-restart` from `82deea27`. Industrialist only. The case comes from [Grez](grez.md). Verified on synthetic fixtures. No game has been played with it yet.

## Cause

`production_switches` runs for one city at each refresh (`refresh_city`, its only caller, at most every 5.1 seconds, the towns [in turn](refresh-turns.md)). Below −1,000 gold with a negative income it stops full producers (`lean`), and while the gold runs out it stops what no city needs (`saving`). Both holds depend on the gold and income of that moment:

- Once a sale lifts the gold past −1,000, `lean` ends, and wares that sold in the last hour or that the next class will want count as needed again.
- When everything is off, the income without the running costs can reach zero, which ends `saving` as well.

Nothing then asked what a restart costs. Every idle producer with room in store started in the same visit. The costs brought the debt back, the holds returned, and the next sale repeated it. That fits the short jumps of Grez's building costs from 989 to 1,579 a minute.

`goods_short` cannot limit this: a producer that is off keeps the statistics of its last minutes, so it still counts as supply.

## Rule

Before each visit the Industrialist adds up what all idle producers of the city would cost running beyond standing idle. If its gold and income carry that for an hour (`heading_for_debt`) and it is not in debt, nothing changes. Otherwise:

1. **Needed producers start** (`wanted_producers`), in debt too. They also stay on when the debt rules would stop them, so the next visit does not undo the restart.
2. **All others wait** until the gold is at least 0 and the income, less the cost of all needed restarts in every city, pays for them one by one. While in debt, a surplus pays off the debt first.

The income already contains what earlier visits started, in this city and the others, so repeated visits cannot add up to more than it carries. No counter is kept, and nothing is saved.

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

Five tests named `ai restarts:` in `tests/unit/test_ai.cpp`. All five fail on the engine of `82deea27` and pass with the change. The Settler in the first one is the control.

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

Gold of 1,000,000 still starts all 81.

Build: `ci` preset as Release with `O1602_WARNINGS_AS_ERRORS=ON`, LLVM-MinGW clang, 2 jobs. All unit tests: 2,519 run, 1 failed. The failure (`history edition: Game.dat and the savegames…`) also occurs in the build of `82deea27`. `check_ai_view.py origin/main` and `check_ai_constants.py origin/main`: both pass.

## Limits

- Not measured in a game. The effect on Grez, on collapses and on tick time is open.
- A treasury that carries all of a city's restarts for an hour still starts them together.
- A producer is counted at half its full rate at least, because old statistics say little. Where plantations with few fields make less, too few may start, and people can go short of a good while the computer is poor. For food this does not apply once less than a quarter of an hour is in store.
- Cargo already at sea is not counted.
- A producer that already runs is stopped by the rules as before. This change does not reduce surplus that never went off.
- Building orders and `shed_producers` are untouched. A producer kept idle longer by this rule still costs its idle upkeep, and `shed_producers` may judge it by its own rules.
