# Merge of upstream 0.9.7 and later: what it did to the Improved computers

26 December 2026. Merge `32c7a539` of `origin/main` (`e47b8e5a`) into `ae4787a1`.

**Verdict.** The merge is not cleared. In games with Industrialists it costs residents and brings more collapses;
without them it looks harmless. The main suspect is upstream's cost cutting before debt (`0c518115`, #1051): with that
one rule off, the Industrialist's collapses go from 12 to 3 of 32 seats. How the rule does the harm is not known yet.
The merge is a local commit and has not been pushed.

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
rules were tried, so one standing out is partly expected. All variants gain on seed 17, which suggests that the merged
games on that map were simply unlucky. No game was logged. The games without Industrialists were not run per rule, so it
is not known what switching a rule off costs there.

## Next

1. Trace it: log two or three seed 17 and 19 games in which the Industrialist collapses merged but not without the cost
   rule, and see what `shed_producers`, `shed_public` or `saving_costs` closes, and when. The rule now starts when the
   gold would be gone within an hour; before, it waited for 1,000, 5,000 or 10,000 gold of debt. Our growth spends
   gold down on purpose, so the early start may close producers the Industrialist needs. This is a guess.
2. Fix it in our branch or report it upstream, then run both arms.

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
