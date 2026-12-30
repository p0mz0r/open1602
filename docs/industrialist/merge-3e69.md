# Merge of `origin/main` at `3e691eed` (2026-12-30)

The merge joins `505809b4` (the Industrialist with selling trips, earned income, shared giants and the cheaper carts and
mine roads of #1259) with `3e691eed` (0.9.8 and later: convoys, truces and trust, crops read from the building table,
shared giants #1255, multiplayer fingerprint). It adds no gameplay. **Balance is not measured**: results from before this
merge must not be compared with games played after it.

## Numbers

Upstream's numbers keep upstream's meaning. The Industrialist's moved.

| What | Upstream | Industrialist, before | Industrialist, now |
|---|---|---|---|
| Network protocol | 44, with `simulation_build()` | 43 | 45, with `simulation_build()` |
| `RULE` key | 66 `stricken_stay`, 67 no computer wars, 68 `warship_troops` | 66 | 69 `industrialists` |
| `AIST` version | 26 `asks_made` | 26 fleet defense, 27 Industrialist, 28 timber outpost | 29, 30, 31 |
| Ship mission | 15 takeover | 15 fleet defense | 16 `kMissionDefend` |

A state is written in the lowest version that holds what it has, so a game without an Industrialist keeps upstream's
versions. `AIST` 27 and 28 are never written again.

## Saves of unreleased Industrialist builds

Saves of 0.9.8 and of `main` load as before. Saves of this branch from before the merge are ambiguous:

| Save | What happens now |
|---|---|
| `RULE` key 66 set | Read as `stricken_stay`: burning and plague-struck buildings cannot be demolished. The Industrialist pool is off. Cannot be told apart. |
| `AIST` 27 or 28 (any game with an Industrialist) | The game loads. The computers' plans and characters are dropped, and they look at the world anew. With the pool off, no seat draws the Industrialist again; `o1602-tool aggressor --character 5` assigns it. |
| `AIST` 26 with a ship on fleet defense, no Industrialist | Same version number as upstream's, another layout: it has no `asks_made`, and mission 15 means takeover. It may be refused as damaged or be misread. Cannot be told apart. |
| `RULE` key 65 of the oldest trials | Read as the towers rule. |

Do not carry on such games with this build. No conversion was written: the builds were never released.

## Decisions where both sides changed the same thing

- **Landings.** Upstream's convoys (#1224) replace the Industrialist's own. Its choices from the [playbook](playbook.md)
  stay on top: a late ship joins those already under way at once, soldiers ashore get what is there, and a ship that is
  held or in repair does not count. The other improved computers now size their landings too, so five expectations for
  the settler in the Industrialist's tests changed.
- **War for land beside the capital.** Upstream starts a war only with a city in reach of its landing ships (#1224). That
  would have stopped the Industrialist's war on its own full island, where soldiers walk. A city on an island where it has
  soldiers now counts as in reach for it.
- **Crops.** Upstream's table (#1205) replaces the branch's fixed list of crop and good.
- **Running costs.** Upstream's `flows().costs` replaces the branch's own cache.
- **Colony goods.** Upstream ended the gift of a colony's load; the timber outpost and small colonies follow it.
- **Stonemason's road.** Upstream's fix (#1247) replaces the branch's version for the Industrialist alone.
- **Alliances.** An alliance without trust ends (#1124, #1126), for the Industrialist too.

## Checks

| Check | Result |
|---|---|
| Build with `-Werror` (llvm-mingw) | clean |
| All tests, with the original data | 2,583 run, 8 fail, 10 skipped. The same 8 fail in a build of the shared-giants branch, which has no Industrialist: seven on original data, one on the History Edition. The cause was not looked into |
| AI tests | none fail |
| `check_ai_constants.py 3e691eed`, `check_ai_view.py 3e691eed`, `check_public.py` | clean, after new entries in both allowlists |
| clang-format 18 on `engine`, `tools`, `tests` | clean |
| One game, seed 17, five computers, level 2 | 480 minutes, one of each character. Saved at minute 420 and loaded: both games stay the same for 60 minutes |

The view checker's new entries list the computers' reads of their own treaties, in six files. The check already failed on
them before this merge.

New tests: each state version with what it holds, versions 27 and 28 skipped, each rule key alone, and a game with an
Industrialist and 0.9.8's settings in step on two computers and on one that joins later.

The arena's golden hashes are new. Both sides changed all improved computers, so neither side's old value can hold. They
were computed on Windows only.

## Gaps and risks

- No paired games: the convoys, truces and the end of gift goods may change how often an Industrialist collapses. Run the
  80 games before comparing with older results.
- Not built with GCC, MSVC or on another platform; clang-tidy not run. The golden hashes need CI on the other platforms.
- No game over a real network. Lockstep is covered by the test above and the network unit tests.

## Fixed after the merge: recalls when peace is signed

Signing peace with a player recalled every ship with mission 7 or higher whose parameter ended in that player's number.
The parameter is a player only for missions 7 to 9. For a scout (10), a fetch (12) and fleet defense (16) it is an island,
so peace with player 0 called back the ships at island 0. For a breach (11) it is a city, so a breach against that player
went on and one against another could end. The fault is older than the merge and concerns all improved computers.

Each parameter is now read as what it is, as the end of a war (`end_war`) already did. Attacks on the player, breaches
included, come home. A test covers every mission; five of its 16 cases failed before.
