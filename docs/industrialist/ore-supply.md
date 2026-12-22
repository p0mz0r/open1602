# Ore for a capital without a vein, from a city it already owns

[The ore gap](ore-gap.md) left the Industrialist's capital without ore for two hours on maps where only its second city had a vein. This round asks for the iron mine in that city and then holds the city's materials for it. Asking alone moved A1's first mine request from minute 104 to 53 but changed nothing else: the mine stayed unaffordable until minute 134 and the endpoint was byte-identical. Holding materials in the colony brought A1's mine 39 minutes earlier and the first ore to the capital 37 minutes earlier, with 105 t instead of 45 t. A1 also ended with 93 fewer people and 589 less gold. A3 did not move: while home was the capital, the iron mine was not yet unlocked, and from minute 99 the colony itself was the growth capital. These are single runs (mechanism evidence), not rates.

## What the Industrialist does

Commit 1 (`1e89f280`) adds the trigger and the request. `ore_supplier` (engine/sim/src/ai/ai_planner.cpp:2629) applies only to the Improved Industrialist. It fires when the growth capital's island has no mineable ore vein, its Kontor buys tools (the `buy_settings` want from the growth forecast), no iron or ore waits there (`tool_link` gives the mine), and none of its cities has an iron mine. It then names the own city on another island with a mineable vein that is nearest to the capital by `freight_forecast`. At each visit after its founding stages, that city asks for the mine with `need_iron_mine` (ai_planner.cpp:1487–1492). No colony is founded for ore. With no such city, nothing happens (a `ponytail:` note in `ore_supplier`: the early ore colony follows after slice B).

Commit 2 (`e656875b`) holds the materials. `saving_for_mine` (ai_planner.cpp:2616) also holds in `ore_supplier`'s city while its mine waits for supplies. `material_lock` then stops that city's ascents, and `run_stage` builds nothing else after urgent food. The capital keeps its smelter, toolmaker and save-for-mine rule.

Commit 3 (`b9b7a9c6`) gets the ore home on the existing supply runs. `supply_wares` lists ore only from the capital's stage 0x1f or from citizens' wants (ai_logistics.cpp:1107). Seed 1's capitals reached 0x1f at minute 42, but seed 3's never passed 0x17 in three hours. `supply_wares` now also lists ore for the Industrialist's growth capital without a vein while one of its cities on another island has an iron mine (ai_logistics.cpp:1118–1130). The runs take it from that city like any own source, or from a trade partner's Kontor when no own city holds at least 15 t. In these four runs it changed no endpoint. In A1 ore was already listed, and in A3 the colony was the capital by then. No saved state changed (AI state stays 27). Other characters and Classic are unchanged.

## Save for mine

Base never holds for a home mine that cannot exist. The rule needs the mine slot to be waiting for supplies, and only `develop_mine` sets that state, after `need_iron_mine` found a vein. Without a vein, `need_iron_mine` marks the slot tried instead. The rule was also limited to the growth capital, so it held nothing for a colony's mine. With commit 1, the A1 colony asked for its mine at minute 53 (`mine 22401 and its market unaffordable`; base first asked at 104). For the next 40 minutes tools and wood never stood in its stock together, the same pattern [round 4](tool-chain.md) found in the capital. Tools sat at 24–30 t while wood stayed at 1–9 t, then wood held 30–50 t while tools stayed at 0–5 t. Gold stayed below about 1,000 from minute 60 on. In commit 2 the colony locked for 27 of minutes 53–95 and placed the mine at 95. Its population stopped growing during the hold and the empire never caught up: 264 against 308 people at minute 90, and 344 against 437 at 180.

## Runs

Arms as in [the ore gap](ore-gap.md): A has no ore at home, C keeps it (the control). The digit is the seed, home is island 16 (seed 1) or 9 (seed 3), and the colony is 14 or 15. Minutes are 1-based after the start save. Mine is the iron mine's placement in the colony (log). Ore home is the first minute and total tons of ore unloaded from own ships at the capital. Tools bought are Kontor purchases at the capital. Blocked minutes count minutes with an eligible capital ascent short of tools while the lock was off. A dash means nothing through minute 180.

