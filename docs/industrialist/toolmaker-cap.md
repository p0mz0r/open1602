# Toolmakers for forecast construction

**Keep the cap.** On 9 Gigantes at minute 600 the Industrialist capital had 3 toolmakers instead of 118, 2 smelters instead of 11 and 937 more residents. Both seed 17 checks matched the old per-player reports. The requested comparison build predates a main merge, so the population difference cannot be attributed solely to the cap.

## Why orders repeated

The shared `additional_smith` checks for 75% utilisation over a closed quarter, construction of at least half the output and falling free stock. The Industrialist has a second route in `develop_district` (base `ai_planner.cpp:2926`). With 20 t iron waiting, it could order another smith on **every** qualifying visit while stock and its trend fell short of `growth_materials`. With ore waiting instead, it could repeat a smelter order. Neither route counted the capacity already built against the forecast.

**Three orders came from the Industrialist route, zero from the busy-smith rule** in a separate 20-minute replay of the frozen minute-300 save. I traced successful queue additions at both calls in the uncapped `b006e24c` planner. With 102 smiths already standing, the capital had 72 t free against a forecast of 110.625 t, 63 t iron and zero tools made in the last quarter. It ordered a smith, then repeated at counts 103 and 104 with quarterly output of 0 and 2 t. Even two smiths at table rates could cover the first gap in a quarter. The forecast was modest. The repeated orders ignored capacity.

The old capital at minute 300 made 862 t in the last hour, used 217 t for construction, sold 388 t and shipped out 232 t. The last quarter alone had zero output and 260 t sold. Falling stock can therefore coexist with idle shops. At minute 600 it produced nothing in the last hour, sold 220 t and built with 67 t. The 85% mean use in the old 1,200-minute save is cumulative. Its last quarter had zero production, 5 t construction and no sales or exports. The 923 t left over at the end tells us little about stock when the AI placed the orders.

## Change

In [ai_planner.cpp](../../engine/sim/src/ai/ai_planner.cpp#L2613), `tool_capacity_short` subtracts free tools from the city's existing growth forecast. A smith is justified only if the existing smiths cannot cover the remainder in one ledger quarter at their table rates. For smelters it converts that remainder to iron at the smith's input/output ratio, rounds up and credits free iron and one quarter of smelting. This is a ceiling. Stock trends and the existing placement checks still apply.

The shared Improved check at line 2672 covers saving and ordering. The Industrialist check at line 2953 exempts mines. The first-mine hold at line 2685 and Classic are unchanged. No new tuning constants. The [busy district test](../../tests/unit/test_ai.cpp#L1586) failed before the change. With 8 t in stock and 15 t of quarterly output it declines bills of 1 and 16 t and expands for 30 t.

## 9 Gigantes

Seat 9, capital 7/0. Counts come from the supply rows, which include workshops with no elapsed production time. Free tools are ware 22 in units of 1/32 t.

| Minute | Build | Toolmakers | Smelters | Free tools (t) | Houses | Capital residents | Seat residents |
|---:|---|---:|---:|---:|---:|---:|---:|
| 300 | Frozen base | 102 | 11 | 95 | 202 | 3,043 | 7,922 |
| 300 | Cap | 3 | 2 | 34 | 266 | 3,865 | 7,899 |
| 600 | Frozen base | 118 | 11 | 201 | 252 | 4,423 | 14,590 |
| 600 | Cap | 3 | 2 | 58 | 399 | 5,360 | 15,878 |

Both games resumed their minute-300 saves. The base seat totals match the [continuous run](final.md#9-gigantes-1200-minutes) at both samples. The cap still used imports. In the last hour the capital made 51 t, bought 42 t and shipped out 23 t. This run does not establish self-sufficiency.

## Seed 17, Improved pool with Industrialists

All five players' minute-600 report lines matched the frozen 1,200-minute runs in each phase. Both new games exited 0 with empty stderr.

| Phase | Industrialist seat | Cities | Residents | Gold |
|---:|---:|---:|---:|---:|
| 0 | 3 | 3 | 1,493 | 45,647 |
| 450 | 1 | 4 | 1,314 | 68,832 |

## Reproduce

Release with warnings as errors, using the [final build environment](final.md#final-build). The requested base is `011f75c5` (SHA-256 prefix `b54936cf1a64671d`). The cap is `1dc611a1` on `b006e24c` (`7093062d8ee85bfb`). The main merge between them includes changes to exploration and ship movement. The input is `industrialist.o1602` (`c9b130b6`).

```powershell
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$env:Path = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:Path"
Remove-Item Env:O1602_AI_LOG -ErrorAction SilentlyContinue
$base = 'C:\tmp\industrialist-final-3'
$cap = 'C:\tmp\toolmaker-cap'
foreach ($build in $base,$cap) {
    $exe = "$build\bin\o1602-tool.exe"
    $save = "$base\giants\in-industrialist.o1602"
    foreach ($m in 300,600) {
        $out = "$(Split-Path $build -Leaf)-$m.o1602"
        & $exe bench $save --minutes 300 --period 30 --per-player --ai-phase 0 --out $out
        & $exe state $out --city-metrics
        $save = $out
    }
}
foreach ($phase in 0,450) {
    & "$cap\bin\o1602-tool.exe" bench --players 5 --seed 17 --minutes 600 --period 30 --level 2 --ai open1602 --ai-phase $phase --per-player --industrialists 1 --out "seed17-$phase.o1602"
}
```

For the flow breakdown a local copy of `state --city-metrics` also printed `c.ledger.totals(22, minutes)` for 15 and 60 closed minutes on the saved city. The measured executables were unmodified and unlogged.

The full suite ran 2,216 tests with the eight known savegame and History Edition failures and ten skips. Clang-format 18 passed. Clang-tidy 18 found only the existing `world.hpp:595` exception warning. Both AI checks against `origin/main` passed.
