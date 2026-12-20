---
title: "Make objects appear at an exact time or phase"
summary: "Hide Forge objects away at the start of a round, then put them back exactly when a phase or timer says so."
author: "Rabid MagicMan"
source: "Discord, Precise timing inv-vehicle and brown team scripting, 2025-09-04"
permission: "technique only"
---

# Make objects appear at an exact time or phase

Deleting an object and waiting for it to respawn gives unpredictable timing, because it depends on the object's respawn timer. Objects set never to respawn don't come back at all. This method keeps the object and moves it out of the way until it's needed, so it appears on the exact tick you choose.

**How it works**

1. One hill marker is the parking spot. Anything attached to a hill marker becomes invisible and stops being solid.
2. Each waiting object leaves its own hill marker at its original position, then gets attached to the parking spot.
3. When its phase begins, the object is attached to its own marker, which moves it back.
4. A few ticks later, the object is detached and its marker is deleted. It's now a normal object again.

**Choosing when each object appears**

The example uses the spawn sequence as the phase number. An object with spawn sequence 2 appears when `phase` reaches 2. Change `phase` from a timer, a score or a captured objective.

**Notes**

- The code below was written for this page and hasn't been tested in game. Rabid MagicMan's script waits 5 ticks before moving the object back and 10 before detaching it, so the example does too.
- It needs a Forge label called `timed`.
- Every waiting object uses script data, and the game only has room for 512 such objects. See [Scripted object count limit](../docs/script/scripted-object-count-limit.md). For objects that can respawn, Rabid MagicMan's script skips the marker to save space.
- An object that respawns later starts with fresh variables, so it stays in place if its phase has already begun.

## Other ideas from the same script

- **Delete zones:** when an object with a shape becomes active, delete every object of one team inside that shape. Map makers can use it to open gates or clear an area at a set phase.
- **Destroyable switches:** give the zone object health and wait until its health reaches 0 before the zone does anything. Players then trigger it by destroying the object.
- **Object types as instructions:** the script checks what kind of object is in the zone. A soccer ball makes a bomb explosion there, for example, and a flag stand plays a sound.

## Code

```megalo
alias phase = allocate global.number
alias parking = allocate global.object
alias home = allocate object.object
alias wait = allocate object.number

for each object with label "timed" do
   if parking == no_object then
      parking = current_object.place_between_me_and(current_object, hill_marker, 0)
   end
   -- too early: remember the position and park it
   if current_object.spawn_sequence > phase and current_object.home == no_object then
      current_object.home = current_object.place_between_me_and(current_object, hill_marker, 0)
      current_object.attach_to(parking, 0, 0, 0, relative)
   end
   -- time to appear
   if current_object.spawn_sequence <= phase and current_object.home != no_object then
      current_object.wait += 1
      if current_object.wait == 5 then
         current_object.attach_to(current_object.home, 0, 0, 0, relative)
      end
      if current_object.wait == 10 then
         current_object.detach()
         current_object.home.delete()
      end
   end
end
```
