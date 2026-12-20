---
title: "Read an object's boundary shape"
summary: "Find the size of a shape set in Forge, which gives each object up to four extra numbers that map makers can set."
author: "Sopitive"
source: "Discord, More Performant Get Boundary Shape thread, 2025-05-29"
permission: "technique only"
---

# Read an object's boundary shape

Scripts can set an object's shape with `set_shape`, but nothing in the API reads the size back. This works it out by testing points with `shape_contains`.

**Why it's useful**

A script can read an object's spawn sequence, team and label directly, but not its shape size. A box shape has four sizes that can be set in Forge. Once a script can read them, they work like four extra spawn sequence settings. Sopitive's Impact Editor uses this to set extra options on objects.

**How it works**

1. Attach a marker 100 units out from a helper at the object's center. Setting the helper's scale to a value then puts the marker exactly that many units away.
2. Place a test object at the marker, detach it, and check whether the shape contains it. It has to be detached, because `shape_contains` tests the parent's position for attached objects.
3. Use a binary search: try the middle of the possible range, then keep the half that the edge must be in.
4. Repeat for each direction.

Testing one step at a time could take about 1000 steps per side. A binary search takes 10 at most, so measuring all four sides takes about 40.

**Notes**

- The code below was written for this page and hasn't been tested in game. The search logic was checked in a simulation.
- Reset the search range before each side. Otherwise every side after the first gives the same answer as the first.
- Sizes are in tenths of a Forge unit, measured from the object's center to the edge. 0 means the shape doesn't extend that way.
- It finds up to 100.9 Forge units. Raise the starting value of `high` for larger shapes.
- It's designed for boxes. For a cylinder or sphere, the forward and side sizes both give the radius.
- Measure each object once and store the result. Running it every tick is slow.
- It needs a Forge label called `read_shape`, and uses five object numbers on each measured object.
- Gamergotten made an earlier version of this idea.

## Code

```megalo
alias base = allocate global.object -- sits at the center, and is scaled
alias marker = allocate global.object -- attached 100 units out from base
alias tip = allocate global.object -- the point being tested
alias low = allocate global.number
alias high = allocate global.number
alias middle = allocate global.number

alias measured = allocate object.number
alias size_front = allocate object.number
alias size_side = allocate object.number
alias size_top = allocate object.number
alias size_bottom = allocate object.number

-- call before attaching marker for each side
function start_side()
   low = 0
   high = 1009
   marker.detach()
   base.set_scale(100)
   base.copy_rotation_from(base, true)
end

-- leaves the answer in low
function find_edge()
   if low < high then
      middle = low
      middle += high
      middle += 1
      middle /= 2
      base.set_scale(middle)
      base.copy_rotation_from(base, true)
      tip.attach_to(marker, 0, 0, 0, relative)
      tip.detach()
      if current_object.shape_contains(tip) then
         low = middle
      end
      if not current_object.shape_contains(tip) then
         high = middle
         high -= 1
      end
      find_edge()
   end
end

for each object with label "read_shape" do
   if current_object.measured == 0 then
      current_object.measured = 1
      base = current_object.place_between_me_and(current_object, sound_emitter_alarm_2, 0)
      marker = current_object.place_between_me_and(current_object, sound_emitter_alarm_2, 0)
      tip = current_object.place_between_me_and(current_object, sound_emitter_alarm_2, 0)
      base.copy_rotation_from(current_object, true)

      start_side()
      marker.attach_to(base, 100, 0, 0, relative)
      find_edge()
      current_object.size_front = low

      start_side()
      marker.attach_to(base, 0, 100, 0, relative)
      find_edge()
      current_object.size_side = low

      start_side()
      marker.attach_to(base, 0, 0, 100, relative)
      find_edge()
      current_object.size_top = low

      start_side()
      marker.attach_to(base, 0, 0, -100, relative)
      find_edge()
      current_object.size_bottom = low

      marker.delete()
      tip.delete()
      base.delete()
   end
end
```
