# Why Grez stopped at 40 houses

The 30 December Gigantes game, player 11 (Magenta). The source checkout for the running build was at `ceddda39`. The same decision rules are present at `08f81e9f`. This is a diagnosis of one game. No live orders were issued.

## What stopped growth

Grez entered the merchant planning stage at minute 84. This is a list of orders, independent of how many merchants actually live there. Its ordinary order in `kMerchantsOrder` in `computer_orders.cpp` asks for 40 houses.

- In all 38 five-minute snapshots from minute 95 through 280, taxes fell short of building and military costs. In 37 of 38, Grez passed `supplies_growth`. None recorded a failed house search in the house slot's attempts counter.
- In `ai_planner.cpp`, both the larger order in `first_need` and extra housing in `develop_district` require `district_growth_allowed`. That check rejects negative `net_income` across the empire, excluding trade. Later, `need_houses` also requires more than 250 gold. At minute 95 Magenta still had 58,027 gold, so the cash minimum cannot explain the initial stall.
- A private replay from minute 105 reached the housing decision at 6,454 seconds with 40 houses, a land-scaled target of 320, supplies sufficient, 40,127 gold and recurring income of −846. Scaling was denied. The 320 is a target, not a count of verified sites.

## Why costs kept rising

The crop planner accepts a different test. With weak income but at least 7,000 gold, `luxury_budget` allows a chain whose upkeep is less than one hundredth of cash. `colony_luxury` scales its order with land. In `luxury`, a forecast shortage can raise that order, but zero shortage does not cancel it. The stock guard checks the capital against half its capacity.

At 6,300 seconds the replay showed Zurich requesting more tobacco plantations with 13 already built, a target of 22, no forecast shortage, a budget of 453 and a recurring deficit of 881. Grez held about 20 t of tobacco goods, below the 72.5 t cutoff. Zurich itself held 52 t. This replay explains the decision but diverged from live play by minute 110 (32,546 gold versus 32,332). The table uses recorded saves only.

| Minute | Grez plantations | Zurich plantations | Combined tobacco workshops | Gold | Taxes less building and military costs per minute |
|---:|---:|---:|---:|---:|---:|
| 95 | 1 | 9 | 6 | 58,027 | −725 |
| 105 | 1 | 13 | 8 | 45,331 | −881 |
| 125 | 8 | 16 | 12 | 3,987 | −1,574 |
| 130 | 8 | 16 | 12 | −320 | −1,528 |
| 280 | 8 | 16 | 12 | −3,088 | −268 |

At minute 280 Zurich still held 145 t of tobacco goods, its full capacity. All 24 plantations and 12 workshops were off. Their combined idle cost alone was 480 per minute (24 × 15 plus 12 × 10). At full operation the same buildings cost 1,080. Grez collected 1,279 in taxes and spent 999 on buildings. Zurich spent 495 and collected no taxes. Military upkeep was 53. Grez alone therefore had a surplus before supporting the colony.

## Second purchase, minutes 255 to 280

The last 25 closed minutes of each city's history and goods ledger in the 280-minute save give the following estimate. Align samples by age because Zurich's history starts later. Sum actual Kontor sale and purchase values across wares. The status panel smooths trade over time.

| Gold | Grez | Zurich | Total |
|---|---:|---:|---:|
| Sampled taxes | 31,891 | 0 | 31,891 |
| Sampled building costs | 28,185 | 14,600 | 42,785 |
| Recorded sales | 11,268 | 300 | 11,568 |
| Recorded purchases | 0 | 0 | 0 |

Sales included 6,208 outside the free trader, consistent with the player's purchase. These ledger totals do not identify the individual buyer. Estimated military upkeep was 25 × 53. Estimated change was −651 gold. Cash went from −2,605 to −3,088, a change of −483. The 168 difference remains unallocated. Minute samples do not capture every switch, order, rounding or partial minute.

The five-minute snapshots missed brief restarts. Grez's building costs reached 1,579 per minute in the first four closed minutes after minute 255, then fell to 989. Its costs reached 1,579 again at minutes 264 and 271. These samples do not identify every active building between saves.

## What to test next

Start before the first expansion in Zurich, while the treasury is healthy. Test limiting further crop chains when existing output covers consumption and proven sales, including idle upkeep and stranded colony stock. Independently test a small affordable housing order in a supplied capital where added taxes can cover the investment. Preserve emergency food, domestic tools and real export demand. Compare each change against the same starting state before combining them. No benefit from either change has yet been measured.
