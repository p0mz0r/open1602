# Playing the bench maps yourself

Prepared 26 December 2026, not played yet. The [interview](playbook.md) and the three late saves show the player's goal
and finished cities, not the way there. Two early games on bench maps would show it on the same land the Industrialist gets.

**Play.** `powershell -ExecutionPolicy Bypass -File measurements\bench\play.ps1 -Seed 17` (or `19`); add `-Resume` to go on
from the newest kept save. Two to three hours of game time are enough, at any speed. Play as usual and note the why of big
decisions (gold low, stopped bricks because ...).

**What it does.** The person has seat 2 (yellow), the Industrialist's seat in the bench games of both seeds: one ship,
10,000 gold, level 2, four Improved computers. One minute of the game is already over. The script copies every autosave to
`C:\tmp\play-starts\seed<N>\` and puts the player's own `lastgame.o1602` back at the end. The autosave interval is the
game's setting (5 minutes on this machine). The person must quit the game normally for the last copy.

**Making the starts again.** Build the game (`-DO1602_BUILD_GAME=ON`, into `build/game`) and run
`o1602-tool bench --players 5 --seed 17 --minutes 1 --period 1 --level 2 --ai open1602 --ai-phase 0 --industrialists 1 --human-seat 2 --out C:\tmp\play-starts\seed17-start.o1602`.
Do not pipe its output into `Select-Object -First`: that ends the tool before it saves.

**Limits.** The other computers' characters can differ from the bench games, and one of them may be an Industrialist too.
Two games are examples, not proof: take rules and thresholds from them and test those on the four seeds.

**Checked.** The seed 17 start loads and shows the ship and the gold; a changed `lastgame.o1602` was copied and the old one
came back unchanged. `-Resume` loaded the newest
of two kept saves. A real autosave during play was not tried.
