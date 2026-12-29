# Ship-only start: land first, ore as tie-break

[Decisions plan](decisions.md) · [Decision guide](playbook.md#founding-and-solvency)

## Capital crop requirement, 29 December

The Industrialist now skips the seat's default crop when searching from a ship without a city. The player values contiguous land and nearby minerals and can import crops. An explicit `FirstCrops` order still applies. The change leaves supplier searches, other characters and searches already in progress alone.

On seed 19, seat 7 finished its initial scouting at 218 seconds. The default wine requirement then excluded suitable land while the search lowered its area threshold and explored more islands. Only after abandoning the crop did the ship settle. Removing this requirement changed the capital and gave it domestic ore. The existing ranking and scouting budget are unchanged.

| Phase zero, 240 minutes | Capital / timber island | Founding times in seconds | First report of tools made | Residents at 240 |
|---|---|---|---|---|
| 19, b1ec3c23 | 9 / 19 | 832 / 866 | 200 min | 188 |
| 19, land first | 16 / 8 | 236 / 261 | 100 min | 330 |
| 17, both builds | 19 / 9 | 213 / 251 | 80 min | 490 |

Seed 17 produced identical final save hashes. Goods are sampled every ten minutes. Both openings still trail the player's roughly 50-minute tool chain. These two games do not measure long-run survival. The unit test covers a fertile smaller island, a larger island with ore, a Settler control and a custom crop order.

## Original ranking experiment

Order item 3 of the [decisions plan](decisions.md). When the Industrialist founds its first city from a ship (the Original search; a fixed or random first island is unchanged), `pick_island` tries the islands in a ranked order instead of island-number order:

1. Among the islands that pass the present need (`colony_island` and the area scan the founding tests), find the most free land (`free_land`).
2. Within `kFirstSiteBand` (80 %) of it, first an island with an ore vein (`View::free_deposit`) and a quarry slope, then one with a quarry slope.
3. Then the rest by free land.

A refused island still passes to the next, as before, and a failed pass lowers the need as before. The search starts at the top of the ranking. Other characters, Classic and every later colony search are unchanged. No saved state was added; the AI state stays at version 27.

`quarry_slope` is new. It looks for a free slope with rock behind it and a second slope beside it, as `mountain_walk` takes it for a quarry. It skips gold mountains (feedback 22). An ore mountain counts only while the iron mine still fits beside it once the quarry stands (`ore_face_left`), the rule of the quarry search (issue 950; user decision 2026-12-22).

## Fixtures

Two coast islands from a ship, two mountains each (`tests/unit/test_ai.cpp`):

* Equal land, the vein on the island the search order reaches second: the Settler takes the first island, the Industrialist the ore island.
* The ore island has about 76 % of the other's land and the search order reaches it first: the Settler takes it, the Industrialist the larger island.

Both failed with the rule switched off and pass with it.

## Mechanism run

Setup: a generated 4-player world, 500 × 350, 18 islands (`o1602-tool bench --players 4 --seed S --minutes 1 --ai-phase 1300 [--reveal-resources] --out`). The first-step delay keeps every computer from acting in that minute, so the save starts with ships and no Kontor. One seat was then made Settler or Industrialist with a preparation-only tool (the `aggressor` command with its character constant made an option, not committed). The characters were checked with the unmodified tool. Runs used the frozen committed tool (5b17be6a, SHA-256 `fa8933d6…9528`): `bench IN --minutes 120 --period 5 --per-player --out END`, `O1602_AI_LOG=1`, serial. The island facts come from a separate diagnostic build that only logs. n = 1 per arm: mechanism evidence only.

**Seat probes (10 minutes, all seats).** With the default visibility (seed 1) all four seats founded on the same island in both arms. An improved computer only knows the islands its ship discovered. Each pass explores one more island and lowers the need by 50, and the first island that passes is taken. Seat 2 had one candidate (island 8 at need 1700). With every island's resources revealed, one seat of twelve chose differently (seed 1, seat 2). On seeds 2 and 3 every seat matched.

| Game (120 min) | Arm | First island: free land, ore, quarry slope | Capital's first quarry | Second colony | End cities, people, gold |
|---|---|---|---|---|---|
| Seed 1 revealed, seat 2 | Settler | 8: 1,799, yes, yes | 22 min | 46 min, spices | 2, 145, 1,062 |
| | Industrialist | 11: 1,995, yes, yes | 54 min (site at 29 min, unaffordable until then) | none (sugar planned at 49 and 50 min, dropped) | 1, 357, 821 |
| Seed 3 revealed, seat 1 | Settler | 9: 1,075, yes, none by the helper | 23 min, on an ore mountain | 40 min, tobacco | 2, 270, 814 |
| | Industrialist | 9: 1,075, yes, none by the helper | 23 min, on an ore mountain | 39 min, sugar | 2, 255, 801 |

In seed 1 both candidates had an ore vein and a quarry slope, so land decided: 1,995 against 1,799. The Industrialist's other rules differ too, so the end numbers do not measure the first-site choice.

**Capital without ore or stone.** It did not occur. On all three seeds every island large enough for a capital had a free ore vein, as the generator guarantees resources. All but one also had a quarry slope by the helper. The exception, seed 3's island 9, has 19 usable slopes: 11 on ore and 8 on gold mountains. Its capital built its quarry on the ore mountain at minute 23, so it never lacked stone. No colony in the four games was founded for ore or stone; they were all crops. The seed 1 Industrialist's quarry vein ran low at minute 116, too late to show a follow-up colony.

## Assessment

* **The 80 % band** never decided anything here. The only diverging choice had both candidates within it with ore and quarry. A band test needs a map where the second-largest island has ore and the largest has none. Generated maps rarely make one. Keep 80 % until a custom map shows a case.
* **Most of the effect is the discovery order.** With normal visibility the ship takes the first island that passes, before it knows a better one. The playbook's "explore extensively while ship-only overhead is low" would need the first search to explore before it lowers the need. That is a separate change.
* **The quarry definition is resolved** (user decision 2026-12-22). The helper skipped every ore mountain, while the quarry search uses one once no other mountain is left (issue 950). It now takes the quarry search's rule: an ore mountain counts when it fits both a quarry and an iron mine. The runs above used the old helper; seed 3's island 9 ("none by the helper") may now have a quarry slope. Only games where an Industrialist has no city are affected.

## Files

* [Summary](../../measurements/industrialist-ship-start/summary.csv), [30-minute samples](../../measurements/industrialist-ship-start/periods.csv), [seat probes](../../measurements/industrialist-ship-start/probes.csv). Start saves (SHA-256): seed 1 revealed `3e66e915…158f`, seed 3 revealed `dc2c3aea…e102`. No saves or raw logs are included.
