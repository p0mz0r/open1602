# Merge of `origin/main` at `2820bfde` (2026-12-26)

The merge (`3a9fc519`) brings the weapon workshop fix (#1121) and the alliance changes (#1122, #1123). On the same
maps it is better than the branch before it, for the Industrialist and for everyone else.

**The seeds give other maps now.** #1063 changed the map generation. Results on seeds 17–20 from before this merge
(`fix-costs.csv`, `capital-supply.csv` and older) are from other maps and must not be compared with newer ones. The
first comparison made that mistake: it showed 2 → 6 collapsed Industrialists. The new base is `merge-2820.csv`.

**Correction, later the same day:** the 6 collapsed Industrialists are a lucky draw. The same build has 11 of 32 with other
start phases ([report](main-gate.md)), so part of the fall from 14 is chance. The residents hold: 890 against 930.

## Results

32 games per cell, seeds 17–20 with 8 start phases, 5 computers, 1,200 minutes. "Before" is `2c7b5338` with only #1063
added, so both columns play the same maps. ± is the standard error of the paired difference; four seeds are four maps.

| | Before | Merge | Change per game |
|---|---|---|---|
| Industrialists collapsed, of 32 | 14 | 6 | −0.25 ± 0.10 |
| Industrialist's residents | 570 | 930 | +360 ± 82 |
| All computers collapsed, of 160 | 43 | 30 | −0.41 ± 0.19 |
| All computers in debt at the end, of 160 | 36 | 21 | −0.47 ± 0.17 |
| Residents per game | 5,256 | 5,614 | +358 ± 171 |
| Residents per game without Industrialists | 5,068 | 5,457 | +390 ± 211 |

With the merge, games with an Industrialist have 157 ± 260 more residents than games without: no measurable difference.

**Which change does it:** the merge without #1121 has 14 collapsed Industrialists and 604 residents each, so #1121 brings
nearly all of the gain. Without #1122 and #1123 it is 9 and 858, too close to call.

**The conflicts change nothing.** The merge without #1121, #1122 and #1123 ends four full games (phase 0 of each seed)
byte for byte like "before".

**Open:** 4 of the 6 collapsed Industrialists are on seed 20. The cause is not traced; logs of four of the games are in
`C:\tmp\merge-2820\runs` (`-log`).

Seats: `measurements/bench/merge-2820.csv`, `merge-2820-no1121.csv`, `merge-2820-noally.csv`, `new-maps-before-merge.csv`.
Runs: `C:\tmp\merge-2820`, `abl-no1121`, `abl-noally`, `old-newmaps`, `m0`.
