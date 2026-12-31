# Merge of `origin/main` at `a9ddef4d` (2026-12-31)

The merge brings the Industrialist at `c1b3bd3e` up to 0.9.9 and the changes since. The
[paired games](town-plan.md#blocks-begun-come-first-31-december) predate this merge. Its effect on growth is unknown.

- **Mountains.** Improved computers, the Industrialist included, look for fields by distance on foot and cross
  ranges with markets (#1275). When houses or workshops find no site, the Industrialist tries the crossing before
  its usual expansion. Crossing markets leave the service plots and begun blocks alone.
- **Giant islands.** Computers can draw the same giant as their first island. Ships buy from a partner on the
  same island when no trade cart gets through. The cart search walks from both ends. The mine search skips
  mountains whose slopes the city cannot claim, using upstream's cache.
- **Teams.** A fixed enemy team is reason enough for the Industrialist to fight, down to the last outpost.
  Outside team wars it keeps its own reasons for war.

## Numbers and older games

Protocol 46 keeps the two simulations using 45 out of this one's games. The Industrialist still uses rule 69
and fleet defense still has mission 16. Upstream ends at rule 68 and mission 15.

`AIST` 35 adds the waiting crossing flag after each town's plots. Without a waiting crossing the game still writes
the lowest version that holds its plans. Versions 29 to 34 have no crossing flag. Upstream's 27 has it and loads.
Trial 28 is skipped as before.

Trial 27 lacks both the crossing flag and the asks made to allies, and always holds an Industrialist, which
upstream's 27 does not know. The reader tries upstream's layout; when that fails the game still opens and the
computers look at the world anew, as [before](merge-3e69.md#saves-of-unreleased-industrialist-builds). There is no
conversion: to play such a game on with its computers' plans, keep the old build.

A seed 17 game saved at minute 35 and ran in step with its copy for five more minutes.
