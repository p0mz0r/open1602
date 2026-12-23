# A garrison before a surprise landing

Step 6 follow-up on `p0mz0r/colony-garrison`, from `11daace1`. Seed 17, five Improved computers, level 2, Industrialists on, one game per phase and arm. [Seat samples](../../measurements/colony-garrison/seats.csv) and [selected events](../../measurements/colony-garrison/events.txt).

**Verdict.** Recommend the Shipped rule for integration as a narrow correction to the cannon reserve. It gave the original supplier its first tower at the normal price. The victim and attacker finished solvent, and phases 0, 300 and 600 reproduced the parent saves byte for byte. The trader in phase 600 still had no means of defense. In phase 900 seat 2 was eliminated and the attack moved elsewhere. One seed cannot establish a balance improvement or prove that a tower would win the same battle.

## Why both cities were empty

**Island 15, phase 900.** In [the original collapse](collapse.md), supply orders went from 15/0 to 22/0 (L22711, 22751), with actual exports at L23938. At minute 310 the supplier had 64 internal units of cannons (ware 13, L27416). The threshold of 32 for a satellite is only a first check. Construction needs 64, plus 32 wood, 192 bricks and 64 tools. At 19141 s the army reached core 11 with upkeep 143 + 14 against a budget of 103 (L28745). At 19754 s Aggressor 3 declared and landed three in the same second (L30083–85). Debt disbands came later (L38124 onwards). Peace orders gather soldiers at the local Kontor and disband only on islands without an own city.

The requested parent already includes [the supply hold](supply-hold.md). On that build the same empty landing became a raid at 19724 s (base900 L30025–27). The supplier fell from 144 to 26 people by minute 340 but survived. Seat 1 later abandoned home in debt (L49946). The 29164 s landing was against three field soldiers and one in a castle (L54627).

**The hourly review moved the home designation, leaving the soldiers behind.** In a temporary build of the parent I printed the home island, troops near both ports, stock, price and gates immediately before the tower test (`ai_military.cpp:1003`). [Selected checks](../../measurements/colony-garrison/probe.txt) give stock / cost in units of 1/32 t. The last check at 17991 s had six soldiers near home on 22. By 18010 s home was 15, with zero there and six still near 22. The hourly reinitialization recalculates land and calls `choose_home` (`ai_core.cpp:31,1010-1012,1159-1170,1343-1372`). The later city reports show 1332 land on 15 against 1299 on 22 (base900 L27679-81). The later city can replace a more populous one if it has more land.

* The peacetime transport rule needed an army above eight and eight near home. When nine stood near 22 at 18990 s, the destination was already home. The four-man relief path also requires a different destination and enemy troops ashore (parent `ai_military.cpp:1086-1108`).
* Home required **65** cannon units. The outward supply route left **64** (`ai_logistics.cpp:1843-1853`, base900 L27417). Of 367 checks before the raid, just one passed recruitment, unlock and affordability together. At 18373 s training blocked, at 18845 s wood was zero, at 18990 s only the extra cannon threshold blocked, and by 19135 s the army was at core and over budget (base900 L28497). The tower site search never ran. See `ai_world.cpp:319-345` and `ai_military.cpp:970-1020`. The two probes agree on all common fields. The second explicitly tracked the change of home.

**Island 20, phase 600.** Trader 7 had 303 seconds of warning (historical L17602–04 and L18226–28). At 13200 s it had 589 gold, 440 taxes against 605 running costs, no recorded cannon stock, no castle and no troops (L17753–55 and stdout). The parent home cannon threshold is 65. It had no other port to supply soldiers. Conqueror 0 freed the island at 14266 s (L20007). More emergency recruitment cannot supply a missing castle or cover a civil deficit.

## Three rules tested separately

**Party, early transport** (`4541a0b6`, superseded). Send troops already on the payroll to an empty growth capital or recent exporter near a non-allied settler ship, with cash positive and at least six troops near home. The fixture `ai defense: an exposed supplier gets a garrison before a landing` went from zero to four troops in two minutes. In phase 900 ship 16 took the order at 17858 s and sought a beach at 18101 s (party900 L25796, 26400). Aggressor 3 instead landed on 0’s island 10 (L29642). Seat 1 kept 773 people on 15 and 342 on 22, but Conqueror 0 wiped out seat 2 (L48597, 58708). In phase 300 seat 7 sent ship 5 for the same garrison three times. Phase 0 finished 573 people below the parent.

**Tower, first defense at any home** (`1ea17807`, replaces the transport change). In `ai_military.cpp:1001-1009` an Improved home with no stone tower in its plan and no field soldiers on its island gets the same cannon threshold as a satellite. The full material price, normal recruitment and building budgets, unlock and site checks still apply. This changed play on 22/0 as early as 13919 s (tower900 L18516). Seat 1 founded its supplier on 21 instead of 15. Four attackers landed against zero troops and towers there at 18994 s (L28551). The party was gone seven minutes later and the city survived (L29645, 70833), but the rule missed the exposed supplier. Seat 0 lost all its cities.

