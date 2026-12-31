# Using spare iron

One smith can leave much of a smelter’s output unused while the town still buys tools. Reserve ten tonnes of wood for a church and a house (seven plus three) before burning the last wood in the smelter.

| Behaviour | Trigger | Exceptions |
|---|---|---|
| Another toolmaker (`smith_for_iron`, `iron_waits`) | The present ones made at least three quarters of their output over the last 15 minutes, and the iron that came in plus an eighth of the stock covers one more | No site, a full tool store, no gold or tools for the building |
| Toolmakers keep running near and in debt (`tools_pay`) | The computer may sell tools | Before that they stop at the old limit |
| Near debt the city sells tools down to its own need | As above | |
