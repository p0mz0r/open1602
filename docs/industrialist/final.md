# Industrialist · Final checks

Base `p0mz0r/industrialist` at `3732380e`, tool options in `5951561a`. These checks
cover both pools at 600 minutes and the old pool at 1,200 minutes on that build, then
[both pools at 1,200 minutes, fixed-seat pairs and two 9 Gigantes games on the final
build](#final-build). A verdict on balance still needs more seeds.

## Tool options

- `o1602-tool aggressor <in> [<out>] [--player N] [--character 1-5]`: deals any
  character (1 trader, 2 conqueror, 3 settler, 4 aggressor, 5 industrialist); default 4,
  so earlier commands do the same. 0 and above 5 fail with an error and write nothing.
  Checked by hand: `--player 0 --character 5` on a fresh save lists seat 0 as
  `industrialist` on reading back; `--character 0` and `6` exit with the error, no file.
- `o1602-tool bench --industrialists 0|1`: a fresh game's pool after `Rules::started()`;
  0 is the legacy four-character pool, 1 (and the default) the new one; ignored with
  classic AI and for saves, which keep their rules. Checked by the runs below: no
  Industrialist in any off-arm seat, exactly one in every on-arm game (read back from
  the end saves with `o1602-tool aggressor END.o1602`).
- Both options are also whole-number options (`kNumbers`): a non-number value fails.
- No unit test: the tool has none for `cmd_aggressor`/`cmd_bench` (both need the game
  data). The full test suite was not run; only `o1602-tool` was built (`build/werror`,
  Release, `-DO1602_WARNINGS_AS_ERRORS=ON`, clang) and clang-format 18 checked.

## Frozen build

`C:\tmp\industrialist-final\bin\o1602-tool.exe`, SHA-256
`5bb61bfa530d5735365e15a5b4c939631e8b5fea6899b4df45899ebbd8c29e7c` (commit `5951561a`).
It needs `C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin` on PATH (no
DLLs were copied); `run.ps1` sets it.

## Commands

One run (stdout, stderr, characters and `exit= wall_s= sha256=` go to
`C:\tmp\industrialist-final\runs\s<seed>-m<minutes>-p<phase>-i<arm>.{out,err,chars,meta,o1602}`):

```powershell
powershell -File C:\tmp\industrialist-final\run.ps1 -Arm 1 -Phase 300 [-Seed 17] [-Minutes 600]
# runs: o1602-tool bench --players 5 --seed 17 --minutes 600 --period 30 --level 2 --ai open1602
#       --ai-phase PHASE --per-player --industrialists ARM --out STEM.o1602   (O1602_AI_LOG unset)
#       then o1602-tool aggressor STEM.o1602 > STEM.chars
python -I measurements/industrialist-final/summarize.py C:\tmp\industrialist-final\runs measurements/industrialist-final/seats-600.csv
python -I measurements/industrialist-final/tables.py measurements/industrialist-final/seats-600.csv
```

Copies of `run.ps1`, `lane.ps1` (one arm's phases in sequence) and the two scripts are in
`measurements/industrialist-final/`. Two runs at a time (one lane per arm); a 600-minute
five-seat game takes 133-193 s wall here.

## 600 minutes, seed 17, phases 0 / 300 / 600 / 900

Cells: **character: residents / gold / cities** at minute 600; Industrialist in bold. A
collapse is an end below 70 % of the seat's peak (docs/ai-measurement.md). Seat 7 is the
fifth computer (neutral factions sit between). Every run exited 0, reached minute 600,
wrote nothing to stderr (no assertion, crash or stall). Full SHA-256s and peaks in
[seats-600.csv](../../measurements/industrialist-final/seats-600.csv).

### Industrialists off (`--industrialists 0`)

| Phase | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 7 | Total | Wall s | End save SHA-256 |
|---|---|---|---|---|---|---|---|---|
| 0 | trader: 969 / 36360 / 4 | settler: 1287 / 12426 / 4 | conqueror: 660 / 4507 / 3 | aggressor: 1428 / 90173 / 3 | settler: 836 / 1947 / 3 | 5180 / 145413 / 17 | 151 | `2698E7952B412616` |
| 300 | trader: 1222 / 77931 / 4 | trader: 641 / 62800 / 1 | conqueror: 1162 / 8892 / 4 | aggressor: 557 / 106162 / 1 | settler: 564 / 60390 / 1 | 4146 / 316175 / 11 | 133 | `B7EF6C7488901197` |
| 600 | trader: 1851 / 59281 / 4 | trader: 1131 / 76370 / 4 | conqueror: 899 / 1456 / 2 | aggressor: 1437 / 4016 / 4 | settler: 1058 / 17555 / 4 | 6376 / 158678 / 18 | 193 | `55639C98EC47EA6B` |
| 900 | trader: 911 / 18102 / 4 | settler: 1546 / 87407 / 4 | conqueror: 888 / 3807 / 4 | aggressor: 1658 / 38190 / 4 | settler: 556 / 35480 / 2 | 5559 / 182986 / 18 | 162 | `6EE0B4BD729CF3C6` |

### Industrialists on (`--industrialists 1`)

| Phase | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 7 | Total | Wall s | End save SHA-256 |
|---|---|---|---|---|---|---|---|---|
| 0 | conqueror: 2144 / 47488 / 3 | aggressor: 1793 / 45435 / 3 | settler: 591 / -166 / 2 | **industrialist: 1387 / 56198 / 4** | trader: 944 / 3484 / 4 | 6859 / 152439 / 16 | 193 | `42318817736C7BAD` |
| 300 | conqueror: 1299 / 2042 / 3 | aggressor: 1390 / 108808 / 4 | settler: 1025 / 1355 / 3 | **industrialist: 1137 / 45655 / 3** | trader: 1016 / 51648 / 3 | 5867 / 209508 / 16 | 172 | `ABB7057407FB227A` |
| 600 | conqueror: 1189 / 79151 / 4 | aggressor: 2021 / 64646 / 4 | settler: 1273 / 3990 / 3 | **industrialist: 837 / 1125 / 2** | trader: 0 / -265 / 0 (collapse, peak 208) | 5320 / 148647 / 13 | 164 | `2A0D533D8A04412F` |
| 900 | conqueror: 1568 / 114682 / 4 | **industrialist: 54 / -67711 / 1 (collapse, peak 865)** | settler: 968 / 1615 / 3 | aggressor: 1632 / 45619 / 4 | trader: 1378 / 1655 / 4 | 5600 / 95860 / 16 | 148 | `339D4CD1EA9DA6F8` |

| Arm | Mean residents | Mean gold | Mean cities | Collapses |
|---|---|---|---|---|
| Off | 5315 | 200813 | 16.0 | 0 / 20 seats |
| On | 5912 | 151614 | 15.25 | 2 / 20 seats |

On the on arm the Industrialist ended 1387, 1137, 837 and 54 residents. In phases 0 and
300 it is mid-field (3rd and 3rd of 5 by residents); in phase 600 it is 4th with 1125
gold, while seat 7 (trader) was wiped out (0 cities from a peak of 208); in phase 900
seat 1 drew it and collapsed to one city, 54 residents and −67,711 gold from a peak of
865. Investigate the phase-900 debt by rerunning the same command with
`O1602_AI_LOG=1`. The save is deterministic. Four phases on one seed
give n=4 per arm: residents +597 on, gold −49,199 on, both inside the noise of this
spread; no significance claim.

## 1,200 minutes, industrialists off

Seed 17, five computers, two runs at a time, AI logging off. All eight games used
the frozen build at `5951561a`, SHA-256
`5bb61bfa530d5735365e15a5b4c939631e8b5fea6899b4df45899ebbd8c29e7c`.

```powershell
foreach ($p in 0,150,300,450,600,750,900,1050) { powershell -File C:\tmp\industrialist-final\run.ps1 -Arm 0 -Phase $p -Minutes 1200 }
```

All eight reached minute 1,200, exited 0 and left stderr empty. No crashes or stalls.
No seat drew an Industrialist. In phases 0, 300, 600 and 900, every seat matched the
earlier off-arm character, residents, gold and cities at minute 600. Cells show
**character: residents / gold / cities**. Full end-save hashes, 30-minute sample
peaks and run status are in [seats-1200-off.csv](../../measurements/industrialist-final/seats-1200-off.csv).

| Phase | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 7 | Total | Wall s | End save SHA-256 |
|---|---|---|---|---|---|---|---|---|
| 0 | trader: 1843 / 397760 / 4 | settler: 1942 / 640213 / 4 | conqueror: 857 / 4136 / 3 | aggressor: 1370 / 270991 / 3 | settler: 1002 / 70723 / 4 | 7014 / 1383823 / 18 | 608 | `25E4BB95BC2E7AD0` |
| 150 | trader: 2481 / 142046 / 4 | trader: 1620 / 884431 / 4 | conqueror: 14 / 9795 / 1 (collapse, peak 310) | aggressor: 1637 / 18040 / 4 | settler: 1279 / 291702 / 4 | 7031 / 1346014 / 17 | 727 | `B73680D805ABFD18` |
| 300 | trader: 715 / 72146 / 1 (collapse, peak 1262) | trader: 1136 / 120845 / 4 | conqueror: 2184 / 327211 / 4 | aggressor: 979 / 256633 / 4 | settler: 1486 / 74163 / 4 | 6500 / 850998 / 17 | 607 | `B894BA61D6EE7B51` |
| 450 | trader: 881 / 131208 / 2 | aggressor: 831 / 122244 / 4 (collapse, peak 1230) | conqueror: 198 / -157271 / 3 (collapse, peak 1117) | aggressor: 2129 / 270097 / 4 | settler: 645 / -46994 / 3 (collapse, peak 1374) | 4684 / 319284 / 16 | 664 | `A8F69363EBD6CC44` |
| 600 | trader: 2439 / 639451 / 4 | trader: 1299 / 627240 / 4 | conqueror: 908 / 1988 / 2 | aggressor: 1714 / 31948 / 3 | settler: 1171 / 5276 / 4 | 7531 / 1305903 / 17 | 672 | `C9C6EE2B2AE3229B` |
| 750 | trader: 2011 / 607540 / 4 | conqueror: 2356 / 679607 / 4 | conqueror: 675 / 6605 / 3 | aggressor: 1754 / 298771 / 4 | settler: 1011 / 64609 / 1 | 7807 / 1657132 / 16 | 696 | `D8C53F071C9C4B20` |
| 900 | trader: 635 / 1634 / 1 (collapse, peak 982) | settler: 1699 / 165958 / 4 | conqueror: 1131 / 151963 / 4 | aggressor: 2122 / 85576 / 4 | settler: 777 / 18976 / 1 | 6364 / 424107 / 14 | 620 | `B24ABA330F717BE6` |
| 1050 | trader: 2003 / 367620 / 4 | aggressor: 2625 / 599779 / 4 | conqueror: 85 / -379578 / 4 (collapse, peak 970) | aggressor: 0 / 61 / 0 (collapse, peak 612) | settler: 1239 / 81476 / 4 | 5952 / 669358 / 16 | 507 | `9C7BC83E0EC408EC` |

Mean totals per game were **6,610.375 residents, 994,577.375 gold and 16.375 cities**.
Eight of 40 seats across five games ended below 70% of their sampled peak. Only
the phase-1050 aggressor in seat 3 lost every city (612 residents to zero). Two
conquerors ended below 10% of peak, both in seat 2. Phase 150 fell from 310 to 14
residents with one city left. Phase 1050 fell from 970 to 85 with four cities and
−379,578 gold. Phase 450 had the most collapses (three) and the lowest total
population (4,684). These losses occurred in the old pool. The rerun on the
[final build](#final-build) replaces this table, which stays as history.

## Final build

23 December 2026, `p0mz0r/industrialist` at `011f75c5` (supply hold, colony garrison).
Built like the frozen build above (`build/werror`, Release, clang, warnings as errors,
zlib from `C:\tmp\open1602-release-deps`), no warnings. Every game below uses only
`C:\tmp\industrialist-final-3\bin\o1602-tool.exe`, SHA-256
`b54936cf1a64671db3e43188a7860fe17212295378e39edd1a9dc3c2464060f5`. The unit tests were
not run.

All 24 games exited 0 and reached their last minute with no crash or stall. The unlogged
ones left stderr empty. At most two ran at once.

```powershell
python -I C:\tmp\industrialist-final-3\queue.py   # all 24 games, finished ones skipped
python -I measurements/industrialist-final/summarize.py C:\tmp\industrialist-final-3\runs measurements/industrialist-final/seats-1200-final.csv
python -I measurements/industrialist-final/tables.py measurements/industrialist-final/seats-1200-final.csv
python -I measurements/industrialist-final/pairs.py C:\tmp\industrialist-final-3\pairs 3 measurements/industrialist-final/pairs.csv
```

`queue.py`, the runner (`run-final.ps1`) and the pair preparation (`pairs-make.sh`) are
copied to `measurements/industrialist-final/`.

## 1,200 minutes, final build, both arms

Seed 17, five computers, level 2, logging off. Cells as above. Data:
[seats-1200-final.csv](../../measurements/industrialist-final/seats-1200-final.csv).

### Final build, Industrialists off (`--industrialists 0`)

| Phase | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 7 | Total | Wall s | End save SHA-256 |
|---|---|---|---|---|---|---|---|---|
| 0 | trader: 458 / 556 / 1 (collapse, peak 921) | settler: 50 / -198904 / 1 (collapse, peak 984) | conqueror: 1254 / -5428 / 4 | aggressor: 2056 / 231000 / 4 | settler: 1252 / 25119 / 3 | 5070 / 52343 / 13 | 439 | `8DAC913AC524AD4A` |
| 150 | trader: 2481 / 142046 / 4 | trader: 1620 / 884431 / 4 | conqueror: 14 / 9795 / 1 (collapse, peak 310) | aggressor: 1637 / 18040 / 4 | settler: 1279 / 291702 / 4 | 7031 / 1346014 / 17 | 657 | `B73680D805ABFD18` |
| 300 | trader: 715 / 72146 / 1 (collapse, peak 1262) | trader: 1136 / 120845 / 4 | conqueror: 2184 / 327211 / 4 | aggressor: 979 / 256633 / 4 | settler: 1486 / 74163 / 4 | 6500 / 850998 / 17 | 572 | `B894BA61D6EE7B51` |
| 450 | trader: 881 / 131208 / 2 | aggressor: 831 / 122244 / 4 (collapse, peak 1230) | conqueror: 198 / -157271 / 3 (collapse, peak 1117) | aggressor: 2129 / 270097 / 4 | settler: 645 / -46994 / 3 (collapse, peak 1374) | 4684 / 319284 / 16 | 619 | `A8F69363EBD6CC44` |
| 600 | trader: 2439 / 639451 / 4 | trader: 1299 / 627240 / 4 | conqueror: 908 / 1988 / 2 | aggressor: 1714 / 31948 / 3 | settler: 1171 / 5276 / 4 | 7531 / 1305903 / 17 | 621 | `C9C6EE2B2AE3229B` |
| 750 | trader: 2011 / 607540 / 4 | conqueror: 2356 / 679607 / 4 | conqueror: 675 / 6605 / 3 | aggressor: 1754 / 298771 / 4 | settler: 1011 / 64609 / 1 | 7807 / 1657132 / 16 | 629 | `D8C53F071C9C4B20` |
| 900 | trader: 635 / 1634 / 1 (collapse, peak 982) | settler: 1699 / 165958 / 4 | conqueror: 1131 / 151963 / 4 | aggressor: 2122 / 85576 / 4 | settler: 777 / 18976 / 1 | 6364 / 424107 / 14 | 551 | `B24ABA330F717BE6` |
| 1050 | trader: 2003 / 367620 / 4 | aggressor: 2625 / 599779 / 4 | conqueror: 85 / -379578 / 4 (collapse, peak 970) | aggressor: 0 / 61 / 0 (collapse, peak 612) | settler: 1239 / 81476 / 4 | 5952 / 669358 / 16 | 469 | `9C7BC83E0EC408EC` |

### Final build, Industrialists on (`--industrialists 1`)

| Phase | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 7 | Total | Wall s | End save SHA-256 |
|---|---|---|---|---|---|---|---|---|
| 0 | conqueror: 1718 / 254015 / 4 | aggressor: 2143 / 392472 / 4 | settler: 78 / -121044 / 2 (collapse, peak 610) | **industrialist: 1269 / 28148 / 3** | trader: 1057 / 128569 / 4 | 6265 / 682160 / 17 | 562 | `358F12070172116D` |
| 150 | conqueror: 2332 / 381813 / 4 | **industrialist: 1672 / 532022 / 3** | settler: 26 / -236422 / 2 (collapse, peak 981) | aggressor: 1651 / 24282 / 3 | trader: 1410 / 25885 / 4 | 7091 / 727580 / 16 | 606 | `0B5DD8CAE675ED8D` |
| 300 | conqueror: 1218 / 260883 / 3 | aggressor: 2311 / 650431 / 4 | settler: 90 / -158064 / 3 (collapse, peak 1157) | **industrialist: 1580 / 166220 / 4** | trader: 951 / 358236 / 3 | 6150 / 1277706 / 17 | 594 | `9D1631C747E71BE7` |
| 450 | conqueror: 2611 / 438335 / 4 | **industrialist: 1829 / 524657 / 4** | settler: 645 / 67969 / 1 | aggressor: 1677 / 284231 / 4 | trader: 1158 / 46670 / 3 | 7920 / 1361862 / 16 | 620 | `A6F5DB522C8A0FC9` |
| 600 | conqueror: 1165 / 287811 / 4 | aggressor: 2673 / 234507 / 4 | settler: 0 / 51 / 0 (collapse, peak 386) | **industrialist: 1351 / 22976 / 4** | trader: 0 / -265 / 0 (collapse, peak 208) | 5189 / 545080 / 12 | 425 | `C2768495AF81CBE8` |
| 750 | conqueror: 875 / 90567 / 1 | **industrialist: 124 / -373616 / 4 (collapse, peak 1548)** | settler: 1798 / 163718 / 4 | aggressor: 1932 / 354933 / 4 | trader: 483 / -14307 / 3 (collapse, peak 1239) | 5212 / 221295 / 16 | 541 | `D0E97DE3F1DD1E45` |
| 900 | conqueror: 2363 / 253482 / 4 | **industrialist: 1434 / 249829 / 4** | settler: 0 / 37570 / 0 (collapse, peak 476) | aggressor: 1782 / 309140 / 4 | trader: 190 / -126254 / 2 (collapse, peak 1609) | 5769 / 723767 / 14 | 520 | `F356C3E55A5F8425` |
| 1050 | conqueror: 0 / -42373 / 0 (collapse, peak 938) | **industrialist: 1826 / 4508 / 4** | settler: 2025 / 698591 / 3 | aggressor: 1587 / 100704 / 4 | trader: 1040 / 288244 / 4 | 6478 / 1049674 / 15 | 638 | `13AA2F9B5BD69912` |

| Arm | Mean residents | Mean gold | Mean cities | Collapses | Games with one | Seats in debt at the end | Seats without a city |
|---|---|---|---|---|---|---|---|
| Off, old build | 6610 | 994577 | 16.4 | 8 / 40 | 5 / 8 | 3 | 1 |
| Off, final build | 6367 | 828142 | 15.8 | 10 / 40 | 6 / 8 | 5 | 1 |
| On, final build | 6259 | 823641 | 15.4 | 10 / 40 | 7 / 8 | 8 | 4 |

**Against the old off arm.** Phases 150 to 1050 are byte-identical to the old build. The
whole difference is phase 0, which first differs at the minute-390 sample. There seat 1
(settler) ends at 50 residents and −198,904 gold instead of 1,942 and +640,213. The
colony garrison is the only change since `5951561a` meant to reach these seats. The
divergence was not traced to a decision.

**Against the 600-minute on arm.** At minute 600 the on-arm phases 0, 300, 600 and 900
all differ from the old build, as expected with the supply hold in play. In phase 900 the
Industrialist, which ended the old 600-minute game with 54 residents, now ends minute
1,200 with 1,434.

### Industrialist rank, on arm

| Phase | Seat | Residents | Gold | Cities | Rank by residents | Rank by gold |
|---|---|---|---|---|---|---|
| 0 | 3 | 1269 | 28148 | 3 | 3 | 4 |
| 150 | 1 | 1672 | 532022 | 3 | 2 | 1 |
| 300 | 3 | 1580 | 166220 | 4 | 2 | 4 |
| 450 | 1 | 1829 | 524657 | 4 | 2 | 1 |
| 600 | 3 | 1351 | 22976 | 4 | 2 | 3 |
| 750 | 1 | 124 | −373616 | 4 | 5 | 5 |
| 900 | 1 | 1434 | 249829 | 4 | 3 | 3 |
| 1050 | 1 | 1826 | 4508 | 4 | 2 | 4 |

| Character, on arm (8 seats each) | Mean residents | Mean gold | Mean cities | Collapses | In debt at the end |
|---|---|---|---|---|---|
| Aggressor | 1970 | 293838 | 3.9 | 0 | 0 |
| Conqueror | 1535 | 240567 | 3.0 | 1 | 1 |
| **Industrialist** | **1386** | **144343** | **3.8** | **1** | **1** |
| Trader | 786 | 88347 | 2.9 | 3 | 3 |
| Settler | 583 | 56546 | 1.9 | 5 | 3 |

The characters sit in different seats, so this table mixes character with position. It
is one seed. It makes no significance claim.

### Phase 750: the Industrialist's debt spiral

A logged rerun wrote the same end save byte for byte
(`C:\tmp\industrialist-final-3\rerun\p750-i1.err`, 859 s). Seat 1 peaked at 1,548
residents at minute 630 and held 83,849 gold at 660.

* **Going in.** The goal stayed `military` from minute 615 to 806. The seat had no war
  target of its own, and its last war had ended at 505. It kept 58 soldiers at 726 gold a
  minute, against a civil income that swung between 1,331 and 46. The
  capital 22/0 was short of cloth, alcohol and tobacco from about 610, so contentment and
  taxes fell. Its ships' trade balance reached −2,091 a minute at 770, partly offset by
  +1,286 at its Kontors. Gold reached zero between 780 and 810.
* **Not coming out.** Only at −2,728 gold (minute 806) did it begin to disband soldiers.
  Residents fell from 1,307 to 124, but the four cities still cost about 1,340 a minute
  at the end against 246 in taxes. `restructure` gave up no city in 390 minutes of debt.
  It never gives up the home or the largest city, here 22/0 and 15/0, which carry about
  three quarters of the cost. By the code, the colony 19/1 (260 a minute, nobody living
  there) also fails the test that a city must save a quarter of the deficit. That
  reading comes from the code, as no log line states the reason.

Other characters end the same way: on-arm settlers in phases 0, 150 and 300 and the
trader in phase 900, off-arm settler in phase 0 and conquerors in phases 450 and 1050.
Of the 26 seats in the 16 games that were in debt at any sample, 13 ended in debt, and
seven of those, besides this one, ended below −50,000 gold.

## Fixed-seat pairs, 600 minutes, logged

Seat 3 is the Industrialist in one save and the Settler in its twin. In a 1-minute save
most seats have no character yet, and the later deal picks the rarest one, so changing
seat 3 alone could change its opponents. Both twins therefore also fix the others:
0 trader, 1 aggressor, 2 conqueror, 7 settler. Three start saves: seed 17 phase 0, seed 17
phase 300, seed 18 phase 0. [pairs.csv](../../measurements/industrialist-final/pairs.csv)
has every event and hash; logs are in `C:\tmp\industrialist-final-3\pairs`.

Logging wrote straight to a file, and these games took 177 to 429 s. The one game run
both ways, phase 750 above, took 859 s logged and 541 s unlogged, so the 5× slowdown
expected here did not appear.

| Count, seat 3 | 17/0 Ind. | 17/0 Settler | 17/300 Ind. | 17/300 Settler | 18/0 Ind. | 18/0 Settler |
|---|---|---|---|---|---|---|
| End residents / gold / cities | 534 / 15308 / 1 | 1209 / 31384 / 4 | 715 / 2997 / 2 | 0 / 76683 / 0 | 710 / 24002 / 2 | 595 / 12102 / 3 |
| Largest city, peak residents (minute) | 534 (601) | 612 (401) | 717 (591) | 511 (561) | 710 (571) | 503 (471) |
| Its classes at the peak, pioneers to merchants | 6/18/510/0 | 0/72/540/0 | 0/12/705/0 | 2/138/371/0 | 2/18/315/375 | 8/30/465/0 |
| First citizens / merchants, minute | 231 / – | 281 / – | 251 / – | 221 / – | 201 / 551 | 261 / – |
| Founded after minute 60 | 380 new home | 317 spices, 395 spices, 418 tobacco, 552 cocoa | 323 new home, 593 cocoa | none | 581 cocoa | 537 cocoa, 578 cocoa |
| First ore mine, minute | 457 | 411 | 160 | none | 150 | 193 |
| Sales / purchases, gold | 41452 / 51485 | 88085 / 142438 | 47722 / 55689 | 94162 / 53251 | 112460 / 39695 | 91031 / 50339 |
| Bought and sold again within 10 min, t | 29 | 411 | 35 | 18 | 136 | 194 |
| Least loss on that, gold | 365 | 6718 | 475 | 472 | 1600 | 2629 |
| Wars it declared | 0 | 0 | 0 | 0 (joined 1) | 0 | 3 |
| Wars declared on it | 1 | 1 | 1 | 1 | 1 | 0 |
| Home razed | 374 | – | 315 | 571 | – | – |

How to read it:

* **Capital.** This is the city with the most residents, as the log does not name the
  engine's growth capital. No Industrialist capital levelled off by minute 600; each was
  at or near its peak at the end, so "minute of maximum" has no answer in these games. One
  of the three reached merchants, no Settler did.
* **Losing trades.** Computers sell at half the base price and buy at three quarters or
  the full price, and no log line gives a sale's cost. The count is therefore the goods
  the seat both bought and sold in the same ten minutes, priced at the least possible
  loss, a quarter of the base price. Sales below production cost were not measured.
* **Colonies.** Every colony the Industrialist founded for a crop came at minute 581 or
  later. The seed-18 seat held 26,000 to 46,000 gold from minute 351 to 551 with one city.
  Over the whole game its colony plans were refused as `not positive` 42 times.

### Why two of three Industrialist homes fell

| Pair | Razed at | Gold before | Army before the declaration | Towers | Attack |
|---|---|---|---|---|---|
| 17/0 | 374 | 17,049 | 1 soldier (none until minute 349) | 0 | settler 7, 14 soldiers |
| 17/300 | 315 | about 8,400 | none | 0 | settler 7, 6 soldiers |
| 18/0 | held | 24,567 | 12 soldiers | 7 | conqueror 2, 17 soldiers |

Both losses were the seat's only city, so the game restarted at zero residents. The
Settler twin of 17/300 lost its home the same way at 571, so this is not the
Industrialist's alone.

## 9 Gigantes, 1,200 minutes

From `giants.o1602` (`fddba221…`) and `industrialist.o1602` (`c9b130b6…`, the same save
with seat 9 dealt Industrialist), the inputs of [tick profile 2](tick-profile-2.md).
Phase 0, unlogged, both at the same time. All seats:
[giants.csv](../../measurements/industrialist-final/giants.csv).

| Seat 9 as | Residents at 300 / 600 / 900 / 1,200 | Gold at 1,200 | Cities | Capital 7/0: houses / residents | Peak memory | Wall | End save SHA-256 |
|---|---|---|---|---|---|---|---|
| Industrialist | 7922 / 14590 / 17853 / 19288 | 4643527 | 12 | 329 / 5964 | 853 MB | 3 h 48 min | `87F4A236C44803B5` |
| Settler | 8216 / 17991 / 26182 / 33064 | 12502981 | 12 | 712 / 13763 | 854 MB | 3 h 33 min | `1E56240A8FBAB37E` |

No crash, stall or collapse. The only seat in debt is conqueror 12, which starts the save
in debt. All seats together end at 211,458 residents with the Industrialist and 221,480
without.

| Tick time, indicative | Mean, whole game | Mean, minutes 0–30 / 1,170–1,200 | Longest tick | Ticks over 6.25 ms | Computers' share |
|---|---|---|---|---|---|
| Industrialist | 9.5 ms | 3.3 / 15.3 ms | 469 ms | 53.8% | 53.2% |
| Settler | 8.9 ms | 3.1 / 13.6 ms | 438 ms | 50.4% | 58.5% |

Both games outgrow the 6.25 ms budget for speed 8 (152% and 142% of one core). The two
games shared the machine, so the times are not comparable with the serial profile.

**The Industrialist's capital is smaller than the Settler's.** It has 329 houses against
712, although concentrating housing there is its purpose. Its other cities stop at 46
houses (one at 81), as the growth scope intends, so the capital has to make up the
difference and does not.

**154 toolmakers in that capital.** The start save has one there and the Settler twin has
8. Tool use in construction is about the same (75 against 83 t in the last hour), while
923 t of tools lie free against 71 t. 13 smelters feed them. `additional_smith`
(`ai_planner.cpp:2612`) adds one smith whenever existing ones are busy and tool stock is
falling, with no upper limit on their number. When they were built, and how much of the
capital's lost housing they explain, is not known from an unlogged game.

## Status

Done on the final build: 16 long seat games, three logged fixed-seat pairs, two 9 Gigantes
games, and the logged rerun of the one Industrialist collapse.

**Reading.** On seed 17 the Industrialist is usually second or third by residents and
collapsed once in eight games. Adding it does not lower the arm's mean residents or gold
much against the off arm, but the on arm ends with more seats in debt (8 against 5) and
without a city (4 against 1). On the giant map it grows clearly less than the Settler.
All of this is n=8 per arm on one seed, three pairs and one giant pair.

### Proposed slice C, ranked

1. **Recover from debt.** Observed: phase 750, −373,616 gold with 124 residents, no city
   given up in 390 minutes; the same end in seven other seats of other characters. Let a
   seat deep in debt shed costs in its two protected cities or give up empty colonies
   that only miss the quarter-of-deficit test. Shared by all Improved computers, so the
   off arm needs a rerun too.
2. **Guard a lone home city.** Observed: two of three pair Industrialists lost their only
   city with 8,000 to 17,000 gold banked, no tower and at most one soldier. Turn banked
   gold into a first tower and a core army before the first colony. The Settler twin
   fell the same way once, so check whether the rule should be shared.
3. **Cap toolmakers.** Observed: 154 in one capital, 923 t of tools unused. Bound the
   count by forecast tool demand. This is a small change, and it needs a logged giant
   run to date the growth.
4. **Let the giant capital grow.** Observed: 329 houses against the Settler's 712, and
   19,288 against 33,064 residents. Do this after item 3, then measure again, since the
   toolmakers take land and iron there.
5. **End a standing threat army.** Observed: phase 750 paid 726 a minute for 58 soldiers
   for 190 minutes without a war target while gold fell from 84,000 to zero. Shrink the army to
   its budget before the gold is gone.
6. **Found supply colonies earlier when rich.** Observed: seed 18 held 26,000 to 46,000
   gold for 200 minutes with one city, refused 42 colony plans as `not positive`, and
   then ran short of cocoa and spices once it had merchants.

Withdrawing loss-making sales stays deferred: the resale loss was at most 1,600 gold for
an Industrialist in 600 minutes. Redevelopment, a stone colony and the first-colony order
got no new evidence here.

### Left

- More seeds before any verdict on balance.
- The cause of the off arm's phase-0 divergence.
- The full test suite on the tool commit.
