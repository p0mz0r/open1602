# Tick profile 2 — 9 Gigantes at 7aeedeec

21–22 December 2026. **Supply scans cost the most on average. Searching for another
Kontor dominates every tick over 100 ms.** The cached `free_land` accounts for
about 0.6% of a simulation tick. Leave it alone.

## Speed 8

Three phases per arm, 432,000 simulation ticks each. Times in ms. CPU and AI
means come from the plain executable. Wall distributions come from the timed
executable and the percentile ranges span the three runs.

| Arm | Mean CPU | Mean AI wall | Mean total wall | Wall >6.25 ms | Wall p95 | Wall p99 | Wall max |
|---|---:|---:|---:|---:|---:|---:|---:|
| Settler | 4.686 | 2.522 | 4.751 | 14.7% | 8.64–8.95 | 35.03–35.98 | 109.38 |
| Industrialist | 4.918 | 2.749 | 4.995 | 17.3% | 9.22–9.39 | 35.35–35.75 | 103.59 |

Both means fit 6.25 ms on an idle machine. Individual ticks still frequently
miss that budget. This headless test excludes rendering. The earlier concurrent
runs had different contention and code, so these numbers cannot establish a
speedup over those runs. Windows thread CPU time advanced in 15.625 ms steps.
Use wall time for individual ticks and exceedance counts. Instrumentation raised
mean CPU time by 1–2% in the paired runs.

## All six ticks over 100 ms

Wall ms. Inclusive time includes instrumented children. Self time excludes
those children and retains uninstrumented helpers. See [slow-scopes.tsv](../../measurements/industrialist-sprawl/profile-2/slow-scopes.tsv)
for every active scope and [slow.tsv](../../measurements/industrialist-sprawl/profile-2/slow.tsv)
for per-tick totals. Each run had one such tick.

| Arm and phase | Tick | Wall | AI | task_kontor_more inclusive | Self | Colony inclusive | Survey inclusive |
|---|---:|---:|---:|---:|---:|---:|---:|
| Settler 0 | 283 | 109.38 | 108.55 | 106.48 | 99.19 | 0.34 | 0 |
| Settler 300 | 584 | 103.80 | 102.81 | 101.21 | 94.58 | 0 | 0.87 |
| Settler 900 | 1184 | 106.43 | 104.27 | 102.87 | 95.62 | 0 | 0 |
| Industrialist 0 | 534 | 103.59 | 102.20 | 100.33 | 93.41 | 0.21 | 0 |
| Industrialist 300 | 835 | 101.96 | 100.04 | 99.71 | 92.61 | 0 | 0 |
| Industrialist 900 | 1435 | 101.01 | 98.44 | 97.17 | 89.69 | 0 | 0.89 |

Strategy reviews and city projections took zero time on these ticks. Across
all six runs there were 14,398 strategy reviews, none simultaneous, and zero
`Engine::project_city` calls.

A separate one-minute phase-0 replay traced `ai_build.cpp` into
`Engine::further_kontor_site` in `ai_settle.cpp`. The search took 97.81 ms
on tick 283 and 95.68 ms on tick 534. Respectively, 1,872 and 1,677
`plan_build` checks took 61.26 and 59.68 ms. The sea flood took 9.87 and
9.83 ms, `wide_sea_joined` 7.50 and 7.19 ms, and `open_sea_ahead` 4.18
and 4.42 ms. Removing even the whole spike would save less than 0.001 ms
per tick on average. The frequent p99 delays need separate attribution.

## Average costs

Selected wall ms per simulation tick, summed across phases and divided by
432,000. Rows use self time. The sea row combines two disjoint self times.
These include work outside the AI. Full inclusive and self totals are in
[scopes.tsv](../../measurements/industrialist-sprawl/profile-2/scopes.tsv).

| Scope | Settler | Industrialist |
|---|---:|---:|
| Engine::supply | 0.774 | 0.786 |
| SeaPlanner::plan + plan_route | 0.458 | 0.440 |
| Fleet::build_squares | 0.360 | 0.352 |
| LandPlanner::plan | 0.343 | 0.342 |
| Engine::recruit | 0.286 | 0.303 |
| running_costs | 0.288 | 0.291 |
| PathFinder::begin + search | 0.273 | 0.282 |
| Engine::plan_zone | 0.176 | 0.281 |
| Engine::task_survey | 0.193 | 0.191 |
| Logistics::plan_deer | 0.166 | 0.166 |
| collapse_market_ruins | 0.147 | 0.147 |
| Engine::search_houses | 0.110 | 0.147 |
| Engine::free_land | 0.028 | 0.032 |

