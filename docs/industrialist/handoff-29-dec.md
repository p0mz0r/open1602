# Industrialist handoff, 29 December 2026

Work in `D:/orca-workspaces/open1602/industrialist` on local branch
`p0mz0r/industrialist-fidelity`. Base `43b41e2b`. Nothing pushed or released.

## Afternoon checkpoint at `62572f97`

The latest gameplay change is `1cfd1184`. Near the deep mine or large
shipyard population threshold, the Industrialist can let houses rise
through a goods shortage. Food and debt safeguards remain. In the
[four logged games](early-tools.md#milestones-before-goods), seed 17 phase
zero got its deep mine at minute 247 instead of 433. Net tool spending in
minutes 240–480 fell from 33,670 to 9,030 gold there. That game ended
poorer. Seed 19 still bought ore and built no deep mine. All four games
ended with positive net tool sales, which exclude input and upkeep costs.

The [relay measurements](food-and-freight.md#relays-across-cities-with-several-kontors)
at `62572f97` add no gameplay changes. Multiple Kontors are opt-in for bench
games. Keep the matched benchmark on its original settings. Planned relays
remain open for maps with many adjacent settlements.

The [milestone benchmark](../../measurements/bench/combined-1cfd1184.csv)
finished under `C:/tmp/combined-1cfd1184`. All 64 games reached minute 1,200
with exit zero and empty error logs. All save hashes and 320 seats checked.
The private executable and the local warnings-as-errors build both hash to
`0BAD8F94C0A55A816BA8EE14FEF8D01A54E8A899D12D3380544D693012886DCD`.
Orca run `run_06e5bf62c041`, task `task_995a434b0500`, verified the results.
The same CSV was regenerated from raw output. See `REPORT.md` in that run
directory for the paired comparisons. Only four starts underlie the 64 games.

| Build | Industrialist collapses | Mean residents | Mean final gold | All collapses |
|---|---|---|---|---|
| Draw control | 17/64 | 1,002 | 185,956 | 57/320 |
| Siege order `439144bc` | 3/64 | 1,168 | 334,189 | 43/320 |
| Milestones `1cfd1184` | 5/64 | 1,145 | 365,499 | 53/320 |

Relative to the siege order, one Industrialist collapse disappeared on seed
17 and three appeared on seed 18. The paired change in residents was −23
with a standard error of 40. Across all seats it was −51 with a standard
error of 26 by game. Keep the milestone rule for the player's stated
priority. The results leave its overall economic effect uncertain.

The three new collapses are all seat 7. The first difference below refers
to the reported city count, population, gold or economic breakdown versus
`439144bc`. Persistent debt starts at the first negative sample followed by
only negative samples through minute 1,200. Reports are 30 minutes apart.

| Seed 18 phase | First difference | Persistent debt | Final gold before / after |
|---|---|---|---|
| 300 | 390 | 540 | 303,394 / −444,020 |
| 375 | 270 | 420 | 550,059 / −232,619 |
| 450 | 210 | 450 | 100,578 / −508,654 |

Three logged replays under `C:/tmp/ind-milestone-debt/runs` reached minute
570 with exit zero. All 19 seat 7 population and economy reports per replay
match the corresponding benchmark samples. At the start of persistent debt,
capital 15/0 had no cocoa on phase 300 despite demand. On phases 375 and
450, it had no tobacco goods or spices and the ledger showed no receipts
of either despite demand. The reported food supply ratio was 128 in all
three. Compare freight and trade before the loss of residents with the same
phases on `439144bc`. The shortage coincides with debt and does not establish
which came first.

No replay logged a milestone clearing an existing material lock. The rule
can also prevent a lock from being set without logging that decision.
Trace that branch before attributing these losses to the rule.

The full suite in `build/milestone-full2.log` ran 2,413 tests with 10 skips.
All eight failing tests and 40 failed checks match `C:/tmp/main-tests/main.log`.
Both AI checks and the whitespace check passed against `9a0f3bc3`.

## Earlier daytime work

Monuments now avoid reserved service plots (`20c37eb6`). The three
[town plan](town-plan.md) replays match the earlier `b1ec3c23` save hashes
on seed 17 phases 825 and 1050 and seed 18 phase 975. They predate the fix.
Exclude seed 18 phase zero because its hash differs for an unknown reason.

The replacement ore outpost uses its own bill (`d76ca790`, `a341a0c2`).
Both [combined openings](behaviour.md#replacement-outposts-at-a341a0c2)
founded outposts late. Neither shipped ore by minute 300. Buying ore below
2,000 gold while domestic supply is interrupted was
[tested and rejected](early-tools.md#rejected-buying-ore-below-2000-gold).
Self-sufficiency in tools comes late, see the logged games below.

The overnight results below describe an earlier build. Since then the first
island search changed (`af768721`), the Industrialist's toolsmith lost its
artificial output cap and bids account for working domestic production
(`6fc72fee`, `e16717d9`). Houses can follow the toolsmith before luxury
goods arrive. The ore colony can wait for materials in transit. Replace a
depleted mine while stored iron still lasts (`ec2c79cf`). Ship spare tools
to unpopulated colonies before selling them (`2c8e9ea4`, `e3b61d03`).
Check whole-empire tool costs using the gold log added in `ba9b598a`.

The player's answer supersedes the earlier evacuation experiment. Keep
`0da9eb8d` when integrating tower work. An outnumbered party holds even if
reinforcement is currently impossible. Preserve shared-island targeting
and tower recall. Do not reapply the military-gaps branch. Landing plans
now count towers guarding all markets and the Kontor. The [tower runs](military-behaviour.md#landings-against-towers)
used the older evacuation rule. The repeated
turns at the ringed tower persist in replayed old saves. The shared engine's
chase causes them, for every computer character, so the AI code is unchanged.
The player decided to leave `Military::decide` alone. The Industrialist now razes
buildings clear of the towers first and storms the tower afterwards.
The `20c37eb6` benchmark does not contain this change.

The freight worker reran interrupted checks and reproduced both game hashes.
Exclude the interrupted urban runs f-s18-p1125 and f-s19-p975. Their empty
hash files do not establish completion. The full suite with game data at `e4ef1b77` ran 2,411
tests with 8 failures and 10 skipped. With the new siege order 2,412 ran, with
the same 8 failures. They also failed in the overnight run
(`build/fidelity-full.log`): seven savegame data tests and the History Edition
folder test. `main` at `d6f5f389` fails the
same 8 with 40 failed checks in the same files, so they do not come from this branch. The matched
benchmark at `20c37eb6` [is finished](behaviour.md#integrated-run-at-20c37eb6): 3 collapses, against
17 in the control and 8 at `b1ec3c23`. The same games with the siege order
(`439144bc`, `C:/tmp/combined-439144bc`) differ in one of 64, with the same 3
collapses. [Logged 1,200-minute games](early-tools.md#whole-games-the-gap-closes-but-late) on seeds 17 and 19
show the Industrialist selling tools from about minute 480 to 600 on. Buying
through minutes 240 to 480 costs 20,000 to 35,000 gold and is the next target. Leave seed 20 alone until
the player reports that game finished.

Read [behaviour](behaviour.md) for the evidence and [playbook](playbook.md)
for intent. Compare decisions first. Use survival, population, cash and
runtime as checks. The player stays neutral in an ally's war without an
independent reason to fight. Keep seed 20 and the player's files untouched.
The player welcomes short interviews and prepared scenarios for missing evidence.

## Overnight runs

Both runs finished. The [final comparison](behaviour.md#final-integrated-run-at-b1ec3c23) and both CSVs are in this branch. Orca run `run_13f3903328c5` uses Claude
Opus 5.6 Medium. Check task status before rerunning anything.

| Output under C:/tmp | Orca task | Meaning |
|---|---|---|
| early-draw-control | task_da422977b0dc | Draw alone, 95a6f56c |
| combined-eeee439e | task_b5f6b9ecf1a3 | Earlier candidate, before the final fixes |
| combined-b1ec3c23 | task_76a69c8095fb | Final candidate, including tools, affordability, workshop and military fixes |

Final executable SHA-256 is `46B814FDFAE20123F419E9E10578AE6EEBB070FAD9924537D61044A6D651C6EC`.
Raw outputs live in each directory's `runs` folder. The overnight watcher exited early.
The results were regenerated directly from the raw runs and checked against the
control. Do not rerun the shutdown script.

## Verify and record

From the repository root, regenerate from raw outputs if needed.

```powershell
foreach ($build in 'combined-eeee439e','combined-b1ec3c23') {
    python -I measurements/industrialist-final/summarize.py "C:/tmp/$build/runs" "measurements/bench/$build.csv"
    python -I measurements/bench/pair.py early-draw-control $build
}
```

Require 64 successful games per build, 320 rows, end minute 1200, no
stderr, matching characters and phases. Seeds 17, 18, 19 and 21 use seats
0, 7, 7 and 3 respectively. Sixteen phases per seed still represent four
starts. The earlier draw changed seats. Compare with 17/64 collapses and
1,002 mean residents on the matched control. Retire the old 9/64 comparison.
The final build led the control at minute 180 and trailed at 240. Trace this
interval on seed 19 first. Its median final gold fell from 165,346 to 10,202.

## Overnight investigation list (superseded by the daytime checkpoint)

1. Start with `C:/tmp/decisions-b1ec3c23/runs`. Both timber outposts
   followed founding within 40 seconds. On seed 19 the capital itself
   took 832 seconds. Trace scouting, colony tools, ore freight, bricks
   and cash before changing priorities. Toolsmith priority at 9,470 seconds
   left one gold. First reported tool output came by minute 200 versus
   80 on seed 17. The player had the chain around minute 50.
2. Verify a church actually uses its reserved plot in a solvent town.
   The replay proved a workshop could leave it free. Open blocks and
   redevelopment still need observed use. See [town plan](town-plan.md).
3. Check [military limits](military-behaviour.md) before claiming full
   fidelity, especially shared islands, tower recall and beaten landing parties.

The warnings-as-errors build passed. No-data filters `ndustrialist` and
`ai` passed 91 and 684 tests respectively, with overlap. Full original-data
run in `build/fidelity-full.log` had 2,395 run, eight failures, ten skips.
All 40 failed check locations matched `C:/tmp/merge-tests.log`. Original-data
save continuity remains unverified. Keep the existing character assignments
when loading saves and check AIST 28 compatibility for timber outposts.
