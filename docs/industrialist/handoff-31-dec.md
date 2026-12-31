# Industrialist handoff, 31 December 2026

Start in `D:\orca-workspaces\open1602\industrialist` on `p0mz0r/industrialist-fidelity`. Read [the fresh-agent prompt](fresh-agent-31-dec.md), [playbook](playbook.md) and [behaviour checklist](behaviour.md). This handoff supersedes the December 30 task list. The branch is local. No push, PR or upstream merge was made during this handoff.

## What matters

The goal is to play recognizably like the user. Grow a large, supplied, profitable capital. Prioritize alcohol, then domestic tools. Allow enough houses to rise for unlocks, protect essential production, and sell surplus by ship. Do not automatically join allied wars. Remember a second attacker and allow breaking a signed peace over that attack once the first war ends and the usual readiness checks pass. Hold a weak landing for reinforcements. Leave the shared tower chase alone. Population, cash and collapses are checks for harm.

## Local integration through 5cf46b05

| Area | State and evidence |
|---|---|
| Earlier work | Upstream through `3e691eed`, giant island support, ore replacement and outpost costs, surplus tool freight, sales trips, peace recalls, grievances, pirate yard priority, church siting and farm protection are integrated. The later farm waiting experiment was dropped. The 80 farm pairs show no proven gain. |
| [Grez](grez.md) | `149e7b1e` combines [bounded housing](deficit-housing.md), [crop capacity and removal](crop-capacity.md) and [producer restarts](producer-restarts.md). `774e9c73` adds a combined test. Grez still lacked materials for upgrades in the minute 105 replay. |
| [Refresh](refresh-turns.md) | `ab02688a` gives each improved AI town one turn on the shared clock. AIST 33 preserves a partial round. Seven overlapping starts on one map cut the longest capital wait from 6.4 to 1.3 minutes. Cloth shortages and time in debt fell early. No reliable second-hour economic gain. |
| Restarts | `85bdfdee` restricts the extra hold to debt or evidence of recent deep debt. The average population gap in four pairs moved from −211 to −12. The history estimate omits construction spending. |
| [Walls](peace-walls.md) | `c4e95b82` checks the peacetime budget once per sweep for all improved characters. Immediate defense stays available. Defense accounted for less than 5% of both observed drawdowns. |
| [Quarry](quarry-first.md) | `5bb9d20b` supplies bricks when the capital skipped the quarry order and owns rock. In the minute 45 replay Turquoise made tools at 61 instead of 83. It later spent heavily on crops and ended with less gold. Four standard pairs never hit this case. |
| [Food trips](food-trips.md) | `5cf46b05` skips distant, nonurgent food runs when the Industrialist capital has enough. The needless Grez trip disappeared, the short seed 18 trip remained. Four pairs unchanged. No earlier tools demonstrated. |

## Player recording and build

The game was closed. Desktop shortcut `Resume Gigantes - Magenta` runs `C:\tmp\grez-recovery-ab02688a\Resume Gigantes.cmd`. Despite the folder name, the playable build is based on `ceddda39` with the original four Grez changes backported. It lacks fair refresh, narrowed restarts, the later opening fixes and the upstream merge. It is separate from the development branch.

Original recording in `C:\tmp\gigantes\saves`. Continuation in `C:\tmp\grez-recovery-ab02688a\saves`. The last file `20261230-234407.o1602` was readable at 7h 27m 59.75s. SHA-256 `2426594153A0E2D8C3237491462DAD673F26E20E4B82FE47AB5E18A378D4D3BC`. The launcher restored the earlier personal lastgame. Preserve both recordings, builds and the personal saves. Use a copy and matching binaries for analysis. Never use these trial saves as inputs to incompatible current builds.

| Final recorded seat | Population | Gold | Taxes less building and military costs per minute | Balance including trade |
|---|---:|---:|---:|---:|
| Human 0 | 6,937 | 563,469 | +5,040 | +6,731 |
| Turquoise 9 | 5,769 | 54,547 | +1,818 | +552 |
| Magenta 11 | 1,129 | 2,281 | +112 | +160 |

Magenta abandoned Zurich at 5:22:41 after crossing −5,000 gold. The user bought out its stock, so trade income overstates underlying recovery. In two offline starts without human purchases the revised AI recovered after dropping Zurich. Keeping Zurich by changing one condition left a deficit. Turquoise recovered in the recording without fair refresh. Do not attribute all later growth to patches.

## Closing decisions

All 30 tasks in Orca run `run_e4f1ca2bb9d7` completed. No worker needs restarting. The feature branch remains a development candidate. The two unmerged experiments below are preserved locally.

**Review freight first.** Keep `p0mz0r/econ-colonies` separate for now. Read `git show 3004904c:docs/industrialist/colony-bids.md`. The branch includes the initial bid fix `0b8c59e1`, realistic cargo accounting `14c57244` and full-gap check `aa59ef17`. Do not take just the first patch. Test the complete tip against the integrated branch, including the distant food rule.

