# Tick profile 3 ? 9 Gigantes at 7c43ed98

22 December 2026. Each change alone reduced mean wall time by 11.6?13.7%.
All six games reproduced exactly with each build. The 99th percentile stayed
near 35 ms. Recruitment and market ruin checks explain most of that tail.

## Isolated changes

Three 120-minute phases per row, 432,000 ticks pooled. Times in ms. CPU is game
thread time. AI and ships are wall times from the simulation step timers.
Percentiles use nearest ranks. Over counts wall ticks strictly above 6.25 ms.

| Arm | Build | Wall | CPU | AI | Ships | Over | p95 | p99 | Max |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Settler | Base | 4.717 | 4.709 | 2.538 | 0.868 | 14.28% | 8.78 | 35.45 | 110.62 |
| Settler | Fleet | 4.069 | 4.068 | 2.385 | 0.500 | 10.69% | 8.20 | 34.82 | 107.43 |
| Settler | Supply | 4.147 | 4.141 | 1.940 | 0.881 | 9.09% | 7.53 | 35.33 | 112.76 |
| Industrialist | Base | 4.997 | 4.994 | 2.796 | 0.847 | 17.40% | 9.25 | 35.93 | 100.72 |
| Industrialist | Fleet | 4.334 | 4.333 | 2.629 | 0.483 | 12.87% | 8.61 | 35.16 | 103.61 |
| Industrialist | Supply | 4.416 | 4.409 | 2.181 | 0.864 | 11.23% | 7.98 | 35.70 | 103.09 |

**Fleet (a14e913e)** saved 0.367/0.364 ms in the ships step. Each occupied
square is recorded once, cleared against the old grid before resizing and
refilled in ship order. The grid test moves one of two ships, shrinks the
world and repopulates it. The standalone commit cherry-picked cleanly onto
origin/main at 171ffab7 on a disposable branch.

**Supply (c011e838 alone)** saved 0.598/0.615 ms in the AI step. Before
changing the code we counted repeated (island, city, ware) queries between
commands. Repeats accounted for 82.7/82.9% overall and 83.0/83.1% in the
last 30 minutes. See [reuse.tsv](../../measurements/industrialist-sprawl/profile-3/reuse.tsv)
for non-overlapping 36,000-tick windows.

The query reads producer slots, their origin tiles and city numbers, production
statistics and fixed building data. The AI reads those slots and tiles.
Simulation steps advance production and can change buildings between ticks.
During the AI step, placement, demolition, ownership and production changes
go through Engine::execute. Its early flag veto never reaches the simulation.
Clear on tick entry and before every forwarded command, including rejections.
Stock transfers alone do not enter the calculation. Classic and out-of-tick
calls bypass reuse. The test checks a repeated query, a rejected order,
changed production and a fresh tick. Neither change adds saved state.

The two changes were measured independently. Do not add the observed gains.
For example, AI wall time also fell during Fleet runs. The serial batches
can differ in machine speed and memory traffic. These are headless observations
with one run per phase and build.

## Where the late ticks go

Separate baseline profiling runs. Self time excludes timed children and
includes uninstrumented callees. The 20?100 ms band includes 20 and excludes
100. To isolate p99, take ticks in that band between each run's p98.5 and
p99.5 inclusive. These are shares of elapsed time within each group.

| Scope | 14,707 band ticks, self | Inclusive | 8,646 near p99, self | Inclusive | Largest self near p99, ticks |
|---|---:|---:|---:|---:|---:|
| Engine::recruit | 45.48% | 46.16% | 46.09% | 46.22% | 4,298 |
| collapse_market_ruins | 24.55% | 24.55% | 29.03% | 29.03% | 2,959 |
| Engine::supply | 4.67% | 4.67% | 3.71% | 3.71% | 152 |
| SeaPlanner::plan | 3.44% | 3.97% | 2.98% | 3.36% | 451 |

| Arm | Phase | Band ticks | Recruit self near p99 | Ruins self near p99 |
|---|---:|---:|---:|---:|
| Settler | 0 | 2,517 | 46.6% | 27.4% |
| Settler | 300 | 2,442 | 44.8% | 29.5% |
| Settler | 900 | 2,484 | 44.0% | 29.7% |
| Industrialist | 0 | 2,514 | 47.4% | 26.9% |
| Industrialist | 300 | 2,370 | 44.1% | 30.1% |
| Industrialist | 900 | 2,380 | 49.4% | 30.7% |

Recruitment ranks first in every phase. Profile inside recruit before choosing
a fix. The second cost is outside AI. Every ten game seconds the disasters
step scans every island tile for destroyed markets. Industrialist phase 900
also spent 9.8% of band time in target_scan. No tail changes were made.

## Reproduction and identity

Use the [profile 2 inputs](tick-profile-2.md) and
[profile 3 files](../../measurements/industrialist-sprawl/profile-3/).
Build Release with Ninja, LLVM-MinGW and O1602_WARNINGS_AS_ERRORS=ON.
Freeze one tool per variant. Apply wall.patch to the bench driver for base
(7c43ed98), fleet (a14e913e) and supply (only the c011e838 diff on 7c43ed98).
It records steady-clock ns around tick_timed and writes after the CPU interval.
For band, apply profile-2/timers.patch then band.patch to 7c43ed98 instead.
Its timers and repeat tracking add overhead, so use it only for attribution.
Run serially with O1602_AI_LOG unset, no parallel builds or replays.

    EXE bench SAVE --minutes 120 --period 5 --per-player --ai-phase PHASE --out STEM.o1602

Capture stdout as STEM.log and stderr as STEM.tsv. Use stems
{base,band,fleet,supply}-{giants,industrialist}-{0,300,900}. Run
`python -B measurements/industrialist-sprawl/profile-3/collect.py build`
with raw files under build. The collector checks 144,000 ticks per run,
self time reconciliation and all 18 comparisons against base.
[runs.tsv](../../measurements/industrialist-sprawl/profile-3/runs.tsv)
contains full end-save SHA-256, state hash and sample SHA-256 for each run.
The sample digest covers all 24 reports including 240 player records,
excluding the four variable CPU columns. All three identities matched.
