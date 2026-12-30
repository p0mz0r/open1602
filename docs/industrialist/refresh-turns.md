# Every town gets its refresh

30 December 2026, `p0mz0r/turquoise-trace` from `774e9c73`. All improved computers; the original's computers and the pirates are unchanged. Found in the user's Gigantes game (player 9, Turquoise). It makes the planner fair to its towns. No economic benefit has been measured.

## Cause

`refresh_city` sets a town's prices, taxes, producers and material lock, and is the only caller of `production_switches`. The towns of a computer share one clock (`AiPlayer::refresh_ms`): the town being visited when 5.1 seconds have passed takes the refresh.

While nothing changes, each visit takes the same steps. If a whole number of rotations fits the interval, the refresh is due at the same town every time and the others get none. In an offline replay of that game from minute 155, one town took all 45 refreshes of minutes 160 to 163. Another waited 5.49 minutes, although it was visited all the time. Rules that act at a refresh, such as [restarting idle producers](producer-restarts.md), do nothing for a town that waits.

## Rule

Each town takes one refresh a round (`Engine::refresh_turn`):

- A town that had its refresh leaves the next one to a town that still waits, and goes on with its stage meanwhile.
- When no town waits any more, the round ends and the next refresh goes to whichever town is visited.
- Only towns the computer still owns and is not giving up count as waiting, so a lost or abandoned town cannot hold up a round. A new town joins at its first visit.
- The hourly new start begins a new round.

The shared clock stays, so there are never more refreshes than before. A computer with one town behaves as before.

## Saves

`CityPlan::refreshed` is saved in `AIST` version 33, written only while a round is under way. Most saves of games in which an improved computer has several towns will need it. An older build that does not know the version skips the computers' plans, as with every newer version. Older saves load and begin a new round. The mark is a field of its own because the free bits of `CityPlan::flags` belong to the public buildings of packages.

## Evidence

| Check | Before | Now |
|---|---|---|
| Three synthetic towns, 20 minutes, refreshes per town | 226 / 0 / 0 | 73 / 73 / 73 |
| Replay of the Gigantes game, minutes 155 to 185, refreshes per town | 69 / 170 / 94 | 101 / 101 / 101 |
| Replay, longest wait of each town in minutes | 5.49 / 1.62 / 4.15 | 1.05 / 0.95 / 1.29 |
| Replay, mean time between refreshes | 5.4 s | 5.9 s |

- The five tests named `ai refresh:` in `tests/unit/test_ai.cpp` cover the timing, the original's computers, a single town, towns lost, destroyed or given up during a round, new towns, the hourly new start, and a save in the middle of a round.
- The replay ran this function in a private copy of the build that recorded the game (`ceddda39`), because this branch cannot read that build's computer plans ([merge notes](merge-3e69.md)).

## Open

- No paired games have been played with it.
- The refreshes come slightly less often, because a due refresh can wait for the next town's visit.
- `shed_crops` acts only at the first refresh of a game minute. If a round's length divides a minute evenly, the same town could take that one each time. This was possible before too and was not seen.
