# Every town gets its refresh

A busy town could take the shared clock over and over while others kept stale prices, taxes and production settings. This rule applies to every Improved computer.

Each town takes one refresh a round (`Engine::refresh_turn`):

- A town that had its refresh leaves the next one to a town that still waits, and goes on with its stage meanwhile.
- When no town waits any more, the round ends and the next refresh goes to whichever town is visited.
- Only towns the computer still owns and is not giving up count as waiting, so a lost or abandoned town cannot hold up a round. A new town joins at its first visit.
- The hourly new start begins a new round.

The shared clock stays, so there are never more refreshes than before. A computer with one town behaves as before.