Zone planning accounts for 0.105 ms of the 0.244 ms difference in timed
wall means, with 6.39 vs 5.15 calls per tick. This is descriptive evidence
from one map. The two arms develop different cities.

`World::city` gets roughly 4,600 calls per tick. Timing about one in 128
calls and subtracting an empty timing interval gives roughly 0.025 ms/tick
for the lookup itself. Multiply the sampled minus empty nanoseconds by
city_calls / samples and divide by 144,000 per run. The estimate is noisy
at 100 ns clock resolution and already included in callers.

## Reproduction and checks

Use [profile-2](../../measurements/industrialist-sprawl/profile-2/) for all
patches and tables. Build `o1602-tool` with CMake Release, Ninja and LLVM-MinGW
clang on Windows at 7aeedeec. Freeze a plain copy, then build separate copies
with `timers.patch` and `detail.patch` each applied independently to clean
sources. Unset `O1602_AI_LOG`. Run serially without concurrent builds or replays.

| Input | SHA-256 |
|---|---|
| giants.o1602 (Settler) | fddba221b8f15ea1074cd98b53923b1168f30fa8b11c74cbdd1d2665425d9b87 |
| industrialist.o1602 (player 9 character 5, see [growth scope](growth-scope.md)) | c9b130b6706b4ee46dc18e83dfb7f1ff36869b9d8f7a807366d8d01e08a97ace |

For phases 0, 300, 900 in order, run Settler then Industrialist, plain then
timed for each. Use stem `{arm}-{phase}-{mode}` in lowercase.

```text
EXE bench SAVE --minutes 120 --period 5 --per-player --ai-phase PHASE --out STEM.o1602
```

Capture stdout as STEM.log and stderr as STEM.tsv. For the two short pairs
use minutes 1, period 1, phase 0, stems `{giants|industrialist}-{plain|detail}`
and stderr STEM.diag. In detail.tsv task 1 is the Kontor search and 2 recruitment.
Helper intervals can overlap. Run `python measurements/industrialist-sprawl/profile-2/collect.py build/profile`
with the raw files in build/profile (Python 3.11+). The collector checks that
self times sum to elapsed time overall and on each slow tick, and verifies
review counts. All six full pairs matched on end-save SHA-256, state hash and
five-minute samples (runs.tsv). Both short pairs matched on end-save SHA-256
(short.tsv). Distribution.tsv records wall percentiles and city sampling.

## Ranked proposals

These are conditional savings estimates. No changes were tested. Require
identical end saves and repeat the serial comparison for each candidate.

1. **Average — supply, 0.31–0.51 ms/tick** if 40–65% of self time can be saved.
   At 264–266 calls/tick each query scans production for one good. In the first
   minute 82–83% repeated an island, city and good within a tick between AI
   commands. Verify late-game reuse and all mutation paths before sharing totals.
2. **Worst tick — further Kontor search, 15–30 ms per spike** if cheap rejection
   or shared placement work saves 25–50% of planning time. Preserve candidate
   order, rotations, takeover and failure handling. Check whether the sea flood
   can stop at the distance threshold. Prioritize this first for isolated stalls.
3. **Fleet grid, 0.18–0.29 ms/tick** if clearing only previously occupied squares
   saves 50–80% of the rebuild. The current loop clears 501 × 501 vectors each
   tick. Preserve ship order and reset touched indices on grid replacement.
4. **Pathfinding, 0.11–0.22 ms/tick** for a 10–20% reduction across sea, land
   and PathFinder self time. Measure repeated requests and initialization before
   changing searches. Keep tie-breaking deterministic.
5. **Recruitment and zone planning, 0.05–0.12 ms/tick** for a 10–20% cut
   combined. First capture 30–100 ms ticks later in the game. Recruitment
   calls reached 61.9 ms, but the early diagnostic cannot explain those calls
   or establish what dominates p99.
