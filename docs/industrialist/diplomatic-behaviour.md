# Industrialist diplomacy: wars, peace, trade and shared land

28 December 2026, base `abdfbace`, follow-up on `53b1192e`. Intent: [playbook](playbook.md#diplomacy-and-war). Checklist: [behaviour](behaviour.md), row Diplomacy. All choices ask `Engine::industrialist`, so they need Improved computers. The other characters keep their decisions. The save format is unchanged: the memory of an attack is the declaration already kept in the diplomacy events.

## Decisions

| Behaviour | Trigger | Action | Exception |
|---|---|---|---|
| Peaceful start | Always | Starts a war only for a reason (`war_motive`): an attack, a crop it lacks, or land on its capital's full island. The hardest level no longer adds wars without one. | None |
| Allies' wars | An ally asks for help, or fights its enemy | Stays neutral. The request starts no war, and an ally's war is no reason to go on with one. It no longer looks at the treaty between its ally and the target, which a player cannot see. | With a reason of its own the war plan decides as without the request, with the same level, supply, gold and army checks. |
| Attack memory | A settler player declared war on it since its own last war ended | Remembers the declaration (`war_declared_on`), however long the war has been open. For about 43 minutes after it, the attacker is not welcome on shared land, even at peace. | A war the Industrialist began is no attack on it. Pirate wars do not count. |
| Retaliation | That war is still open, the attacker has at least two cities it knows of, and its own strength at least equals the attacker's | Takes the war up on every difficulty level, before any other target. It needs no affordable colony. An island its soldiers freed counts as the war's gain (`freed_islands`, which allows a city above the limit) only if it needs that island: for the deposit its goal looks for, or for a crop whose good it lacks and grows nowhere (`needs_island`). | Its supply, gold and army checks still come first, and half an hour of rest after its last war. The easiest level spares humans, as for every character. |
| Rival preservation | Retaliation, with one known city of the attacker left | Starts no war, or ends the running one and offers peace | It goes on if it needs that city's crop or land. |
| Peace when the objective ends | At each war look (10 minutes), and at once when the target offers peace | Without a reason left it ends the war. It signs any offer while it wages no war on that player, whatever its mood. | Goes on while the crop or land is still needed. |
| No war from mood | A human at peace, mood below -90 or falling by more than 60 | No declaration and no bribe to the pirates | None |
| Trade | Peace with a human that has an inhabited city it knows of | Offers trade whatever the mood or the partner's size, accepts any offer, and never cancels a treaty because of its mood | No new offer for about 16 minutes after the partner cancelled a treaty. A cancellation that came with a declaration of war does not count once peace is signed. |
| Shared land | A partner (alliance, or peace with trade) has or wants a city on its island, and the island has room for another (`room_beside`, 300 free tiles) | The shared mood penalty of 200 and the memory of the founding are left out. Asked, it tolerates the founding. | With less room the shared penalty returns, except for allies. Troops of the partner on the island still count. |
| Needed land | The capital's island has under 300 free tiles, a player it does not treat as a partner holds a city there, and is not stronger | Wars from level 2 on, as for a crop | Never on an ally. |

## Already covered by shared code

- **Trade with computers.** They offer and sign trade as soon as peace is signed, so it reopens by itself.
- **Trading partners.** A signed treaty at mood 0 or above makes a partner, who is not pressed ([slice A3](slice-a.md)). Below that a crop war on a trading partner remains possible: all computers at peace trade, so a complete ban would remove the crop motive.
- **Military execution.** `war_target` only allows attacks. Landings, shelling and defence are unchanged. Defence does not depend on it and also covers an attacker with one city.

## Changed earlier decisions

- [Slice A2](slice-a.md) let the Industrialist fight without a reason on the hardest level. The playbook gives no such exception, so it is gone.
- Slice B2 continued any war declared on it. It now stops at the attacker's last known city.
- Slice B2 also continued a war while an ally fought the target, and the shared code joined allies' wars. The player's answer of 28 December ends both: "stay neutral unless I have my own reason to fight".

## Evidence

Unit tests in `tests/unit/test_ai_landing.cpp`, each with the Settler as control. With the three AI source files from `abdfbace`, 7 of the 44 tests matching `ndustrialist` fail. With the change all 44 pass. The follow-up adds two tests (46 in all); both fail with the AI sources of `53b1192e`.

| Test | Covers |
|---|---|
| `an industrialist arms against a pressed rival only for a reason, on any level` | Peaceful start, crop motive on the hardest level |
| `an industrialist answers a declared war, on any level, but leaves a rival its last city` | Retaliation; no answer to its own war, to an answered one, without gold, or on the easiest level against a human |
| `an industrialist's crop war ends at the look once the rival holds no crop it lacks` | Objective gone, last city, the war it took up goes on |
| `an industrialist lets an attacker off that offers peace, however angry it is` | Peace at once, no new war from the mood that is left |
| `an industrialist declares no war from its mood and keeps its trade` | Mood below -90 with trade signed |
| `an industrialist reopens trade once peace is signed, not after a cancelled treaty` | First offer, after a war, after a cancellation |
| `an ally's war neither starts nor prolongs an industrialist's, only its own reason does` | Asked or already at war, with and without a reason; too small an army; Settler and Conqueror join and go on |
| `an industrialist counts a freed island as its war's gain only when it needs it` | Freed island with and without a lacking crop; Settler and Conqueror |
| `an industrialist shares its island with a trading partner while there is room` | Partner, stranger, former attacker, full island, answer to a founding request |

Build: Release, `O1602_WARNINGS_AS_ERRORS=ON`, LLVM-MinGW clang, 2 jobs. All unit tests: 2,257 run at `53b1192e` and 2,259 with the follow-up, each with 2 failed and 16 skipped. The two failures (`updater: a release package is installed over the copy…` and `history edition: Game.dat and the savegames…`) also fail with the old AI sources. `check_ai_view.py abdfbace` and `check_ai_constants.py` pass.

## Remaining gaps

- No game was run. How often these wars, peaces and trade offers occur, and what they cost in residents or survival, is not measured.
- Not tested by a fixture: an ally on a full island, retaliation against a computer, and the memory of a founding beside a young colony.
- Below its city limit the ordinary colony plan may still choose a freed island, as it may any free one. The retaliation no longer adds a reason or room for it. A save from before this change keeps the freed islands it lists.
- A rival with one known city that keeps raiding meets only the defence.
- The choice between a challenging and a vulnerable rival remains the player's. Among equal reasons the weakest rival is taken.
