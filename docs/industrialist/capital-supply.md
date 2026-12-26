# The capital orders what holds its growth back

26 December 2026. Follows [giant capital](giant-capital.md). Candidate, not merged.

**Verdict.** On 9 Gigantes the capital no longer stops at minute 840: at 1,200 it has 619 houses and 11,323 residents
against 436 and 8,536, and the seat 23,934 residents against 19,967. One save, one game per build.

## Why it stopped

I logged 20 minutes from the hourly saves of the old game, with trace lines naming the check that refuses growth.

| From minute | Checks | Refused | By |
|---|---|---|---|
| 600, 720 | 24 | 0 | |
| 780 | 22 | 14 | cloth |
| 840 | 75 | 75 | cloth |
| 900 | 106 | 106 | cloth 93, alcohol 13 |
| 960 | 190 | 190 | cloth |
| 1,080 | 126 | 126 | cloth 114, spices 8, tobacco goods 4 |

Food, income and public services refused nothing. Only the first good found short is named. At 840 the capital made
about 36 t of cloth a minute, used 54 and had none in store. `develop_district` orders more workshops and crops, but
only after the same check, so a capital short of a good never ordered more of it. This settles what
[giant capital](giant-capital.md) could only infer.

## The change

`Growth::Supply`: when the residents' goods, or a public building some house lacks, are what refuses growth, the Industrialist's capital still goes through
`develop_district`, orders services, food, workshops and crops, and builds no houses. Food, income and the debt checks
hold as before. Other characters and cities are unchanged.

## Result

9 Gigantes from the old game's minute 780 save, played hourly to 1,200 with both builds.

| Minute | Unchanged: houses / residents | Candidate |
|---:|---:|---:|
| 840 | 452 / 7909 | 453 / 7899 |
| 960 | 443 / 8421 | 460 / 8433 |
| 1,020 | 441 / 8483 | 500 / 9388 |
| 1,080 | 445 / 8541 | 552 / 10359 |
| 1,140 | 442 / 8557 | 584 / 10797 |
| 1,200 | 436 / 8536 | 619 / 11323 |

Weaving mills 12 against 25 at the end, tobacco works 18 against 31, butchers 35 against 53. The candidate needs about
three hours to rebuild the supply before houses follow. It ends with 5.9 million gold against 6.3. At 1,200 every good
of its people is fully supplied except in single moments (clothes at 1,140); food is now what holds most visits.

## Normal maps

32 games with Industrialists, seeds 17 to 20, 1,200 minutes, against the build with the cost cutting fix: 29 end byte
for byte the same, because their capitals rarely get this far. All three that differ are on seed 18: the Industrialist
ends at 690 residents instead of 1,211, 1,606 instead of 1,493, and 2,210 instead of 1,854. Collapses stay at 2 of 32,
residents per game 5,720 against 5,726. So it does no visible harm there, but three games are little evidence.

## Limits and method

One save and one game per build, and the old saves were made by an earlier build. The Settler twin was not played.
Data and scripts: `measurements/capital-supply/`; runs `C:\tmp\grow\runs`, trace logs `C:\tmp\grow\*.err`.
