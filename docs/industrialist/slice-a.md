# Industrialist slice A: strategy decisions

[Plan](decisions.md#slice-a-strategy-small-distinct-testable-without-benches) · [Playbook](playbook.md)

22 December 2026, base `b843a81d`. Three changes in `ai_strategy.cpp`, Improved computers only (`plan_strategy` runs only under `rivals()`). Each has a unit fixture in `tests/unit/test_ai_landing.cpp` that failed before its commit.

| Step | Change | Fixture |
|---|---|---|
| A1 | `plan_strategy`: land as a standing goal only for `kSettler` (and the aggressor); the industrialist takes the generic branch (`money >= 8000 && cities < 3`) | `ai strategy: an industrialist seeks land only with gold to spare and few cities, as every computer` |
| A2 | `war_plan`: below level 3 the industrialist skips every pressed rival without `holds_wanted_crop` | `ai war plan: below the hardest level an industrialist arms against a pressed rival only for a crop` |
| A3 | `in.trade_partner` for the trader and the industrialist | `ai strategy: an industrialist counts a trade treaty as partnership, as the trader does` |

A test hook `Engine::plan_strategy_for` drives the strategy review. No saved state changes: AI state version 27 stays. No new constants.

## A1 side effects

Only `colony_money` reads `goal::kLand`. With the goal land or gold, an improved computer founds a colony with `min(ai_land_colony_money, 3000)` gold in hand (2,000 by default), otherwise with 3,000. Without the land goal, the industrialist's colonies now cost 3,000 gold in hand. That covers every reader of `colony_money`: colony savings and planned colony gold (`ai_budget.cpp`, `ai_planner.cpp`), the colony commitment cost, the home city's savings check, and the settle refusal in `ai_settle.cpp`. The bench shows it: the same sugar colony plan is booked at 3,000 against 2,000 before. Nothing reads `goal::kEconomy`. The other readers of the Settler character are growth scope, which already branches on `kIndustrialist`, and `war_plan`'s `willing`, which A2 narrows.

## Mechanism run

9 Gigantes, seat 9, 120 game minutes per run, logged (`O1602_AI_LOG=1`), serial, one frozen `o1602-tool` built at `1c01657c`. The Settler arm uses `giants.o1602` (SHA-256 `fddba221…`). The Industrialist arm uses `industrialist.o1602` (`c9b130b6…`, seat 9 set to character 5, see [growth scope](growth-scope.md)). Games differ by `--ai-phase`. One control run used the base code (`b843a81d`) on the Industrialist input, phase 0. n = 1 per arm and game: mechanism evidence, not significance.

| Run | Goal changes | to land | to military | to economy | Wars declared (by / on seat 9) | Colonies founded (crops) | Partner stance changes | Pressure | Partners at end | Cities | Residents | Gold |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Settler p0 | 1 | 1 | 0 | 0 | 0 / 0 | 2 (sugar, any) | 2 | 0 | 0 | 5 | 5,084 | 239,389 |
| Industrialist p0 | 1 | 0 | 0 | 1 | 0 / 0 | 1 (sugar) | 8 | 0 | 8 | 4 | 4,753 | 243,037 |
| Base Industrialist p0 | 1 | 1 | 0 | 0 | 0 / 0 | 1 (sugar) | 5 | 0 | 2 | 4 | 4,753 | 243,037 |
| Settler p300 | 1 | 1 | 0 | 0 | 0 / 0 | 2 (sugar, any) | 4 | 0 | 0 | 5 | 4,967 | 257,396 |
| Industrialist p300 | 1 | 0 | 0 | 1 | 0 / 0 | 1 (sugar) | 8 | 0 | 8 | 4 | 4,912 | 218,041 |
| Settler p900 | 1 | 1 | 0 | 0 | 0 / 0 | 0 | 1 | 0 | 0 | 3 | 5,240 | 251,281 |
| Industrialist p900 | 1 | 0 | 0 | 1 | 0 / 0 | 1 (sugar) | 8 | 0 | 8 | 4 | 4,732 | 222,417 |

Seat 9 starts each run with 3 cities at game time 8.75 h.

* **A1.** The Settler takes the land goal in every game. The Industrialist moves from the goal it carried in the save to economy and keeps it; in p0 that is at 33,621 s, the same review at which the base Industrialist moved to land. The Settler's second colony (crop "any", 255) is a land colony from the land goal. The base Industrialist did not found it either: under the land goal and under economy alike, it planned the same crop-255 colony at 38,508 s and had not founded it by minute 120. Over these 120 minutes A1 changed the goal and the colony gold in hand, not which colonies were founded.
* **A2.** No arm pressed a rival, armed (`goal: military`) or declared war. Nobody declared war on seat 9 either. The mechanism run does not exercise A2; its evidence is the fixture. A4 (press +25) is not needed on this evidence.
* **A3.** The Industrialist marks all eight trade-treaty players as partners at its first review and keeps them to the end. The Settler and the base Industrialist only reach partner by mood (above 20) and drop back to neutral.
* **Control.** The base Industrialist's end save is byte-identical to tool-chain round 4's (`ce63a2d3…`), as is the Settler p0 end save (`75bdf068…`). Slice A's Industrialist p0 end save differs (`7628acb0…`), but its residents and gold equal the base run's. In this game the change stayed in the AI's own strategy state.

## Reproduction

Build `o1602-tool` (Release, Ninja, LLVM-MinGW clang) at the slice commit and copy it to a frozen folder with the two inputs. Then run [run.ps1](../../measurements/industrialist-slice-a/run.ps1) (phases 0 and 300; phase 900 the same way), each run:

```text
O1602_AI_LOG=1 o1602-tool bench ARM.o1602 --minutes 120 --period 5 --per-player --ai-phase PHASE --out ARM-pPHASE-end.o1602 > ARM-pPHASE.txt 2> ARM-pPHASE.err
python -I measurements/industrialist-slice-a/summarize.py RUN_DIR 9 > summary.tsv
```

Logged runs took 27–45 minutes each on this machine. Raw outputs: [summary.tsv](../../measurements/industrialist-slice-a/summary.tsv), seat 9 strategy lines in [events.txt](../../measurements/industrialist-slice-a/events.txt), five-minute samples in [seat9-samples.txt](../../measurements/industrialist-slice-a/seat9-samples.txt). No saves or full logs are included.
