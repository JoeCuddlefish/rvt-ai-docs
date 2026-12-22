---
title: "Give each player their own vehicle"
summary: "Spawn a vehicle around a player at the press of a button, limit everyone to one, and delete it safely when its owner dies or leaves."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (Vehicle Parkour)"
permission: "own work"
---

# Give each player their own vehicle

Parkour Infinite's vehicle maps let players create a vehicle wherever they are, by using drop shield. Each player has one at most, so the map doesn't fill up with abandoned ones.

**How it works**

1. Using drop shield deletes the ability, so no shield appears, and removes the player's old vehicle.
2. A new vehicle is placed at the player, and `force_into_vehicle` puts them in the driver's seat.
3. The vehicle stays for as long as its owner is alive, even if they get out. It's deleted when they die.
4. If the owner leaves the game, nobody's `my_ride` points to the vehicle any more. After 5 seconds of that it's deleted too.

**Empty a vehicle before deleting it**

`empty_ride()` detaches everyone who's inside, because players in a vehicle are attached to it. Detaching them puts them back on foot. The check for `no_object` in `remove_ride()` matters: without it, a player with no vehicle would match everyone who's on foot, and detach them from anything a script has attached them to.

**How to use it**

Create a Forge label called `ride`. The script puts it on the vehicles it makes, so it can find them again.

Players need a drop shield to press. See [Give players an armor ability](give-armor-ability.md) to hand them out again after each use. To use something else as the button, call `give_ride()` from your own code inside a `for each player` loop.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- `force_into_vehicle` doesn't work if the vehicle is upside down.
- Leave room for large vehicles. The game places them as close to the player as it can.
- Invincible vehicles also survive kill boundaries. Remove that line if the map relies on them, or see [Invincible players that kill zones still kill](kill-zones-only.md).
- `place_at_me` can also choose a version of the vehicle, such as `troop` for a warthog with seats in the back, in place of the last `none`.

## Code

```megalo
alias my_ride = allocate player.object -- this player's vehicle
alias ride = allocate global.object
alias seat = allocate global.object
alias unowned = allocate object.timer  -- seconds until a vehicle without an owner is deleted
declare object.unowned = 5

-- Lets everyone out of ride. Do this before deleting it.
function empty_ride()
   for each player do
      seat = current_player.get_vehicle()
      if seat == ride then
         current_player.biped.detach()
      end
   end
end

-- Deletes current_player's vehicle.
function remove_ride()
   ride = current_player.my_ride
   if ride != no_object then
      empty_ride()
      ride.delete()
   end
end

function give_ride()
   remove_ride()
   current_player.my_ride = current_player.biped.place_at_me(mongoose, "ride", never_garbage_collect, 0, 0, 0, none)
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
end

-- Delete vehicles whose owner has left the game
for each object with label "ride" do
   current_object.unowned.set_rate(-100%)
   for each player do
      if current_object == current_player.my_ride then
         current_object.unowned.reset()
      end
   end
   if current_object.unowned.is_zero() then
      ride = current_object
      empty_ride()
      ride.delete()
   end
end
```
