# Own goods before the free trader

In the Offenpach fixture the capital consumes seven tonnes of tobacco goods and eight of alcohol per minute, with 199 tonnes of each at a colony and one idle ship. A capital may bid for more than its ships try to keep in stock. This can spend gold on goods a colony has already made.

A bid for alcohol, tobacco goods, spices, cocoa or clothes is left out while own freight covers the town (`Engine::own_freight_covers`). The check sits in `want`, which every buying rule of `buy_settings` goes through: the goods the residents lack, the goods for 170 settlers and for the higher classes, and the goods that hold a rise. Both of these must hold:

- **Enough goods.** Count current stock and timely deliveries of at least 10 t each. If they fall short of the bid target, a colony must have enough to cover the balance after its own reserve and other ships' bookings.
- **Enough time.** If another trip is needed, both ports must be safe and the town's stock plus timely deliveries must last until the ship returns. A ship bringing part of the order can fetch the rest after unloading. Its estimate includes both the time to unload and the next round trip. A ship busy elsewhere counts only while current stock meets the usual delivery target.

Ships under repair never count. When the player has a yard, the check requires at least 75% hull health for a new trip. A ship already en route can still finish its delivery at 25% hull health or above. Without a yard, damage alone does not disqualify a ship.

The bid stays open or opens again when:

- the stock would run out before the ship arrives;
- no ship can go, or a port is unsafe;
- the colony is at its reserve, or has less to spare than the bid asks for;
- no run would be sent for the good;
- own runs stop below five minutes of the next rise's use, which the rise asks for (`ascent_ready`);
- the stock stayed below what the runs fill up to for a quarter of an hour, so a town never waits longer than that for a ship that does not come.

Tools, building materials, food, cloth, ore and jewellery are bid for as before, and so is everything for the other characters.
