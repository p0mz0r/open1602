# No distant food trip for a home city that feeds itself

30 December 2026, on `85bdfdee`. In the player's Gigantes game, Magenta's capital Grez sent its only ship for 21 t of food at minute 27, while timber was the scarce good. The ship was away for 42 minutes and came back empty.

## Cause

A replay of the player's recording (`ceddda39`, from minute 25) repeats the original: same ship, same port, same position at minute 30. The decision at second 1,621:

| | |
|---|---:|
| Food in store | 37.2 t |
| Made / eaten a minute | 2.75 / 1.19 t |
| Way to the source, one leg | 1,429 s |
| Food wanted | **80 t** |
| Timber in store / wanted | 31 / 22 t |

`home_supply_route` wants more of a ware the further its source is (`supply_buffer`, 20 t become up to 80 t). Other own cities get only what runs out there. The home city skips that test, so distance alone made a city with a food surplus look short.

- **Need is the cause.** The city lacked nothing.
- **Trip time makes it worse**, since it sets the amount wanted.
- **Stock at the source explains the empty return, not the departure.** The port had 27 t to spare at departure and no longer offered food when the ship arrived at minute 48.
- **Priority between wares was not at fault here.** Timber was above its own target at that moment. It fell to 5 t three minutes later, with the ship gone.

Turquoise did the same at second 1,334: 46.5 t in store, 2.97 made, 0.75 eaten, 80 t wanted. It sailed 36 minutes for 3 t, all its Kontor had room for.

## Change

The home city's runs leave food out while all of these hold:

- the computer is an Industrialist,
- the source is more than ten minutes away there and back (`kHomeFirstMinutes`),
- the store holds what the city wants without the way added (10 to 40 t by stage) and ten minutes of use,
- `run_urgency` finds no need: the farms make a quarter more than is eaten, and no rise waits for food.

**Why ten minutes.** The computer already treats a ware that lasts less than ten minutes as urgent, and `supply_buffer` doubles the wanted stock at that round trip. A ship back within ten minutes is in time for whatever becomes urgent while it is away. A longer trip is not.

Everything else goes as before: shorter runs, real shortages at any distance, food for other cities, and other wares. The four other improved characters keep the old rule, although they share the defect. The original's computers ignore distance and are unaffected. No new save fields.

### The first version was too wide

`d4a199b6` had no limit on the way and did not ask for the usual stock. It also cancelled a run in seed 18 that brought 10 t in 6 minutes:

| | Grez, minute 27 | Turquoise, minute 22 | Seed 18, minute 35 |
|---|---:|---:|---:|
| In store | 37.2 t | 46.5 t | 32.3 t |
| Wanted without the way | 20 t | 20 t | 20 t |
| Wanted with it | 80 t | 80 t | 34.4 t |
| There and back | 47.6 min | 36.5 min | 7.2 min |
| Now | no run | no run | **runs** |

The run in seed 18 was ordered because of the distance too: without it 20 t would have been enough, and the farms made twice what was eaten. The stock alone therefore does not tell the cases apart. The length of the absence does. The run is kept because it is short and cheap, not because the city needed it.

## Tests

`ai: an Industrialist's ship leaves the timber for no distant food while its home city makes its own`.

| Version | Failing checks |
|---|---|
| Before the change | the four for the needless trip |
| First version | the short run, and a store below the usual 10 t |
| Now | none |

Controls that still fetch food: an empty store near and far, less than ten minutes in store, no farms, farms that make under a quarter more than is eaten, the four other characters, the original's computers.

LLVM-MinGW clang, Release, warnings as errors. All 307 AI tests pass, as do `check_ai_view.py origin/main` and `check_ai_constants.py origin/main`. Full suite: 2,610 run, 7 failed. The same seven `data:` tests fail without the change.

## Replays of the player's game

`ceddda39` with the change backported, each to minute 100. "Magenta only" and "Turquoise only" apply it to one of them. The first version and the present one give the same game from both starts: gold, stores and ships of both computers match every minute. The two single-player rows were played with the first version only.

| Start | Change | First needless trip, Magenta / Turquoise | Timber shipped to Grez | Grez, first ore mine | First own tools, Magenta / Turquoise |
|---|---|---|---:|---:|---|
| 20 | none | 27 / 22 | 94 t | 39 | 45 / none |
| 20 | both | gone / gone | 126 t | 43 | 63 / 67 |
| 20 | Magenta only | gone / 22 | 200 t | 39 | 45 / none |
| 20 | Turquoise only | 27 / gone | 160 t | 44 | 57 / 99 |
| 25 | none | 27 / before the start | 205 t | 43 | 50 / 80 |
| 25 | both | gone / before the start | 313 t | 43 | 68 / none |
| 25 | Magenta only | gone / before the start | 244 t | 43 | 68 / 99 |

First ore mine: the first one Magenta places, which may be in its outpost.

- **The needless trip is gone, and more timber arrives by ship.** From minute 25 the freed ship brought 23 t by minute 48 and 50 t by minute 66.
- **Food stays safe.** The lowest stock in Grez is 25.2 t in every replay.
- **Earlier mines or tools are not shown.** With the change Magenta's first tools come at the same time or up to 18 minutes later. The spread is as large by chance: changing Turquoise alone moves Magenta's by 12 minutes. The first smelter and toolsmith stood at the same second with and without the change (start 25). What differed was ore bought from the free trader and the order of later buildings.
- The first freed run went to another player's Kontor for timber, 22 minutes, because the outpost keeps 30 t and had less than a full run to spare.

## Paired games

Seeds 3, 17, 18 and 19, phase 0, level 2, five players, 240 minutes, same Industrialist seat in all versions. The runner accepts only these four.

**All four games now end in the same save as before the change.** Nothing in them is affected, so they show no harm and no benefit.

| Seed | First own tools, by | Tools made / bought | Residents 120 | Residents 240 | Food shortages | Collapses |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 90 | 250 / 149 | 177 | 532 | 0 | 0 |
| 17 | 120 | 219 / 196 | 192 | 613 | 0 | 0 |
| 18 | 70 | 400 / 153 | 293 | 755 | 0 | 0 |
| 19 | 90 | 353 / 159 | 184 | 760 | 0 | 0 |
| 18, first version | 90 | 273 / 176 | 316 | 715 | 0 | 0 |

Tools are read in ten-minute windows. A shortage is a window in which people got less food than they asked for. A collapse is a loss of over 40 % of residents in ten minutes.

## Limits

- The bench worlds are small and hold no case of the defect in these four games. The evidence for the benefit is one map, the player's.
- Later long food trips remain, where farms make less than a quarter more than is eaten. In the replay one starts at minute 59 with 2,273 s to sail. That margin is a shared rule with its own reason (a colony that made 220 against 207 ran dry).
- `supply_ships_wanted` still counts a distant food run for such a home city. Fleet targets are other work.
- The distance rule for other wares was not examined.
- Freed from food, Magenta's ship sails 3,014 s for 14 t of timber at minute 29 (start 20). That trip answers a real shortage, but it is as long as the one removed.
