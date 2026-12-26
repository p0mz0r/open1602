# Wood colony at the start (2026-12-26)

**Not merged.** The Industrialist grows faster for its first half hour and has lost that lead by minute 60. More of its
cities collapse than the rule allows (6 of 32). The code is only on the local branch `p0mz0r/wood-colony` (`36f2b4de`).

**Correction, later the same day:** the base has 11 of 32 with other start phases, 17 of 64 together
([report](main-gate.md)). The extra collapses are therefore mostly unproven; the missing gain stands.

**The idea** comes from the [player's game](human-games.md): the ship that founded the home goes on at once and founds a
second Kontor on a near wooded island. That island only has foresters. The home builds none of its own while the wood
is on its way, and after ten minutes only when it has too little wood for a house.

## Results

32 games per build, seeds 17–20 with 8 start phases, 5 computers, 1,200 minutes, one Industrialist in each. The base is
`merge-2820.csv`. The change is the mean of the paired games ± its standard error; four seeds are only four maps.

| Industrialist | Base | 5 foresters | Change | 3 foresters | Change |
|---|---|---|---|---|---|
| Collapsed, of 32 | 6 | 11 | +0.16 ± 0.10 per game | 13 | +0.22 ± 0.12 per game |
| Residents, minute 30 | 47 | 74 | +27 ± 3 | 63 | +16 ± 2 |
| Residents, minute 60 | 131 | 138 | +7 ± 4 | 131 | 0 ± 4 |
| Residents, minute 150 | 188 | 177 | −11 ± 9 | 187 | −1 ± 12 |
| Residents, minute 300 | 509 | 462 | −47 ± 44 | 467 | −42 ± 45 |
| Residents, minute 1,200 | 930 | 762 | −168 ± 130 | 612 | −318 ± 151 |
| All five computers' residents, minute 1,200 | 5,614 | 5,424 | −190 ± 271 | 5,187 | −427 ± 252 |

The additional collapses are 1.6 and 1.8 standard errors, so chance can explain part of them. There is no gain after
minute 60 to set against them. Three foresters are not better than five; the difference between the two is within chance.

## What the logs show

* The trip works: the second island is founded one to two minutes after the home. The start ship carries 44 t of wood and
  47 t of tools, enough for both.
* Between minutes 60 and 180 most logged games stay at 130 to 190 residents and about 1,000 gold, with and without the
  wood colony. More wood does not change that.
* In a logged seed 18 game (phase 0) a healthy home (638 residents) lost its houses and markets from minute 260 on, after a
  neighbour's stance turned hostile. The attack itself was not traced.
* A first version let the island become an ordinary raw-material colony after the next founding. It cost up to 350 gold a
  minute for spices nobody used, and 7 of 13 games collapsed. The results above are from the corrected version.

Seats: `measurements/bench/wood-colony-5.csv`, `wood-colony-3.csv`. Runs: `C:\tmp\wood5`, `C:\tmp\wood3`, logged games in
`C:\tmp\woodlogs`.
