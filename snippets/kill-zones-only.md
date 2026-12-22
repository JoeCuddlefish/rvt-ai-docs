---
title: "Invincible players that kill zones still kill"
summary: "Make players immune to weapons, falls and explosions, but let kill boundaries and soft kill boundaries work as normal."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3"
permission: "own work"
---

# Invincible players that kill zones still kill

`set_invincibility` protects players from everything, including kill boundaries. That's a problem in parkour, race and puzzle modes, where players shouldn't be able to hurt each other but should die when they fall off the course.

**How it works**

Everyone is made invincible at the start of every tick. Then anyone inside a kill boundary or soft kill boundary has it turned off again, so the boundary can do its job.

**How to use it**

Paste it in. It finds the boundaries by type, so they don't need a label.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- Only boundaries placed in Forge are found. Players who reach one that's built into the map stay invincible.
- While a player is in a soft kill boundary, they can be killed by anything.
- `for each object` goes through every object on the map, every tick. On a large map, give the boundaries a Forge label and use `for each object with label` instead. You can then leave out the type check.
- The same idea makes a zone where players can be hurt: check for a labelled object with a shape in place of the boundaries.
- For soft kill zones that affect only one team, see [Team-specific soft kill zones](team-soft-kill.md).

## Code

```megalo
for each player do
   current_player.biped.set_invincibility(1)
end

for each object do
   if current_object.is_of_type(kill_boundary) or current_object.is_of_type(soft_kill_boundary) then
      for each player do
         if current_object.shape_contains(current_player.biped) and not current_player.biped.is_of_type(monitor) then
            current_player.biped.set_invincibility(0)
         end
      end
   end
end
```
