---
title: "Teleport players or vehicles to a checkpoint"
summary: "Send a player, or the vehicle they're driving, to an object such as their last checkpoint, facing the way it faces. Run it on local too so it happens without lag."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.2"
permission: "own work"
---

# Teleport players or vehicles to a checkpoint

Megalo has no teleport action. Instead, attach the object to the destination and detach it straight away: it stays where it was attached. Copying the destination's rotation first makes the player face the way the checkpoint faces.

**How it works**

1. `copy_rotation_from(checkpoint, true)` turns the biped or vehicle to match the checkpoint.
2. `attach_to(checkpoint, 0, 0, 0, relative)` moves it onto the checkpoint.
3. `detach()` lets it go again, so it can move freely from there.

A player in a vehicle is moved with the vehicle, so the vehicle is what gets teleported. Teleporting only the biped would pull them out of it.

**How to use it**

1. Give each checkpoint a number in `cp_number` (see [Number objects in spawn-sequence order](ordered-numbering.md)).
2. When a player reaches a checkpoint, set their `return_cp` to its number.
3. Call `teleport_to_checkpoint()` inside a `for each player` loop, or let the `Teleporter` zones below do it.

**Teleporting without lag**

Parkour Infinite calls `check_teleporters()` from a normal trigger and from `on local`. Normal triggers run only on the host, so a client would otherwise see the teleport after a round trip to the host. In `on local`, each player's own machine moves them at once, and the host accepts each client's own position. See [Local player execution](find-local-player.md).

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- The safe zone check stops a player being sent back while they stand in a checkpoint that overlaps a teleporter.
- Players in spectator mode (a monitor biped) are skipped. See [Spectator mode](spectator-mode.md).
- A large vehicle or a player can end up inside nearby geometry. Leave room around checkpoints.
- After teleporting, `set_primary_respawn_object` makes the same checkpoint their respawn point.

## Code

```megalo
alias cp_number = allocate object.number  -- each checkpoint's order: 0, 1, 2...
alias return_cp = allocate player.number  -- the checkpoint this player goes back to

-- Moves current_player, or their vehicle, onto checkpoint number return_cp.
function teleport_to_checkpoint()
   alias vehicle = allocate temporary object
   vehicle = current_player.try_get_vehicle()
   for each object with label "race_flag" do
      if current_object.cp_number == current_player.return_cp then
         if vehicle != no_object then
            vehicle.copy_rotation_from(current_object, true)
            vehicle.attach_to(current_object, 0, 0, 0, relative)
            vehicle.detach()
         end
         if vehicle == no_object then
            current_player.biped.copy_rotation_from(current_object, true)
            current_player.biped.attach_to(current_object, 0, 0, 0, relative)
            current_player.biped.detach()
         end
      end
   end
end

-- Teleports every player who walks into a Teleporter zone, unless they're also in a checkpoint.
function check_teleporters()
   alias in_safe_zone = allocate temporary number
   for each player do
      in_safe_zone = 0
      for each object with label "race_flag" do
         if current_object.shape_contains(current_player.biped) then
            in_safe_zone = 1
         end
      end
      if in_safe_zone == 0 and not current_player.biped.is_of_type(monitor) then
         for each object with label "Teleporter" do
            if current_object.shape_contains(current_player.biped) then
               teleport_to_checkpoint()
            end
         end
      end
   end
end

do
   check_teleporters() -- on the host, for everyone
end

on local: do
   check_teleporters() -- on each player's own machine, so it happens at once
end
```
