---
title: "Move objects at a set speed (conveyors and moving platforms)"
summary: "Zones that push objects along at a steady speed in the direction the zone faces, for conveyor belts, moving platforms and lifts players can ride."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (Moving Block)"
permission: "own work"
---

# Move objects at a set speed (conveyors and moving platforms)

`attach_to` only takes whole numbers, so the smallest step it can move something is 1 unit (0.1 in Forge). That's too coarse for smooth movement, and it can't come from a variable. This script gets around both by scaling: objects attached to a scaled object move closer to it or further away.

**How it works**

1. Each moving object has an invisible `core` at its centre, and is moved by moving the core.
2. `lever` is placed at the core, facing the way the zone faces. The core is attached 1 unit in front of it.
3. The lever is scaled to the speed. At 50%, the core moves half a unit. At 300%, it moves 3 units.
4. The core is detached and the lever goes back to 100%, ready for the next object.

**How to use it**

1. Create the Forge labels `cargo` and `mover`.
2. Give the label `cargo` to the objects that should move, and set them to Fixed.
3. Give the label `mover` to an object with a shape. Everything with the `cargo` label inside the shape moves in the direction this object faces.

| Setting on the `mover` | Effect |
|---|---|
| Spawn sequence 1 or more | Speed. Each step is about 0.3 Forge units per second, so 10 is about 3 |
| Spawn sequence 0 | Sends the object back to where it started |
| Neutral team | The object turns to face the way it's moving |
| Red team | The object keeps its own rotation |

Chain several movers to make a path, and end it with a spawn sequence 0 mover to make a loop.

**Why it runs on local**

Each client moves its own copy, so riding a platform is smooth and doesn't depend on ping. The host doesn't move anything. That has two effects:

- On the host, the object is still at its starting point. Zones and other checks in normal triggers won't notice that it moved.
- In a game hosted by a player, that player doesn't see it move. On a dedicated server, as in MCC's custom game browser, no player is the host. To support that, move the code to a normal trigger without the `host == 0` check, so the host moves the objects for everyone. It'll be less smooth. Don't let both do it, or they'll fight over the position.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- The speed in the table is worked out from the code, not measured.
- The script runs every other tick on purpose. When Parkour Infinite's blocks moved every tick, players fell through them.
- To turn objects instead of moving them, see [Spin an object at a set speed](spin-object.md). To move a group as one, attach them to a moving object with [Offset attach](offset-attach.md).

## Code

```megalo
alias host = allocate global.number      -- 1 on the host, 0 on every client
declare host with network priority local
alias every_other = allocate global.number
declare every_other with network priority local
alias speed = allocate global.number
declare speed with network priority local

alias zone = allocate global.object      -- the mover being checked
declare zone with network priority local
alias cargo = allocate global.object     -- the object being moved
declare cargo with network priority local
alias lever = allocate global.object     -- scaled to set the distance
declare lever with network priority local
alias old_facing = allocate global.object
declare old_facing with network priority local

alias core = allocate object.object      -- invisible centre that does the moving
declare object.core with network priority local
alias start = allocate object.object     -- where the object was placed
declare object.start with network priority local

do
   host = 1
end

function set_up_cargo()
   if lever == no_object then
      lever = cargo.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
      old_facing = cargo.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
   end
   if cargo.core == no_object then
      cargo.core = cargo.place_between_me_and(cargo, sound_emitter_alarm_1, 0)
      cargo.core.attach_to(cargo, 0, 0, 0, relative) -- onto its origin, which may not be its center
      cargo.core.detach()
      cargo.core.copy_rotation_from(cargo, true)
      cargo.start = cargo.place_between_me_and(cargo, sound_emitter_alarm_1, 0)
      cargo.start.attach_to(cargo, 0, 0, 0, relative)
      cargo.start.detach()
      cargo.start.copy_rotation_from(cargo, true)
   end
end

-- Moves cargo one step in the direction zone faces.
function push_cargo()
   speed = zone.spawn_sequence
   speed *= 10
   old_facing.copy_rotation_from(cargo.core, true)
   cargo.attach_to(cargo.core, 0, 0, 0, relative)
   cargo.core.copy_rotation_from(zone, true)
   lever.copy_rotation_from(zone, true)
   lever.attach_to(cargo.core, 0, 0, 0, relative)
   lever.detach()
   cargo.core.attach_to(lever, 1, 0, 0, relative)
   lever.set_scale(speed)                    -- moves the core
   lever.copy_rotation_from(lever, true)     -- makes the new scale take effect
   cargo.core.detach()
   lever.set_scale(100)
   lever.copy_rotation_from(lever, true)
   cargo.core.copy_rotation_from(zone, true)
   cargo.detach()
   if zone.team == team[0] then
      cargo.core.copy_rotation_from(old_facing, true)
      cargo.copy_rotation_from(old_facing, true)
   end
end

function return_cargo()
   cargo.attach_to(cargo.core, 0, 0, 0, relative)
   cargo.core.attach_to(cargo.start, 0, 0, 0, absolute)
   cargo.core.detach()
   cargo.core.copy_rotation_from(cargo.start, true)
   cargo.detach()
end

on local: do
   every_other ^= 1
   if host == 0 and every_other == 1 then
      for each object with label "cargo" do
         cargo = current_object
         set_up_cargo()
         for each object with label "mover" do
            zone = current_object
            if zone.shape_contains(cargo) then
               if zone.spawn_sequence > 0 then
                  push_cargo()
               end
               if zone.spawn_sequence == 0 then
                  return_cargo()
               end
            end
         end
      end
   end
end
```
