---
title: "Spin an object at a set speed"
summary: "Turn an object a small, fixed angle every tick, with the speed set by its spawn sequence from 1 (slowest) to 100 (fastest)."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.2 (Moving Block rotation)"
permission: "own work"
---

# Spin an object at a set speed

`face_toward` turns an object towards a point, but the point has to be set with `attach_to`, whose offsets are whole numbers from -128 to 127. That's too coarse for a slow, steady spin. This script uses scaling as a lever to place the point a tiny distance to the side, so the object turns a tiny angle each tick.

**How it works**

1. `pivot` is placed 127 units in front of the object (the largest offset `attach_to` allows), then turned 90 degrees so it faces sideways.
2. `aim` is attached 1 unit in front of `pivot`, which puts it to the side of the object's line of sight.
3. `pivot` is scaled to the object's spawn sequence. Scaling an object moves the objects attached to it, so `aim` moves closer to or further from that line.
4. The object faces `aim`, which turns it slightly. The next tick starts again from the new heading, so it keeps turning.

A bigger spawn sequence puts `aim` further to the side, and the object turns faster.

**How to use it**

1. Give the objects to spin the label `spin`, and a spawn sequence from 1 to 100.
2. The script below calls `spin()` on each of them every tick.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- `face_toward` only changes heading, so objects spin flat, around their vertical axis.
- Parkour Infinite runs this in `on local` every other tick. That way each machine turns the blocks itself, which is smoother for players and costs the host nothing. Running it every tick doubles the speed.
- Older Parkour Infinite maps used different numbers. Old spawn sequences 1-5 match the new 12, 6-10 match 25 and 11-15 match 50.
- To move objects in a straight line with the same trick, see [Move objects at a set speed](move-objects.md).
- The 50% reset at the start is part of how the speeds were tuned. Keep it, or every speed will change.
- One `pivot` and one `aim` are shared by every spinning object.

## Code

```megalo
alias pivot = allocate global.object -- placed in front of the object, then turned sideways
alias aim = allocate global.object   -- the point the object turns towards

-- Turns current_object a small angle. Its spawn sequence (1-100) sets the speed.
function spin()
   if pivot == no_object then
      pivot = current_object.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
      aim = current_object.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
   end
   pivot.set_scale(50)
   pivot.copy_rotation_from(current_object, true)
   pivot.attach_to(current_object, 127, 0, 0, relative) -- 127 units ahead
   pivot.detach()
   pivot.face_toward(pivot, 0, 1, 0)                     -- turn 90 degrees, to face sideways
   aim.attach_to(pivot, 1, 0, 0, relative)
   pivot.set_scale(current_object.spawn_sequence)        -- moves aim further to the side
   pivot.copy_rotation_from(pivot, true)                 -- makes the new scale take effect
   aim.detach()
   current_object.face_toward(aim, 0, 0, 0)
end

for each object with label "spin" do
   spin()
end
```
