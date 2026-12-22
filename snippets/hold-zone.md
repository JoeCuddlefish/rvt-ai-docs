---
title: "Stand in a zone for a few seconds"
summary: "Make players stay in a zone before something happens, with a progress bar that each player sees only for themselves."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (Start Zone)"
permission: "own work"
---

# Stand in a zone for a few seconds

A progress bar shows an object's timer. If that timer is on the zone, everyone in it shares one bar, which suits a hill or a territory. When each player should have their own, as in Parkour Infinite's "stay in zone for 5 seconds to start or reset", the timer has to be on an object that belongs to the player.

**How it works**

1. Each player has a hill marker, `bar`, that follows them. It has its own timer.
2. While the player is in a zone, the timer counts down and the bar is shown to that player only, using `mod_player`.
3. When they leave, the timer is reset and the bar is hidden.
4. When the timer reaches zero, your action runs once. They have to leave the zone before they can do it again.

**How to use it**

1. Create a Forge label called `hold_zone`, and give it to objects with a shape.
2. Put your action where the code says so. The example gives a point.
3. To change how long it takes, change the number in `declare object.timer[0]`.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- A variable can only be two levels deep, so `current_player.bar.timer[0]` isn't allowed. That's why the marker is copied to `my_bar` first.
- The marker is given a small shape because the documentation says a progress bar appears to players standing in the object's shape. Parkour Infinite's marker doesn't have one.
- The marker is attached to the player again every tick, so it also works after they respawn.
- Use the timer index in `set_progress_bar` that you declared. Here both are 0.

## Code

```megalo
alias bar = allocate player.object    -- marker that shows this player's progress bar
alias done = allocate player.number   -- 1 after the action, until they leave the zone
alias my_bar = allocate global.object
alias in_zone = allocate global.number
declare object.timer[0] = 5           -- seconds to stay in the zone

for each player do
   if current_player.biped != no_object then
      if current_player.bar == no_object then
         current_player.bar = current_player.biped.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
         current_player.bar.set_shape(sphere, 15)
      end
      my_bar = current_player.bar
      my_bar.detach()
      my_bar.attach_to(current_player.biped, 0, 0, 0, absolute)

      in_zone = 0
      for each object with label "hold_zone" do
         if current_object.shape_contains(current_player.biped) then
            in_zone = 1
         end
      end

      if in_zone == 0 then
         current_player.done = 0
      end
      if in_zone == 0 or current_player.done == 1 then
         my_bar.timer[0].reset()
         my_bar.timer[0].set_rate(0%)
         my_bar.set_progress_bar(0, mod_player, current_player, 0)
      end
      if in_zone == 1 and current_player.done == 0 then
         my_bar.timer[0].set_rate(-100%)
         my_bar.set_progress_bar(0, mod_player, current_player, 1)
         if my_bar.timer[0].is_zero() then
            current_player.done = 1
            -- Your action goes here
            current_player.score += 1
            game.show_message_to(current_player, none, "Done!")
         end
      end
   end
end
```
