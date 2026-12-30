# Industrialist handoff, 30 December 2026

For a fresh agent. Replaces the 29 December handoff as the starting point. Read this, then [toolmakers.md](toolmakers.md) and the [seed 20 comparison](seed-20-comparison.md).

## State

- Work in `D:/orca-workspaces/open1602/industrialist`, local branch `p0mz0r/industrialist-fidelity`. **Not pushed.** Last gameplay commit: the smelters that leave the last wood (30 December). An older Codex session may commit here too: check `git log` first.
- Tests: 2,417 run, 8 failures, all in original-data and history-edition tests; no AI test fails. Both AI checkers are clean.
- No games or builds are running. The PC was shut down after this was written.
- Upstream: stonemason fix for all improved computers, PR [#1247](https://github.com/x4rd4s/open1602/pull/1247), closes #1246, branch `p0mz0r/stonemason-road` in its own worktree. Check it for feedback.

## The goal

The Industrialist should play recognizably like the user. Residents, collapses and gold are regression checks, not the target. Done means that every documented behaviour has an implementation, evidence or a stated reason for leaving it out.

The user's rules:

- Alcohol first (one vineyard, or two sugar farms and a distillery), because its taxes pay for the tools. Then own tools.
- Short of a milestone, let just enough houses rise: 120 settlers for ore mine and shipyard, 450 citizens for the deep ore mine, 500 merchants for the big shipyard.
- They sell alcohol, tools and bricks by ship at other players' Kontors, and never ships.
- One war at a time. A grudge may be settled later.
- Not wanted: a rule against sailing back across the map, and changes to the engine's tower chase.

## Done on 29 and 30 December

| Step | Result | Record |
|---|---|---|
| Alcohol before own tools | Merged; 80 paired games, 11 to 8 collapses | [alcohol-tax.md](alcohol-tax.md) |
| Small later supply colonies | Not merged; `p0mz0r/small-suppliers` | [small-suppliers.md](small-suppliers.md) |
| More toolmakers | Merged; neutral over 80 paired games, 8 to 7 collapses | [toolmakers.md](toolmakers.md) |
| Service plots | Looked into, no code merged: plots exist already, ground is rarely the block. Gold savings trial on `p0mz0r/church-savings` | [toolmakers.md](toolmakers.md#what-the-first-church-waits-for) |
| Smelters leave the last wood | Merged; church earlier in 4 of 12 games, 80 paired games neutral, 7 to 7 collapses | [toolmakers.md](toolmakers.md#smelters-leave-the-last-wood-to-buildings) |

## Open, in order

1. **Church and bath house (rest of the service plots).** Bricks and wood are traced ([toolmakers.md](toolmakers.md#where-the-bricks-and-wood-go)): bricks go into the rises, wood into the smelters (fixed), and half the time the materials are there. Left: seed 3, whose plot was given up at 6,663 s and where no other site reached 16 houses; what took it is not traced. "Finished blocks" has not been looked at. Then the merchants' goods, which hold the church for about 250 minutes over 12 games.
2. **Selling trips** of alcohol, tools and bricks to other players' Kontors. The AI now has tools to sell.
3. One war at a time with a remembered grudge.
4. Big shipyard more urgent under pirate pressure.
5. Planned relays, only on a map with many adjacent settlements.

Not traced: the five new collapses of the toolmaker run (seed 17 phase 0, seed 18 phase 300, seed 2 phase 1050, seed 3 phase 150, seed 7 phase 0), and fewer residents at minute 600 in its 12 logged games. In the logged seed 7 game the city fell to a landing between minutes 210 and 240.

## Build and test (Git Bash)

```bash
export PATH=/c/tmp/open1602-toolchain/llvm-mingw-20261202-ucrt-x86_64/bin:/c/tmp/open1602-build-tools/bin:$PATH
export ANNO1602_DIR='D:\GAMES\ANNO1602'
ninja -C build/werror -j10
build/werror/tests/o1602_tests.exe "ai:"          # without the name: all tests
python tools/check_ai_constants.py 9a0f3bc3
python tools/check_ai_view.py 9a0f3bc3
```

If the build fails, the old test program is still there and still runs. Check the build output first. Format only touched lines with clang-format 18 (`/c/tmp/clang-format-18`).

## Games

Compare paired games only: same seed, same phase. Copy `build/werror/bin/*` to a new folder first.

| Run | How | Time, 12 at once |
|---|---|---|
| 12 logged games, 600 minutes | `C:/tmp/church3/q.py`, called as `python q.py 600 1 20,1,2,3,4,7,17,18,19,21,5,6 0 new`, then `cmp6.py` | about 6 minutes |
| 80 games, 1,200 minutes, no log | `C:/tmp/smith-full/q.py`, then `python measurements/industrialist-final/summarize.py RUNS CSV` and `cmp.py` | about 1 hour |

- Each script has its folder and its comparison folder written into it. Change both when copying.
- **Baselines for the next change:** logged `C:/tmp/church6/new/runs`; 80 games `measurements/bench/last-wood.csv` = `C:/tmp/wood-full/new.csv`. Copy `C:/tmp/wood-full/cmp.py` and change `new=` and `old=`.
- Do not add up minutes from the "held" lines, as `C:/tmp/church3/gate.py` does: they are written only when the reason changes. `C:/tmp/church4/real.py` counts by the stock; `C:/tmp/church4/instrumentation.patch` logs every spend with its building.
- In the log, a public building held by `materials` names the ware (22 tools, 23 wood, 24 bricks); `cost` is gold, `kept` is what the rises keep. "rise value ... refused" is only logged and decides nothing.
- 12 games are too few to judge residents: the standard error is 40 to 120.

## Rules

- No push, pull request or issue without the user's OK. The OK so far covered only the stonemason fix.
- Read-only: `C:/tmp/play-starts`, `%APPDATA%/Open1602/saves`, other worktrees, `build/game`.
- Stop only your own processes, by process ID. Never use bare `git stash`.
- Chat replies to the user in caveman style (`CLAUDE.local.md`); files, commits and issues in normal English.
