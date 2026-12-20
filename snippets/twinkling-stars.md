---
title: "Twinkling stars"
summary: "Make lights in the sky grow and shrink out of step with each other, and scatter them at random positions."
author: "Sopitive"
source: "Discord, Twinkling Stars thread, 2023-07-17"
permission: "technique only"
---

# Twinkling stars

White Forge lights look like stars when they're small and high up. Changing their scale a little at a time makes them twinkle.

**How it works**

- Each light slowly shrinks and grows again. Scaling a Forge light only changes the size of its visible ball, not how much light it gives off, so the map's lighting stays the same.
- Each star starts at a random point in its cycle, so they don't all pulse together.
- The size only changes every 5 ticks, which looks smooth enough and does less work.
- It runs in `on local`, so nothing has to be sent over the network. Stars don't need to match between players.
- After each `set_scale`, the light copies its own rotation, which makes the new size show.

**Scattering stars at random**

Placing every star by hand takes a long time. Sopitive's thread also covers spawning them at random positions:

1. Spawn a light with the `star` label.
2. Pick random x and y values with `rand()`. It only gives positive numbers, so subtract half the range to center them.
3. Move the light there. Sopitive does it in steps of 100 and then 1, using a helper object. The [coordinate setter](coord-setter.md) does it with one scale per axis.
4. Use a lower height further from the center, so the stars form a dome and reach down to the horizon.

Spawn the stars from a normal trigger, so every player gets the same ones.

**Notes**

- The code below was written for this page and hasn't been tested in game.
- This is for custom games. `on local` doesn't run in Forge: see [Running scripts in Forge](forge-scripting.md).
- It needs a Forge label called `star`, on `light_white` objects.
- Each star uses script data, and the game only has room for 512 such objects. See [Scripted object count limit](../docs/script/scripted-object-count-limit.md).
- Sizes run from 4% to 40%, and one full twinkle takes 3 seconds.

## Code

```megalo
alias star_ticks = allocate global.number
declare star_ticks with network priority local
alias star_wait = allocate global.number
declare star_wait with network priority local
alias star_size = allocate global.number
declare star_size with network priority local
alias star_step = allocate object.number
declare object.star_step with network priority local

on local: do
   star_ticks += 1
   star_wait = star_ticks
   star_wait %= 5
   if star_wait == 0 then
      for each object with label "star" do
         if current_object.star_step == 0 then -- new star: random starting point
            current_object.star_step = rand(36)
         end
         current_object.star_step += 1
         if current_object.star_step > 36 then
            current_object.star_step = 1
         end
         -- steps 1 to 36 become sizes that fall to 4 and rise to 40
         star_size = current_object.star_step
         star_size -= 18
         star_size = abs(star_size)
         star_size *= 2
         star_size += 4
         current_object.set_scale(star_size)
         current_object.copy_rotation_from(current_object, true)
      end
   end
end
```
