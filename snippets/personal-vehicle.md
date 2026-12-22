---
title: "Give each player their own vehicle"
summary: "Spawn a vehicle around a player at the press of a button, limit everyone to one, and delete it safely when it's abandoned."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (Vehicle Parkour)"
permission: "own work"
---

# Give each player their own vehicle

Parkour Infinite's vehicle maps let players create a vehicle wherever they are, by using drop shield. Each player has one at most, so the map doesn't fill up with abandoned ones.

**How it works**

1. Using drop shield deletes the ability, so no shield appears, and removes the player's old vehicle.
2. A new vehicle is placed at the player, and `force_into_vehicle` puts them in the driver's seat.
3. When nobody has been in it for 5 seconds, it's deleted. It's also deleted when its owner dies.

**Empty a vehicle before deleting it**

`remove_ride()` first detaches everyone who's inside, because players in a vehicle are attached to it. Detaching them puts them back on foot. The check for `no_object` matters: without it, a player with no vehicle would match everyone who's on foot.

**How to use it**

Players need a drop shield to press. See [Give players an armor ability](give-armor-ability.md) to hand them out again after each use. To use something else as the button, call `give_ride()` from your own code inside a `for each player` loop.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked but hasn't been tested in game.
- `force_into_vehicle` doesn't work if the vehicle is upside down.
- Leave room for large vehicles. The game places them as close to the player as it can.
- Invincible vehicles also survive kill boundaries. Remove that line if the map relies on them, or see [Invincible players that kill zones still kill](kill-zones-only.md).
- `place_at_me` can also choose a version of the vehicle, such as `troop` for a warthog with seats in the back, in place of the last `none`.

## Code

```megalo
alias my_ride = allocate player.object -- this player's vehicle
alias ride = allocate global.object
alias seat = allocate global.object
alias occupied = allocate global.number
declare object.timer[0] = 5            -- seconds a vehicle can be empty

-- Deletes current_player's vehicle, letting everyone out first.
function remove_ride()
   ride = current_player.my_ride
   if ride != no_object then
      for each player do
         seat = current_player.get_vehicle()
         if seat == ride then
            current_player.biped.detach()
         end
      end
      ride.delete()
   end
end

function give_ride()
   remove_ride()
   current_player.my_ride = current_player.biped.place_at_me(mongoose, none, never_garbage_collect, 0, 0, 0, none)
   current_player.force_into_vehicle(current_player.my_ride)
   current_player.my_ride.set_invincibility(1)
end

for each player do
   alias ability = allocate temporary object

   -- Drop shield creates a vehicle
   ability = current_player.get_armor_ability()
   seat = current_player.get_vehicle()
   if ability.is_of_type(drop_shield) and ability.is_in_use() and seat == no_object then
      ability.delete()
      give_ride()
   end

   if current_player.biped == no_object then
      remove_ride()
   end

   -- Delete it once it has been empty for a while
   ride = current_player.my_ride
   if ride != no_object then
      occupied = 0
      for each player do
         seat = current_player.get_vehicle()
         if seat == ride then
            occupied = 1
         end
      end
      ride.timer[0].set_rate(-100%)
      if occupied == 1 then
         ride.timer[0].reset()
      end
      if occupied == 0 and ride.timer[0].is_zero() then
         remove_ride()
      end
   end
end
```
