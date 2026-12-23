# Did the colony-garrison rule wreck the off-arm phase-0 Settler?

**Verdict.** The rule causes the divergence, but indirectly. It built one tower for the Aggressor (seat 3), not for the Settler (seat 1). The Settler fell to a raid 3 hours later in a war that the changed game rolled differently. That is chaos from a small, legitimate perturbation, as far as one seed can show, and not a harm of the rule. No change to the rule is proposed.

## Runs

Old `5951561a` (`C:\tmp\industrialist-final\bin`), new `011f75c5` (`C:\tmp\industrialist-final-3\bin`), both with `O1602_AI_LOG=1`:

```
o1602-tool bench --players 5 --seed 17 --minutes 610 --period 30 --level 2 --ai open1602 --ai-phase 0 --per-player --industrialists 0 --out STEM.o1602
```

I ran 610 minutes, not 500: at 510 seat 1 is still level (899 people old, 797 new), and it collapses between 540 and 600. Every 30-minute seat sample up to 600 (cities, people, gold, units, castles) matches the unlogged 1,200-minute games, so logging did not change play. Logs, saves and scripts are in `C:\tmp\garrison-trace` (`run.sh`, `fd.py`, `seat.py`). The diff ignores the wall-clock microsecond fields.

| Minute | Seat 1 old (cities / people / gold / units) | Seat 1 new |
|---|---|---|
| 360 | 1 / 876 / 16674 / 19 | same |
| 390 | 1 / 712 / 28574 / 19 | 1 / 807 / 27197 / 20 |
| 540 | 4 / 1053 / 1623 / 25 | 4 / 984 / 1958 / 29 |
| 570 | 4 / 1145 / 8493 / 26 | 3 / 487 / −773 / 34 |
| 600 | 4 / 1287 / 12426 / 29 | 2 / 220 / −12497 / 0 |

## First divergence: 21685 s (minute 361), seat 3, city 18/0

The first differing pair is line 29264 of both filtered logs:

```
old  [ai 3 21685s] decision build id 21685450.0 cand 20809 city 18/0 cost 200 ...   (a market)
new  [ai 0 21687s] seen: player 1 cannons 5 (census 4)                              (seat 3 builds no market yet)
new  [ai 3 21690s] budget refuses room colony (now): cash 1980 ... cost 2000
```

Tower construction has no log line. The next goods ledger of 18/0 shows it (22200 s):

```
old  13:shipin=64
new  13:shipin=64,construction=64
```

64 units of cannons (ware 13) is one stone tower. They were shipped in, and the old build left them unspent. A city that is not home could spend them in both builds, and a home without the exception needs 65. Only the `delivered` branch (`ai_military.cpp:1000-1011`) separates the two, so the garrison rule fired, as designed. The tower's gold and materials delayed the market at 18/0 by 8 s. Seats 0, 1, 2 and 7 first differ at 21883 to 21967 s; for seat 1 it is seat 3's cannon census, 8 against 6.

**Supply hold ruled out.** `supply_hold` returns false unless the character is Industrialist (`ai_planner.cpp:579`). The seats are trader, settler, conqueror, aggressor and settler.

## Chain to the collapse

1. The wars reshuffle. At 23923 s seat 7 declares on seat 0 instead of seat 2. At 31398 s seat 1 declares on seat 2; in the old game it starts no war until 35758 s.
2. Seat 3's next raid picks another victim. The old game sends it to seat 0's empty outpost, the new one to seat 1's second city:

```
old [ai 3 32672s] surprise target city 21/0 of player 0: score 236, dominance 0 (power 912)
new [ai 3 32752s] surprise target city 15/0 of player 1: score 404, dominance 217 (power 1184)
new [ai 3 32954s] landing of ship 54 on island 15 against player 1: party 13x4 ... hostile soldiers seen 3
```

3. Three raiders survive and raze the city unopposed, while most of seat 1's army of about 30 is elsewhere:

```
new [ai 3 33014s] landing of ship 54, minute 1: 3 alive (3 ashore) ... defenders in the field HP 0/32 ... inhabitants 399
new [ai 3 33592s] ends the war on player 1: raid over
new [ai 3 33599s] attack starts the war on player 1
```

4. Seat 1 keeps recruiting past its budget and spends its cash on buildings. City 15/0 falls from 399 people (33000 s) to 42 (34200 s), its taxes from 905 to 82 a minute. Debt then disbands the army:

```
new [ai 1 33792s] recruits unit family 9 (upkeep 324 + 9, budget 90, civil 117, trade 151, gold 2538, ...)
new [ai 1 34240s] disbands a soldier in debt (36 left, gold -1198, upkeep 334 of 0)
new [ai 1 34923s] disbands a soldier in debt (4 left, gold -7513, upkeep 48 of 0)
```

5. At 35706 s 15/0 is gone. The home 22/0 shrinks from 550 to 220 people by 36000 s and stays in debt to the end.

## Harm or chaos?

* The tower did its job locally: seat 3 paid once and stayed solvent. Nothing in the log links it directly to seat 1. The links are many timing and strength decisions over 11,000 s.
* Ruin of one seat is ordinary here. In the **old** build's eight off-arm phases, seat 2 ends phase 450 with 198 people / −157,271 and phase 1050 with 85 / −379,578, and seat 3 ends phase 1050 with 0 people. The other seven phases are byte-identical between the builds.
* In phase 0 the effect is mixed at minute 1,200: seats 2, 3 and 7 end with more people, seats 0 and 1 with fewer. The total falls from 7,014 to 5,070 people.
* Limit: one seed, and one game in which the rule changed anything. This excludes a direct harm, not a small average one. Deciding that needs several seeds, not another trace.

## Proposal

Leave the garrison rule as it is. The weakness this game exposes is older and separate: about 30 soldiers did not stop three raiders in the owner's second city, while emergency recruitment (`emergency` in `Engine::recruit`, which ignores the budget) raised upkeep from 252 to 334. If a follow-up is wanted, look first at why no troops were moved to island 15 between 32954 and 33592 s. The smallest candidate, untested, is to let `emergency` exceed the budget only while the home army is smaller than the intruders' strength. It would change every character, so it needs its own benches.
