---
title: "Let players walk through each other"
summary: "Turn off collision between players without hiding them, by attaching nearby players to a tiny flag stand on each player's own machine."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3"
permission: "own work"
---

# Let players walk through each other

In parkour, race and puzzle modes, players bumping into each other ruins jumps. The game has no setting for it, but an object attached to a `flag_stand` stops being solid and stays visible. This script uses that on other players' bodies.

**How it works**

1. **On the host:** each player has a flag stand called `tracker`, which is moved to their position every tick. The host's copy is sent to every client.
2. **On each client:** when another player comes within 8 units (0.8 in Forge), their body is attached to their own tracker. You can now walk through them. The tracker follows them, so they keep moving on your screen.
3. When they're further away, they're detached and move normally again.

The attaching happens in `on local`, so it only changes what your machine thinks is solid. Nobody is attached to anything on their own machine, so everyone keeps full control.

**How to use it**

Paste the script from [Local player execution](find-local-player.md), which provides `host` and `client`, and put the second half of the code below inside its `on local` trigger. A script can only have one.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- `client` is never set on the host. On a dedicated server, as in MCC's custom game browser, no player is the host. In a game hosted by a player, that player still collides with others.
- Only attach players who are close. An attached player is shown where the host last put their tracker, which looks less smooth than normal movement.
- `client.biped` doesn't exist while you're dead, and `get_distance_to` then returns 0. That's why the code checks for 0.
- The trackers are shrunk to 1% on each client so nobody sees them.
- Players in vehicles are skipped, because detaching a player throws them out of their vehicle. Parkour Infinite does the same with vehicles, attaching any within 22 units to the driver's tracker.
- Players are invincible in Parkour Infinite, so shooting and melee against an attached player haven't been checked.

## Code

```megalo
alias tracker = allocate player.object -- flag stand that follows this player
declare player.tracker with network priority high

-- Host: keep a flag stand at every player's position
for each player do
   if current_player.biped != no_object then
      if current_player.tracker == no_object then
         current_player.tracker = current_player.biped.place_at_me(flag_stand, none, never_garbage_collect, 0, 0, 0, none)
      end
      current_player.tracker.attach_to(current_player.biped, 0, 0, 0, relative)
      current_player.tracker.detach()
   end
end

on local: do
   -- The code that finds client goes here (see Local player execution)

   if client != no_player then
      alias vehicle = allocate temporary object
      alias distance = allocate temporary number
      for each player do
         current_player.tracker.set_scale(1)
         current_player.tracker.copy_rotation_from(current_player.tracker, true) -- makes the new scale take effect
         vehicle = current_player.get_vehicle()
         if current_player != client and vehicle == no_object then
            current_player.biped.detach()
            distance = client.biped.get_distance_to(current_player.biped)
            if distance > 0 and distance < 8 then
               current_player.biped.attach_to(current_player.tracker, 0, 0, 0, relative)
            end
         end
      end
   end
end
```
