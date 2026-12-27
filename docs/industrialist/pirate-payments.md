# Computers pay the pirates once (27 December 2026)

**Verdict: the fault is fixed, but it saves no city. Merged as a plain fault.** Collapses stay the same within chance (47 to 50 of 320 seats, Industrialist 13 to 15 of 64).
Computers end richer; residents do not change.

**The fault.** `Engine::buy_pirate_peace` paid every six seconds as long as the gold allowed it, half of the time while at peace
([traces](collapses-13.md)). **The change:** improved computers do not pay while there is peace, nor while an earlier payment still counts (about 53 game minutes).
Computers with the original's rules still pay every time.

**64 games** (seeds 17 to 20, 16 start phases, one Industrialist per game, 1,200 minutes; base `raid-towers.csv`, same maps and phases):

| | Collapsed, base | Collapsed, fix | Residents, base | Residents, fix | Change per seat (± SE) | Median gold, base | Median gold, fix |
|---|---|---|---|---|---|---|---|
| Industrialist | 13 | 15 | 985 | 1,007 | +21 ± 63 | 55,040 | 77,714 |
| Aggressor | 11 | 11 | 1,220 | 1,254 | +34 ± 74 | 110,054 | 171,728 |
| Conqueror | 8 | 7 | 1,198 | 1,197 | 0 ± 60 | 101,897 | 192,507 |
| Settler | 9 | 11 | 1,207 | 1,221 | +14 ± 63 | 175,574 | 277,894 |
| Trader | 6 | 6 | 1,202 | 1,197 | -5 ± 54 | 198,322 | 203,830 |
| All (320 seats) | 47 | 50 | 1,162 | 1,175 | +13 ± 28 | 112,602 | 167,574 |

* **Gold:** +92,800 ± 55,300 per game for its five seats, 38 of 64 games richer. Likely, not certain. At minute 300 there is no difference, because hardly anyone can pay by then.
* **Not better, perhaps worse:** seats in debt 34 to 44, without residents 7 to 10, seats that lose 40 % of their residents within 30 minutes 36 to 46
  (17 gone, 27 new, p = 0.17). Within chance, but every one of these counts points the wrong way. Richer attackers or more pirate raids are possible reasons; neither was checked.
* **By map** the Industrialist gains residents on 17, 18 and 19 and loses on 20 (747 to 558, 3 to 6 collapsed).
* The bench was not logged, so the number of payments with the fix was not counted; the unit test covers the rule.

The bench tool still ran without the rule's own values for some buildings and ships (see [seed 19](human-games.md)); both sides have the same gap.

Seats: `measurements/bench/pirate-payments.csv`. Runs: `C:\tmp\pay64`.
