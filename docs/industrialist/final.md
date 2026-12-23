# Industrialist · Final checks

Base `p0mz0r/industrialist` at `3732380e`, tool options in `5951561a`. These checks
cover both pools at 600 minutes and the old pool at 1,200 minutes. A final verdict
still needs the long on-arm games, fixed-seat pairs, stress games and more seeds.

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
population (4,684). These losses occurred in the old pool. The long on-arm
comparison is pending.

## Status

Done: tool options, all eight 600-minute games and all eight 1,200-minute off-arm
games on seed 17.

Remaining:

- After diagnosing the phase-900 collapse and applying any fix, run the eight
  1,200-minute on-arm games with the final build and record its hash. Point the
  runner at that build before running
  `foreach ($p in 0,150,300,450,600,750,900,1050) { powershell -File C:\tmp\industrialist-final\run.ps1 -Arm 1 -Phase $p -Minutes 1200 }`.
- Phase-900 on-arm collapse: logged rerun, `$env:O1602_AI_LOG='1'` before the bench
  command of `s17-m600-p900-i1`.
- Fixed-seat Industrialist-vs-Settler pairs (logged, slice C counts): a fresh 1-minute
  save, then `o1602-tool aggressor in.o1602 out.o1602 --player P --character 5` (and `3`
  for the pair), then `bench out.o1602 ...`.
- Two 1,200-minute 9 Gigantes stress games.
- More seeds before any Final verdict; the full test suite on the tool commit.