| Arm | Code | Colony mine | Ore home, minute / t | Iron made home, t | Tools made / bought home, t | Blocked on tools | End people / gold / cities |
|---|---|---|---|---|---|---|---|
| A1 | base | 134 | 148 / 45 | 33 | 47 / 97 | 10 | 437 / 1,051 / 2 |
| A1 | commit 1 | 134 | 148 / 45 | 33 | 47 / 97 | 10 | 437 / 1,051 / 2 |
| A1 | commits 2, 3 | 95 | 111 / 105 | 85 | 95 / 84 | 0 | 344 / 462 / 2 |
| C1 | all | 146 (home 71) | 158 / 30 | 110 | 89 / 86 | 0 | 366 / 553 / 2 |
| A3 | all | 146 | – | 0 | 0 / 95 | 0 | 420 / 1,658 / 2 |
| C3 | all | 169 (home 115) | – | 0 | 0 / 98 | 13 | 336 / 824 / 2 |

The base rows reproduce [the ore gap](ore-gap.md) exactly. C1 and C3 have a vein at home, so the trigger stays off. In A3, `ore_supplier` named island 15 from minute 63, but `need_iron_mine` stopped at the iron mine's unlock check. From minute 99 island 15 had the land to be the growth capital itself. It has a vein, so the trigger was off when its first mine request came at 127, and the existing capital chain placed the mine at 146. Commit 1's endpoints are byte-identical to base in all four arms. In A1 it moved the first request from minute 104 to 53, four minutes after the colony's founding. In A3 the first request came at 127 in every version.

## Reproduction and data

Base is `a91af172` (`p0mz0r/industrialist`). Release warnings-as-errors build, original data, improved computers, seat 1 (Industrialist), `O1602_AI_LOG=1`, one run per arm, serial. The start saves are the ore gap's A1, C1, A3 and C3 checkpoints. They were made with its preparation-only edits, which are not committed. Their SHA-256 hashes match [its run table](../../measurements/industrialist-ore-gap/runs.csv) (A1 `b498aa56…`, C1 `07f354a4…`, A3 `2a96fb6a…`, C3 `b4825972…`), so no new preparation was needed. In PowerShell, with the tool on PATH:

~~~powershell
$env:O1602_AI_LOG='1'
foreach ($arm in 'A1','C1','A3','C3') {
    o1602-tool bench "$arm.o1602" --minutes 180 --period 1 --per-player --out "end$arm.o1602" 2> "$arm.log"
}
~~~

The table comes from replays with the ore gap's observer lines (bench.cpp `M`/`G` per-minute ledger and houses.cpp `H` blocked ascents), applied locally and removed again. The observed base, request and save variants matched the endpoints of the unmodified base, commit 1, commit 2 and commit 3 tools byte for byte. The observed request and save builds also carried commit 3's ore listing, which changed no endpoint here. [Summary](../../measurements/industrialist-ore-supply/summary.csv), [run hashes and endpoints](../../measurements/industrialist-ore-supply/runs.csv).

Unit test: `ai: an Industrialist capital without a vein gets its iron mine from an own city with one` (tests/unit/test_ai.cpp). In it the capital has no vein and the colony has one. The Settler gets no supplier. The Industrialist gets the colony, but none once tools are not bought, ore waits at home, a mine exists, the capital has its own vein, or the colony has none. The colony saves while its mine waits for supplies, while the capital and the Settler do not. Once the colony has a mine, the capital's supply runs list ore, the colony's do not, and the Settler's capital does not. Commit 1's part does not compile on the base. Commit 2's saving checks fail on commit 1, and commit 3's ore check fails on commit 2.

## Open

* Commit 2 trades colony growth for earlier home ore, as round 4's rule did outside the capital. Keep it, limit the hold to the lock, or drop it: that is a decision for the user. Commits 1 and 3 alone change no endpoint on these maps.
* A3 is limited by the iron mine's unlock while home is the capital. After that, the colony is the capital.
* Commit 3's runs may buy ore at a partner's Kontor when the own mine has none to spare. That did not happen here.
* An early ore colony when no own city has a vein follows after slice B. Stone and quarry colonies are deferred (see [decisions](decisions.md)).
