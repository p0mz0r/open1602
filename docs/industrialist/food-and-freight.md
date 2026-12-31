# Counting freight

Deduct booked pickups from available stock and count cargo already on its way to a town before assigning another ship. Estimate the journey from the ship's actual position, including detours. Run `o1602_tests "freight benchmark"` with `O1602_AI_LOG=1` to compare orders with deliveries.

In the fixture a direct voyage delivered 24 tonnes in 41.70 seconds. A staffed relay needed 64.05 seconds and another ship. The Industrialist uses a relay when a ship has already diverted to safety and a stronger ship can finish an urgent delivery.
