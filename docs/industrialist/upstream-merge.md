# Merge of upstream 0.9.7 and later: what it did to the Improved computers

26 December 2026. Merge `32c7a539` of `origin/main` (`e47b8e5a`) into `ae4787a1`.

**Verdict.** The merge alone costs residents and brings more collapses in games with Industrialists. The cause is
upstream's cost cutting before debt (`0c518115`, #1051), and a small fix removes it: the Industrialist's collapses go
from 12 to 2 of 32 seats, and residents are back at the old rules' level. Both are pushed to
the fork, and upstream took the fix (#1117, #1118).

## The cause and the fix

I logged the eight games in which the Industrialist collapses with the rule and not without it, both builds (the logged
end saves equal the unlogged ones). The rule starts when taxes less running costs would use up the gold within an hour.
Sales do not count, so it starts during normal growth, and then:

* **It tears down the ore mine as soon as it stands.** Ore counts as needed only once a smelter works it, and the mine
  comes first. The save-for-mine rule then saves for the next one. 22 mines in the first seven hours of seven of the
  eight games, up to nine in one; that city stayed near 200 residents for three hours.
* **It switches off tobacco and tobacco goods**, over 98% of the 2,334 switch-offs in those hours. The city was usually
  selling the goods, and its next class needs them. With them off the income turned positive, they went on, it
  turned negative again: about every ten seconds.

The eighth game (seed 19, phase 150) shows neither and is lost to a war. All four seed 19 collapses are cities razed by
neighbours; the four on seeds 17 and 18 end in debt. So the rule sets the city back, and war or debt finishes it.

**Fix** (`needed_wares`, `production_switches` in `ai_planner.cpp`): until the computer is 1,000 gold in debt, the next
class's goods, what sold in the last hour, ore and iron stay on. Up to 10,000 gold of debt the producers of ore and
iron are not torn down. With it the same eight games lose no mine and see 11 switch-offs.

| Build, 32 games per arm | Industrialist seats collapsed (by seed) | Residents with Industrialists | Collapses per game | Residents without |
|---|---|---|---|---|
| Merged | 12 (3/1/4/4) | 4839 | 1.62 | 5468 |
| Ore part only | 6 (2/1/2/1) | 5471 | 1.09 | not run |
| **Whole fix, all Improved computers** | **2** (0/1/0/1) | **5726** | **0.88** | 5177 |
| Whole fix, Industrialist only | 9 (2/2/2/3) | 5217 | 1.44 | as merged (2 controls byte-identical) |
| Old rules | 4 (0/1/1/2) | 5717 | 0.94 | 4967 |

* **With Industrialists, whole fix minus merged:** residents +887 ± 338 (by seed +2019 / +550 / +988 / -11), collapses
  -0.75 ± 0.22, in debt -0.56 ± 0.22.
* **Without Industrialists it may cost something:** residents -291 ± 292 (-376 / -735 / +69 / -123), collapses
  +0.22 ± 0.29, in debt +0.31 ± 0.23 against merged. Against the old rules it is +210 ± 327.
* **Limiting it to the Industrialist was my guess at the better version, and it was wrong.** Why the others' rule matters
  for the Industrialist's own collapses is not known; wars between neighbours are the likely link.
* Four maps, games on one map not independent: the errors are too small, and 2, 6 and 9 of 32 are not far apart.

## Why the old base no longer counts

Upstream #1029 changes the climates of generated islands, so each seed is another map now. The old rules lose too on
the new maps. All comparisons here use the new maps: 1,200 minutes, five players, phases 0 to 1050, seeds 17 to 20.

## Merged against the old rules

"Old rules" is `ae4787a1` with only `world_plan.cpp` from the merge. Per game, paired difference ± standard error.

| Arm | Games | Residents | Collapses | In debt | Industrialist seats collapsed |
|---|---|---|---|---|---|
| Industrialists on | 32 | 5717 → 4839 (-878 ± 334) | 0.94 → 1.62 (+0.69 ± 0.23) | 0.81 → 1.47 (+0.66 ± 0.20) | 4 → 12 |
| off | 32 | 4967 → 5468 (+501 ± 293) | 1.56 → 1.25 (-0.31 ± 0.23) | 1.06 → 0.94 (-0.12 ± 0.22) | |

Residents with Industrialists by seed: -2748, -286, -505, +26. Most of the loss is one map.

## One upstream rule off at a time

32 games with Industrialists each. Variant minus merged, so a plus in residents means the rule costs residents.

| Rule off | Upstream commit | Residents, all seats | by seed 17 / 18 / 19 / 20 | Collapses, all seats | Industrialist seats collapsed (merged: 12) |
|---|---|---|---|---|---|
| Cost cutting before debt | `0c518115` | **+883 ± 331** | +2626 / +501 / +867 / -463 | -0.50 ± 0.28 | **3** |
| Recruiting in every castle | `f99b6cc5` | +318 ± 296 | +1023 / -131 / +461 / -82 | -0.31 ± 0.23 | 5 |
| Woodcutter first | `760d9732` | +320 ± 205 | +1105 / +77 / +321 / -222 | -0.31 ± 0.18 | 10 |
| Razed Kontor rebuilt | `7cebaf7b` | +252 ± 162 | +304 / +284 / +503 / -83 | -0.16 ± 0.15 | 10 |
| Gathering before a storm | `282318bb` | 0 ± 6 | 0 / 0 / 0 / 0 | +0.03 ± 0.03 | 12 |

* **Cost cutting stands out.** Without it the residents are back at the old rules' level, and the Industrialist collapses
  less on all four maps (-0.25, -0.12, -0.50, -0.25 per game).
* **Every castle recruiting** is second for the Industrialist's collapses (-0.22 ± 0.11), but its residents barely move.
* **Gathering** changes 2 of 32 games. It can be left out of the search.

**Limits.** Four seeds are four maps, and games on one map are not independent, so the errors above are too small. Five
rules were tried, so one standing out is partly expected; the trace above settled it. All variants gain on seed 17, which suggests that the merged
games on that map were simply unlucky. The games without Industrialists were not run per rule, so it
is not known what switching a rule off costs there.

## Upstream without the Industrialist

32 logged games per build on `1307ea9a`: ore mines torn down before debt 125 → 0, switch-offs 34,888 → 5,270, but
residents +60 ± 290 and collapses +0.12 ± 0.23 per game, so no measurable gain there. The logs also show cannon
foundries and musket makers ordered and torn down in a loop, 3,805 times without the fix and more with it. Not fixed;
point 3 of #1117. Runs: `C:\tmp\up-base`, `C:\tmp\up-fix`.

## Data and commands

`python -I measurements/bench/queue.py ROOT 17,18,19,20 [ARMS]`, then `summarize.py`, `table.py` and
[ablation.py](../../measurements/bench/ablation.py); seats in `measurements/bench/*.csv`. Runs:
`C:\tmp\base-main` (merged, exe SHA `b4ab94b0…`), `C:\tmp\base-oldrules` (`6d0bb501…`), `C:\tmp\ablate\<rule>`; the
source of each variant is `C:\tmp\ablate-<rule>.patch` against `32c7a539`. All 288 games exit 0 with empty stderr.
The variants without cost cutting, woodcutter first and castles are reverts of the commit; without the Kontor rule
`restores_kontor` returns false; gathering reverts `engine/sim` only.

On the Ryzen 9 5950X, 12 at once: 64 games in 44 minutes, 32 games in about 23.

The merged build passes the full suite except the 8 known failures (2,263 run), clang-format 18 and both AI checks;
clang-tidy 18 finds only the two old issues. The Industrialist's rule moved to save key 66 and the protocol to 43,
because upstream took key 65 and protocols 41 and 42. Older saves of this branch read key 65 as the towers rule.

Fix runs: `C:\tmp\fix-costs` (whole), `fix-costs-mine`, `fix-costs-ind`; seats `measurements/bench/fix-costs*.csv`; all 130
games exit 0 with empty stderr. Logged games carry `-log` in their names in `C:\tmp\base-main\runs`,
`C:\tmp\ablate\costs\runs` and, to minute 420, `C:\tmp\fix-costs\runs` and `C:\tmp\trace\inst\runs`.
