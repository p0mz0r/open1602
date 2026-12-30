# Plantations follow the need, and spare ones go in lasting losses

30 December 2026, `p0mz0r/grez-capacity` from `82deea27`. This implements the first and fourth fixes for
the game traced in [grez.md](grez.md): Zurich ordered plantations by its land while its store was full, and
24 plantations and 12 workshops, all switched off, then cost 480 gold a minute for hours. The change
applies to the Industrialist only.

**No game has been played with it yet.** The evidence below is synthetic tests. Whether it helps a game is
for the paired comparisons to show.

## One calculation for ordering and removal

All in `engine/sim/src/ai/ai_planner.cpp`, summed over all own cities, in 1/32 t a minute.

- **Need** (`crop_need`): what the people use and will use after their next rise (`planned_use`), what
  standing workshops use of the good as a raw material, and proven sales.
- **Proven sales**: the average of the last two hours by quarters, without the best quarter. One ship that
  empties a store once counts for nothing. The price must also cover the running costs of a plantation and
  its share of a workshop.
- **Capacity** (`crop_capacity`): a producer at work counts with what it makes. One that is switched off,
  or has no room for its goods, counts at full speed, with its workers' way and the island's fertility. One
  that has made nothing yet counts half, because its fields may still be growing.
- **Covered** (`crop_covered`): nobody needs the good, or the own stores hold an hour of the need (stock no
  ship has fetched included), or the capacity meets the need.

## Ordering

- `luxury` skips a crop that is covered. The order's number, which grows with the land, is now only an upper
  limit. This holds for the capital's orders and for `colony_luxury`, which calls it.
- `processing` adds no further workshop for a plantation's good once the workshops and their harvest cover
  the need. A city's first workshop comes as long as anybody needs the good.
- Early alcohol (`gain_crop`), food, tools and the orders for sheep and weaving are unchanged.

## Removal

`shed_crops`, called by `shed_producers`, takes down one building a game minute, and only when all of this
holds:

- The gold, with trade counted, runs out within the hour, and the cities' books show a loss in each half of
  the last half hour, the army's upkeep included.
- The building is switched off.
- What is left still makes a quarter more than the need, counting for each city the lower of its harvest
  and its workshops. Ordering starts again only below the need, so a building is not taken down and then
  asked for again.
- The city keeps two plantations and a workshop, or one plantation for a crop that needs no workshop. Only
  below -10,000 gold and with no need at all does the last chain go.
- The game's refund rule says it pays (`worth_demolishing`). The fields count as part of what building it
  again would cost, and they refund nothing. Below -10,000 gold this check is skipped, as for other
  producers.

The fields stay at first. The city's usual sweep clears those with no plantation of their crop near them.

The older rule of `shed_producers` no longer touches these goods for the Industrialist. It kept all
producers of a ware after a single sale in the last hour, and it could take the workshops while the
plantations stayed.

## Evidence

Five tests named `ai crop capacity: ...` in `tests/unit/test_ai.cpp`, on a capital with a tobacco colony.
All five fail on the old engine and pass on the new one. The settler serves as the control for orders and
for removal.

| Case | Result |
|---|---|
| Capacity covers the use, working or switched off | nothing ordered; the settler still orders |
| Plantations make a third of their full output | one more is ordered |
| An hour's use lies in the colony's store | nothing ordered |
| Steady sales, one bulk sale of the same size, sales below cost | ordered, not ordered, not ordered |
| 16 plantations and 8 workshops off, store full, in debt | one goes a minute, down to 4 and 2 |
| The same, later with gold and an empty store | nothing more goes, nothing is ordered |
| Little or no need | two plantations and a workshop stay |
| Producers at work, or their goods sold steadily | nothing goes |

The existing test of the ore outpost's bill expected a spice plantation that nobody wanted, from a building
that made nothing. Its people now ask for spices and the plantation has a production cycle.

## Limits

- Cotton is ordered by need but never taken down, because the orders for sheep ask for it again. Spare
  sheep and weaving huts also stay.
- Exports hold capacity but hardly add any: sales can only prove what was made and sold.
- Stock and capacity count wherever they are. If ships do not bring the good to the people, the answer is
  freight, and no plantation is added.
- The estimate of a colony before its founding (`colony_buildout`, `colony_commitment`) still assumes the
  full number of plantations, so it rates a colony as dearer than it will be.
- A plantation whose fields never bear counts half for good.
- Computed afresh from the saved ledgers and the city history, so the saved state is unchanged. Each check
  is one pass over the productions of the own islands per crop.
