# Step 7 · Fresh Improved games

Fresh Improved games deal Trader (1), Conqueror (2), Settler (3), Aggressor (4) and
Industrialist (5). Classic deals none. `Rules::started()` selects the pool in the game
and in `bench`. A scenario start clears the earlier rules. The multiplayer host sends
the game before play and clients take its rules. Protocol 43 excludes peers that
would skip ID 5. [RULE key 66](../formats/o1602-save.md) is independent of 64.
Absent keys stay off on reload, even before anyone draws. Only an assigned ID 5
requires AI state 27.

## Matched draws

Two fresh five-seat games, level 2, phase 0, 60 minutes, serial. Both worlds had
23 islands on 559 × 391 tiles. The off arm is `06e4d6a6` with the same AI decisions
and the four-character pool. The on arm is this change. Each dealt exactly one
Industrialist when enabled and none when disabled. Seat 3 drew it at second 512
on seed 17 and seat 0 at second 79 on seed 42. All runs finished without a crash
or stall. Peak memory was 19 MB throughout. Logging and concurrent builds make
these runs unsuitable for timing comparisons.

Cells show **population / gold / cities** at minute 60. Totals sum the competing
seats. Neutral factions occupy the gap before seat 7. The [seat records](../../measurements/industrialist-step7/seats.csv)
include character IDs and draw times.

| Seed | Pool | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 7 | Total |
|---|---|---|---|---|---|---|---|
| 17 | Off | 152 / 1087 / 1 | 136 / 589 / 1 | 119 / 1013 / 1 | 131 / 903 / 1 | 136 / 880 / 1 | 674 / 4472 / 5 |
| 17 | On | 152 / 1087 / 1 | 136 / 589 / 1 | 119 / 1013 / 1 | **131 / 903 / 1** | 136 / 880 / 1 | 674 / 4472 / 5 |
| 42 | Off | 146 / 487 / 2 | 48 / 1022 / 1 | 132 / 618 / 1 | 140 / 434 / 1 | 146 / 936 / 1 | 612 / 3497 / 6 |
| 42 | On | **139 / 299 / 2** | 48 / 928 / 1 | 148 / 1174 / 1 | 164 / 910 / 1 | 142 / 641 / 1 | 641 / 3952 / 6 |

Every seat changed character. Draw times matched by seat. Seed 17 kept identical
end figures despite the new mix. Seed 42 gained 29 residents and 455 gold overall
while its Industrialist seat ended with 7 fewer residents and 188 less gold.
One phase gives mechanism evidence only, with no significance claim.

Build `o1602-tool` in Release at each revision. With the game data configured,
run this PowerShell loop once per build. Read the `character` lines on stderr
and the last five player rows on stdout.

```powershell
$env:O1602_AI_LOG = '1'
foreach ($seed in 17,42) {
    build/werror/bin/o1602-tool.exe bench --players 5 --seed $seed --minutes 60 --period 15 --level 2 --ai open1602 --ai-phase 0 --per-player
}
```

## Release checks still open

The [Final stage](../ai-measurement.md) needs a validated bundle with hashed
mechanism reports, standard games at 600 minutes over at least four phases and
long games at 1,200 minutes over at least eight. Compare the earlier baseline,
shared upgrades with legacy pools, and upgrades with the new pool. Include human
seats for human-facing changes. Check collapse rates, population harm and decision
metrics by set and character under the two-standard-error rule. No set or deciding
metric may regress.
