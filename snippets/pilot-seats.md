---
title: "Put players in pelican and phantom pilot seats"
summary: "How to get a player into a pilot or nose gun seat that force_into_vehicle won't fill, with the seat positions."
author: "Cantaloupe0"
source: "Discord, flyable pelican and phantom mod v15 and v20"
permission: "technique only"
---

# Put players in pelican and phantom pilot seats

`force_into_vehicle` uses any free seat and can't be told to use the pilot's. This method picks the seat by position instead: hold the player at the seat, then make the vehicle recheck who is in it.

This page describes the steps only. For a complete working script, see Cantaloupe0's mod on their MCC file share or in the Halo modding Discord.

**Steps, all in one tick**

1. Save the player's current biped.
2. Spawn a mongoose at the target vehicle, using `absolute_orientation`. This makes the player's camera end up facing the vehicle's front. Attach the mongoose to the player's biped.
3. Force the player into the mongoose, then detach the mongoose.
4. Attach the player's biped to the target vehicle at the seat's position (see the table), with a `relative` offset.
5. Spawn a temporary spartan at the target vehicle and attach the mongoose to it.
6. Give the player control of the spartan with `set_biped`, and force them into the mongoose again.
7. Attach the spartan to the target vehicle at 0, 0, 0, detach it, then delete it. This is what updates the seats.
8. Give the player their saved biped back with `set_biped`.

**Seat positions**

| Seat | Attach to | Offset (x, y, z) |
|---|---|---|
| Phantom pilot | the phantom | 29, 0, 14 |
| Pelican pilot | the pelican | 44, 0, 5 |
| Nose or chin gunner | the turret object | 0, 0, 0 |

**Finding the nose or chin turret**

The turret is a separate object attached to the vehicle. Loop over every object and look for one whose `get_distance_to` the vehicle is 0, whose health is above 1, and which isn't the vehicle itself, a plasma cannon, a spartan or an elite. Do this once and store it.

**Notes**

- Each tick, clear your stored pilot if their `get_vehicle()` returns `no_object`.
- If the turret has been destroyed, don't offer the gunner seat.
- Players can still climb into the pelican's nose gun by hand. The mod stops this by applying traits that block vehicle use to anyone near the seat.
- See [Use a weapon pickup as a button](pickup-prompt.md) for how players ask to get in.
