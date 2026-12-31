# Character identity and growth

Character 5 follows Aggressor 4. Use `character::decides_as` for decisions shared with the Settler. Test the actual character for Industrialist rules and persistent state. Aggressor state belongs only to character 4.

## Growth scope

The Settler can grow every eligible town. The Industrialist concentrates housing in one capital. `growth_capital` scores inhabited towns by surveyed land plus four tiles per existing house. Stable map IDs break near ties within one district.

A second town can grow after repeated site failures in the capital if it has independent supplies and spare transport and the capital remains supplied. A lack of money alone cannot trigger that fallback. Keep this distinction when changing the site search, frontier markets or land-scaled orders.