- In a 40-minute replay from minute 405 without new human orders, Offenpach bought 117 → 57 t of alcohol and tobacco products. Turquoise spent 10,605 → 5,430 gold on those goods. Neither Offenpach nor the main town ran out. Other differences in final cash remain unexplained.
- In four fresh pairs, purchases of the five affected goods fell from 985 to 763 t. Combined residents rose from 2,917 to 3,040, but ending gold fell from 21,937 to 13,307. Coverage by head count fell from 86% to 82%. The earlier unmet-tonnage comparison was invalid because the ledger repeats unfilled demand every city tick.
- Trace supply on seeds 17 and 18 and the three shortfalls after held bids on seed 19. Check whether domestic transfers drain small towns, whether repeated demand affects planning and whether tool bids overcount booked cargo. Recheck the remaining 47 t of alcohol bought in Offenpach. Preserve emergency imports. Four pairs cannot isolate causality.

**Leave the optional crop budget out.** The experiment `d6ae0c34` and its notes `186aed2d` remain on `p0mz0r/econ-budget`. With matching binaries and the original crop controls in both arms, four 60-minute replays from minutes 100, 105, 120 and 125 saved only 300 gold out of 28,200 in luxury construction. Planners substituted other work or built later. Mean population fell by 42, Turquoise's cloth supply fell in three starts and no debt was cured. See `C:\tmp\econ-budget-p13\report.md`.

**Evidence correction.** Disregard the earlier count of refused crop checks and the branch wall-site counts from the budget audit, including matching figures in [the wall notes](peace-walls.md) until reproduced with a compatible build. The newer loader dropped the recording's AI plans. The wall unit tests and the original-build spending records remain useful.

## Before a PR

1. Recheck upstream. At `ef8ea900` (0.9.9) a trial merge conflicted in protocol.hpp, ships.hpp, ai_engine.hpp, ai_logistics.cpp, ai_sites.cpp, carts.cpp, test_ai.cpp, test_carts.cpp and ai_constants_allowlist.txt. Both sides use protocol 45. Reconcile identifiers, giant map ports and same-island freight. Check RULE 69, AIST through 33 and mission 16 against current upstream. See [earlier merge notes](merge-3e69.md) for ambiguous trial versions. Preserve other worktrees and the pre-existing unstaged `tools/o1602-tool/tool.hpp` edit for `--more-kontors`.
2. Verify older supported saves, mid-round reload and multiplayer initialization. Check arena goldens on GCC and MSVC, clang-tidy, both AI checks against origin/main after committing, formatting and public headers. Measure giant-island tick costs, especially repeated rock searches. For scenario benchmarks verify actual seats because stored rules can override the requested draw.
3. Use [the measurement protocol](../ai-measurement.md) and [release checks](step7.md). Compare baseline, shared AI changes with legacy pool, and the five-character pool. Check all characters, food, growth, debt, collapses and tick cost. Earlier sales and farm results predate this combination. Review the large measurement and documentation diff before PR preparation.
4. Investigate blocked workshops after freight removes stock. Count withheld output without double counting or exceeding full speed. Check excessive two-way luxury freight to small towns and domestic brick transfers. Test removal during deep debt where trade masks idle costs, including workshops with insufficient farm supply. Check mine versus yard gold priority. Treat these as hypotheses. Remaining playstyle questions include giant founding distance, service placement beyond churches, farm layouts, realistic relays and actual frequency of retaliation and pirate yard decisions.

## Reproducibility

On `5cf46b05`, the warnings-as-errors build and all 788 tests matching `ai` passed. The full installed-data suite ran 2,615 tests with 10 skipped and eight failures. Failure names match the seven original-data and one History Edition failures in `build/peace-dec30-tests.log`. See `build/dec31-handoff-tests.log`. Both AI checks against `ef8ea900` and the public-header check passed. These checks do not establish multiplayer compatibility or cross-platform determinism.

Use the existing Release build in PowerShell from the worktree root.

```powershell
$env:PATH="C:\tmp\open1602-build-tools\bin;C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:PYTHONPATH="C:\tmp\open1602-build-tools"
$env:ANNO1602_DIR="D:\GAMES\ANNO1602"
cmake --build build/werror --target o1602_tests -j 4
& build/werror/tests/o1602_tests.exe --no-data 'ai'
& build/werror/tests/o1602_tests.exe
python -I tools/check_ai_constants.py origin/main
python -I tools/check_ai_view.py origin/main
python -I tools/check_public.py
```

Local evidence under `C:\tmp` may be temporary. Useful files include `grez-pairs/REPORT-2.md`, `econ-budget-p11/report.md`, `econ-colonies-audit/report.md`, `tools-trace-econ/report.md`, `turquoise-economy/report.md` and `magenta-zurich-280/report.md`. The early budget report incorrectly suspected missing purchase costs. Trader and own-ship purchases already enter the budget through net income. Do not charge them twice.
