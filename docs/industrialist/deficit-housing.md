# Houses during a deficit

30 December 2026, `p0mz0r/grez-housing` from `82deea27`. This is the housing part of what [Grez](grez.md) left to test.

## Cause

Grez had 40 houses, 40,127 gold and a recurring income of −846. Three places decide whether a city builds beyond its order:

* `first_need` raises the merchants' 40 houses to the number for the land (320) only if `district_growth_allowed` agrees. For the Industrialist that check fails on any negative `net_income`, whatever the gold.
* `develop_district` starts at 48 houses (`settling_district`), so it never saw Grez. It uses the same check, and `growth_batch` also returns 0 without a positive income.
* `need_houses` has no income check. It received 40 as its target and had nothing to do.

`luxury` weighs a deficit against the cash, so the colony went on growing while the taxpayers did not.

## Change

`deficit_houses` in `engine/sim/src/ai/ai_planner.cpp` gives `first_need` a higher target when the normal one is refused. It is asked only in the second pass over the orders, when nothing in the first pass was left to do. It returns the order's own number unless all of this holds:

| Check | Rule |
|---|---|
| Who | Industrialist, its growth capital, merchants' stage or later, income below zero. No colony or second city |
| Size | At most 48 houses (one district) above the order, so 88 for the merchants' first stage, and never more than the land's number |
| Pace | Fewer than four pioneer houses standing. One house a visit, through the usual search and task stack |
| Taxes | Four houses of settlers at the current rate pay more than the houses' running costs |
| Gold | The existing budget allows four houses. Cash less what colony and yard keep stays above the cushion now and in 30 minutes. The houses' future taxes and any trade surplus are not counted |
| Supply | `supplies_growth`, every good of every class at full ratio, all services. Food and the settlers' goods are made for the newcomers too, or the store covers the gap for 30 minutes |
| Materials | The house is affordable, ascents keep their materials, and neither a waiting mine nor a toolsmith is being saved for. With ore on an own island the capital's toolsmith stands first |

`district_growth_allowed` has a new scope, `Deficit`, which skips only the income check. Its other scopes are unchanged, and so are `develop_district`, `need_houses`, the budget functions, crops and frontier markets. All `need_houses` conditions still apply. Nothing new is saved, no random number is drawn, and the extra work is one scan of the houses and wares per visit.

At −846 the gold limit in the test lies between 29,000 and 30,000. The purse therefore stops the houses well before it is empty. Grez counts as heading for debt under the separate 60-minute rule (`heading_for_debt`). That rule still governs disbanding, switching off and tearing down, but it does not hold these houses.

## Test

`ai: a rich, supplied Industrialist capital adds a bounded district of houses during a deficit` in `tests/unit/test_ai.cpp` uses a synthetic city with 40 houses, 40,127 gold and −846:

* It builds at 40 and 87 houses and stops at 88. It adds nothing on small land or with four pioneer houses.
* It refuses little gold, a larger loss, gold kept for a founding, short food or cloth, discontent, missing services, no taxes, no wood, a waiting mine and a missing toolsmith.
* It refuses earlier stages and a city that is not the growth capital.
* Trader, Conqueror, Settler and Aggressor decide as before. Their stage orders never waited for the income.

On the old code only the cases that should now build fail.

## Grez replay

I applied just the housing change to a private build matching the recording and replayed minutes 105 to 110 offline. Grez stayed at 40 houses. All 296 logged house orders came on the first pass. In a separate diagnostic run I tried the deficit check on that pass too. Of 296 checks, 294 failed the reserve for house upgrades (291 of those also failed affordability) and two failed the budget. Moving the check earlier would not have helped here, so the order priority is unchanged.

The replay ended with 32,546 gold and 718 residents across the empire. The recording had 32,332 and 717. The replay shows why this build waited in that interval. It cannot establish why every later order failed or how the combined economic changes affect growth.

## Limits

* The full-ratio rule is strict. If a real capital lacks one good its people want, it still waits. The Grez diagnosis recorded `supplies_growth` but not every ratio, so whether this fires in that game must be checked in a run.
* Housing does not stop the cause of the loss, the colony's crop chains. Four houses pay a small part of −846.
* From 48 houses on, `develop_district` still does nothing during a deficit, including its services and tool chain. The stage orders remain the only source of those.
