# Merge of upstream #1282 at `893b18b4` (31 December 2026)

#1282 makes improved computers fight the war on a fixed enemy team to the end. The Industrialist follows it. The
saved AI state, protocol 46 and the rule keys stay as in the [merge before](merge-a9dd.md).

## In a war on an enemy team

- It arms for the towers of a city, calls garrisons of quiet colonies to the attack port and takes the biggest city it
  can first. Without a city, and without the goods or gold for a new one, it scuttles its ships.
- It no longer shells a Kontor with single ships there (the [siege](playbook.md) rule). Upstream puts the big cities
  before the outposts, and those ships are missing from the landing.
- Unarmed ships join a convoy behind an armed one, but not with goods aboard: the Industrialist's
  [cargo stays off attacks](military-behaviour.md).
- An attack still waits while goods its people run out of lack a ship.

## In every war and in peace

- Damaged patrols are called to the yard, the Industrialist's too. Its ships on a mission still fight down to 28 % of
  their hull, and supply ships finish their trip above a quarter.
- A yard that ran out of material repairs again once the Kontor holds 4 t of what it lacks.
- Under a threat upstream's computers keep their army while in debt. Ours shrink an army over budget
  ([debt recovery](debt-recovery.md)). Now a debt up to 2,000 gold, the allowance `short_of_gold` gives a threat,
  leaves the army alone. Between fixed teams there is no allowance, as upstream decided.

A seed 17 game of 60 minutes has the same final state as before the merge. It holds no team war, so it says nothing
about those.
