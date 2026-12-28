# Industrialist handoff, 29 December 2026

Work in `D:/orca-workspaces/open1602/industrialist` on local branch
`p0mz0r/industrialist-fidelity`. Base `43b41e2b`, last integrated code
`b1ec3c23`, opening evidence `aa76d187`. Nothing pushed or released.
All implementation workers are integrated. Do not merge their branches again.

Read [behaviour](behaviour.md) for the evidence and [playbook](playbook.md)
for intent. Compare decisions first. Use survival, population, cash and
runtime as checks. The player stays neutral in an ally's war without an
independent reason to fight. Keep seed 20 and the player's files untouched.
The player welcomes short interviews and prepared scenarios for missing evidence.

## Overnight runs

The earlier run has been verified and committed. The final run started at 00:55 local time. Orca run `run_13f3903328c5` uses Claude
Opus 5.6 Medium. Check task status before rerunning anything.

| Output under C:/tmp | Orca task | Meaning |
|---|---|---|
| early-draw-control | task_da422977b0dc | Draw alone, 95a6f56c |
| combined-eeee439e | task_b5f6b9ecf1a3 | Earlier candidate, before the final fixes |
| combined-b1ec3c23 | task_76a69c8095fb | Final candidate, including tools, affordability, workshop and military fixes |

Final executable SHA-256 is `46B814FDFAE20123F419E9E10578AE6EEBB070FAD9924537D61044A6D651C6EC`.
Raw outputs live in each directory's `runs` folder. Check
`C:/tmp/industrialist-night-29/night.log` and the two `combined-*.txt`
comparisons there. The one-time watcher writes CSVs under its
`measurements/bench` directory. Ignore the control self-test. If interrupted,
check missing or failed games before resuming the queue. Do not rerun the shutdown script.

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
Commit verified tables and per-seed conclusions in the behaviour report
if still outstanding. Separate bundle effects from single-change evidence.

## Next investigation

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