**Shipped, final code** (`db21b108`). `Engine::recruit` in `engine/sim/src/ai/ai_military.cpp:1000–1011` limits the first-tower exception to an Improved home that received cannon freight in the last hour (the ledger's minute history). This keeps the normal reserve when all cannons were produced locally. It uses no hidden rival intent or strength threshold. The attack was a surprise, and the attacker looked weaker at 17858 s (35 against 34). No new constant, mission, save field or character rule. AI state stays at 27. Emergency recruitment, troop transport, war initiation, scripted seats, pirates and Classic are unchanged.

`ai defense: a supplier chosen as home can spend its last two tons on its first tower` in `tests/unit/test_ai_landing.cpp` failed before this change. With the rival offshore the solvent colony spends 300 and exactly 64 cannon units in one recruit pass. Controls in debt, in Classic and with locally produced cannons spend nothing.

## What changed in the final game

**Phase 900.** Seat 1 received 64 units of cannons on 15/0 (shipped900 L27237). The first cash difference appears immediately after the 18990 s opportunity, 300 gold for a tower (L28273). The next ledger sample records `13:construction=64` (L28745). At 19516 s Aggressor 3 chose 0's island 10, landing three there at 19654 s (L29483, 29724). No landing on 15 followed. At minute 340 the supplier had 152 residents against the parent's 26. At 600, 560 remained on 22 and 638 on 15. The colony survived without a repeat of the original battle.

Ten-minute cash samples stayed positive, with minima of 156 for seat 1 and 82 for seat 3. Seat 1 paid about 30580 more in military upkeep over the full game, though about 1930 less through minute 400. Seat 3 paid about 4750 less overall. Seat 2 lost all its cities. At 29474 and 29514 s, seats 0 and 3 landed against 16 and 17 defenders on island 12. Seat 0 freed it at 30443 s (L52385, 52439, 55051). The run shows a different war elsewhere, with no clean way to attribute the loss to the tower.

**Phase 600.** The trader still fell to four attackers. The conquest, the attacker and victim outcomes and the entire end save match the parent. There was no cannon delivery to spend. Defending that sole, loss-making city would require earlier economic or supply changes outside this tactic.

## Residents and gold

Each cell gives residents / gold. The historical arm comes from [collapse](collapse.md) and [final](final.md). The parent is the engine at `11daace1`.

| Phase | Seat | Build | 300 min | 400 min | 600 min |
|---|---|---|---|---|---|---|
| 900 | 1 | Historical | 805 / 3756 | 234 / -3928 | 54 / -67711 |
| 900 | 1 | Base | 805 / 3756 | 509 / 2363 | 48 / -2737 |
| 900 | 1 | Party | 809 / 3923 | 788 / 1368 | 1115 / 3815 |
| 900 | 1 | Tower | 674 / 5137 | 548 / -1309 | 995 / 1716 |
| 900 | 1 | Shipped | 805 / 3756 | 824 / 2089 | 1198 / 43763 |
| 900 | 3 | Base | 765 / 17755 | 1024 / 42886 | 1429 / 36618 |
| 900 | 3 | Party | 765 / 17755 | 996 / 30701 | 1171 / 1184 |
| 900 | 3 | Tower | 740 / 4712 | 1025 / 8319 | 1693 / 3922 |
| 900 | 3 | Shipped | 765 / 17755 | 1062 / 31887 | 1800 / 72464 |
| 600 | 7 | Historical | 0 / -265 | 0 / -265 | 0 / -265 |
| 600 | 7 | Base | 0 / -265 | 0 / -265 | 0 / -265 |
| 600 | 7 | Party | 0 / -265 | 0 / -265 | 0 / -265 |
| 600 | 7 | Tower | 0 / -265 | 0 / -265 | 0 / -265 |
| 600 | 7 | Shipped | 0 / -265 | 0 / -265 | 0 / -265 |
| 600 | 0 | Base | 707 / 23557 | 717 / 39433 | 1157 / 29123 |
| 600 | 0 | Party | 707 / 23557 | 717 / 39433 | 1157 / 29123 |
| 600 | 0 | Tower | 707 / 23557 | 717 / 39433 | 1157 / 29123 |
| 600 | 0 | Shipped | 707 / 23557 | 717 / 39433 | 1157 / 29123 |

All five seats at minute 600

| Phase | Historical | Base | Party | Tower | Shipped | Shipped change from parent |
|---|---|---|---|---|---|---|
| 900 | 5600 / 95860 | 5142 / 130088 | 4395 / 64165 | 5091 / 51853 | 6482 / 164743 | +1340 / +34655 |
| 600 | 5320 / 148647 | 3890 / 160794 | 3890 / 160794 | 3890 / 160794 | 3890 / 160794 | +0 / +0 |
| 0 | 6859 / 152439 | 7243 / 196979 | 6670 / 170355 | 7243 / 196979 | 7243 / 196979 | +0 / +0 |
| 300 | 5867 / 209508 | 6398 / 173971 | 6501 / 171768 | 6398 / 173971 | 6398 / 173971 | +0 / +0 |

## Military upkeep by seat

Each cell gives estimated gold spent over 600 minutes / final gold per minute. Integrated ten-minute `track money` rates with the trapezoid rule. Rates include soldiers in training, aboard and in the field, and towers. After elimination, missing rates count as zero where stdout confirms no cities, people, units or castles. In Shipped phase 900 seat 2 last logged 13/min at minute 500, lost its last city at 30443 s and had zero units and castles at 510. The CSV also records sampled peaks and checkpoint rates.

| Phase | Build | 0 | 1 | 2 | 3 | 7 |
|---|---|---|---|---|---|---|---|
| 900 | Base | 13775 / 105 | 35310 / 8 | 31170 / 156 | 83360 / 408 | 54740 / 330 |
| 900 | Party | 65900 / 430 | 74550 / 304 | 13690 / 0 | 102785 / 443 | 43880 / 274 |
| 900 | Tower | 600 / 0 | 50455 / 271 | 48470 / 254 | 88055 / 389 | 45135 / 325 |
| 900 | Shipped | 22560 / 198 | 65890 / 330 | 17410 / 0 | 78610 / 460 | 46785 / 249 |
| 600 | Base | 76920 / 252 | 104200 / 556 | 0 / 0 | 41165 / 229 | 0 / 0 |
| 600 | Party | 76920 / 252 | 104200 / 556 | 0 / 0 | 41165 / 229 | 0 / 0 |
| 600 | Tower | 76920 / 252 | 104200 / 556 | 0 / 0 | 41165 / 229 | 0 / 0 |
| 600 | Shipped | 76920 / 252 | 104200 / 556 | 0 / 0 | 41165 / 229 | 0 / 0 |
| 0 | Base | 99600 / 526 | 39510 / 444 | 41660 / 230 | 37280 / 314 | 55865 / 261 |
| 0 | Party | 99410 / 472 | 39120 / 476 | 40100 / 244 | 39795 / 383 | 55390 / 236 |
| 0 | Tower | 99600 / 526 | 39510 / 444 | 41660 / 230 | 37280 / 314 | 55865 / 261 |
| 0 | Shipped | 99600 / 526 | 39510 / 444 | 41660 / 230 | 37280 / 314 | 55865 / 261 |
| 300 | Base | 64205 / 247 | 43560 / 428 | 68860 / 416 | 48795 / 241 | 48565 / 307 |
| 300 | Party | 64355 / 247 | 42935 / 463 | 69045 / 447 | 49070 / 256 | 48225 / 293 |
| 300 | Tower | 64205 / 247 | 43560 / 428 | 68860 / 416 | 48795 / 241 | 48565 / 307 |
| 300 | Shipped | 64205 / 247 | 43560 / 428 | 68860 / 416 | 48795 / 241 | 48565 / 307 |

## Reproduction

Configure a Release build with Ninja, clang/clang++, warnings as errors and the release zlib as in [final](final.md). Build `o1602-tool` at each commit and freeze the exe before switching. Local frozen directory `C:\tmp\colony-garrison\bin`. Party is `party.exe`, Tower is `tower.exe` and Shipped is `o1602-tool.exe` (also `shipped.exe`) (SHA-256 `ffc5c28b410e3aca6ed7ca270f161653ea1fedb849521131947bb243b731e166`). The parent uses the frozen supply-hold v5 engine, identical through `11daace1`. Its phase 900 log was already available at five-minute intervals. The other three parent replays and all candidates sampled every ten minutes. All four parent end hashes match [supply hold](supply-hold.md). Event lines count stderr from one, including food rows. Original collapse line numbers refer to the historical five-minute logs.

```powershell
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$env:O1602_AI_LOG = '1'
Set-Location C:\tmp\colony-garrison
foreach ($p in 900,600,0,300) {
    $s = "shipped$p"
    Start-Process -Wait -WindowStyle Hidden .\bin\shipped.exe -ArgumentList "bench --players 5 --seed 17 --minutes 600 --period 10 --level 2 --ai open1602 --ai-phase $p --per-player --industrialists 1 --out $s.o1602" -RedirectStandardOutput "$s.out" -RedirectStandardError "$s.err"
    (Get-FileHash "$s.o1602").Hash
}
```

The measurement used native stdout/stderr files and at most two games at once. The probes ran phase 900 to minute 330 on the parent. The second wrote the fields in `probe.txt` directly for each seat 1 recruit visit to 15/0, with normal logging disabled. `near` and `near22` count `soldiers_near` at current home and at 22/0 with range 8 and limit 16. The last two numbers are own strength and the estimated threat of seat 3.

## Checks

Release warnings-as-errors build passed. Full suite on the final rule ran 2196 tests, 8 known local failures (7 data, 1 History Edition), 10 skipped. The arena golden hash passed unchanged. Clang-format 18 passed. Clang-tidy 18 repeated the parent finding in `world.hpp:591` (`set_balance`, exception escape) with no new findings. Both AI guard scripts passed against `origin/main`.
