# Timber outpost, first island and supplier choice

[Decision guide](playbook.md#founding-and-solvency) · [Archived wood colony](wood-colony.md) · [Archived crop choice](colony-crop.md) · [First island ranking](ship-start.md)

Only the Industrialist uses the new settlement rules. Earlier character assignment changes which seats get each character in fresh Improved ship starts with Industrialists enabled.

## Rules

* **Timber outpost.** Right after founding the home city by ship, the same ship takes a Kontor and five foresters to the nearest island with a wood at its shore, at most 90 seconds of sailing away (`start_timber_trip`). The home city keeps the materials of its first order and one house. The gold budget must carry both. If one of these fails, or no such island turns up within ten minutes, the goods stay at or return to the home city and nothing is tried again.
* **While it is an outpost** it builds foresters only, takes no other city's place, needs no guard ship and gives all its wood to the supply runs (from the least run of 10 t on). Committed materials stay. Tools and every other good keep the normal reserve.
* **Home forestry.** The capital can order a first forester as soon as uncommitted wood falls below the cost of a house. After the outpost's first ten minutes, only a wood delivery in the last ten minutes lets it suppress another order, and only while a house is affordable in wood.
* **It becomes a colony** when the best planned crop grows there and the home city wants it. From then on every normal rule applies.
* **First island.** Land counts as the largest unbroken region instead of the sum of all free tiles. For the first five minutes the ship looks for an island with land, ore and a quarry before it settles for less.
* **Supplier for a crop.** The colony plan counts what the home city's people lack of the good (`shortage_value`), only where a known island with room grows the crop. It plans no plantation the gold could not run. Its ship takes the nearest island with room instead of the largest. The search without a crop takes only land for a town, unless the home city lacks food or cloth.

The archived wood colony differs in three points: its island counted as a source of its crops, so no colony for them followed; its goods were free; and it had no limit on gold or distance.

## A ship that circled its own island

The first version sailed 30 minutes late. Between the founding and the city's first order the ship got a guard route round the home island, and the search waited for it. The trip now ends that route. The trip also gets its look at every order of the city, not only once a whole order is through.

## Evidence

Mechanism runs, not a measurement: seeds 17, 18 and 19, 8 player slots with 5 computers, 240 minutes, `--level 2 --ai-phase 0 --industrialists 1`, one run each, base 43b41e2b. The table shows the Industrialist's seat, base / new.

| Seed | Outpost after founding | Residents 30 min | 60 min | 120 min | 240 min | Gold 30 min |
|---|---|---|---|---|---|---|
| 17 | 23 s | 59 / 96 | 144 / 136 | 184 / 144 | 662 / 603 | 2,405 / 1,064 |
| 18 | 96 s | 46 / 80 | 89 / 116 | 154 / 132 | 264 / 168 | 2,570 / 804 |
| 19 | 41 s | 34 / 39 | 175 / 124 | 207 / 144 | 690 / 239 | 6,082 / 4,160 |

* The home city reached its main stage earlier in all three games: 1,963 s against 2,355 s, 2,487 s against 3,479 s and 2,617 s against 2,869 s.
* After that it fell behind in all three: 132 to 144 residents from minute 90 to at least minute 120, with about 1,000 gold, short of the main stage's next step. The base waits at the same step in seeds 17 and 18. In seed 19 it had the gold to skip it.
* The likely cause is the gold: the outpost's buildings and running costs leave 1,300 to 1,900 less at minute 30. This was not tested by itself.
* This is the archived wood colony's pattern again: ahead for the first half hour or hour, behind later. Three games cannot tell the size. Before release, compare 64 games against a control with the same early character draw. The old `colony-load.csv` uses different seats.

No outpost became a crop colony in these games; that rule is covered by unit tests only.

## Characters dealt before the first island

The first island rules never ran in a normal new game: a computer got its character with its first strategy, after its first city. Now an improved computer that starts with a ship and has no character gets it before its first search, by the same draw (`deal_character`). This happens only with Industrialists in the game's pool; otherwise the character comes with the first strategy as before. Characters already set stay. The strategy keeps its times.

The seats of a new game therefore get other characters than before, and **new games are not comparable with earlier CSVs seat by seat**. Base and new assignments with the settings above (seat: character):

| Seed | Before | Now | The Industrialist's first island now |
|---|---|---|---|
| 17 | 0 conqueror, 1 aggressor, 2 trader, 3 Industrialist, 7 settler | 0 Industrialist, 1 trader, 2 aggressor, 3 settler, 7 conqueror | 19 at 213 s, first of its ranking |
| 18 | 0 Industrialist, 1 aggressor, 2 trader, 3 settler, 7 conqueror | 0 settler, 1 conqueror, 2 aggressor, 3 trader, 7 Industrialist | 15 at 44 s, first of its ranking |
| 19 | 0 aggressor, 1 conqueror, 2 settler, 3 Industrialist, 7 trader | 0 aggressor, 1 trader, 2 conqueror, 3 settler, 7 Industrialist | 9 at 832 s, tenth of its ranking |

In seed 19 the ship explored for five minutes, found nothing with land, ore and a quarry, and then lowered its demands trip by trip as every computer does. Another computer had meanwhile settled island 13. Whether scouting pays is not measured.

The outpost table above was measured before this change, with the old seats on both sides.

## State per behaviour

| Behaviour | Seen in the logged games | Covered by unit tests | Open |
|---|---|---|---|
| Timber outpost | Founded in 3 of 3, its wood reached the home city | Start, four exceptions, Settler and Trader, save and reload | Falls behind after minute 60; 64-game run |
| Wood runs, guard count | 10 to 23 wood runs in 240 minutes | Reserve, committed goods, least run, conversion, Settler | None known |
| Outpost becomes a colony | Never happened | Need, fertility, Settler | A game where it happens |
| First island | Ranked in 3 of 3 with the characters dealt early | Unbroken land, scouting and its ends | Whether scouting pays; a late start in seed 19 |
| Need, room, gold and distance of a supplier | Colonies planned, the effect not separated | Rank by need and room, no plantation without gold, start of the search, land for a town, each with a Settler | 64-game run; two earlier versions of the need rank did not pay |
| Characters dealt early | New seats in 3 of 3 | New game without `set_character`, same result twice, reload, pool without Industrialists | New base run needed |

A game that holds an outpost or its trip is saved as AI state version 31; other games keep their version. Another branch that adds a version 31 must be renumbered on merging. Builds before the [merge at `3e691eed`](merge-3e69.md) wrote 28.

Checks: all 620 AI tests pass (3 skipped). The full suite has 10 failures of 2,311. Eight of them fail in a build of the parent branch too; the other two (own savegame size, updater package) fail in sibling builds without zlib as well, and this build has none. View and constants checks and clang-format 18 are clean; clang-tidy 18 reports nothing new in the changed AI files.
