---
title: "330x object scaling"
summary: "Scale Forge objects from 1% to about 330x using their spawn sequence, in a way that updates for every player."
author: "Rabid MagicMan"
source: "Discord, Updated 330x Scale script, April 2026"
permission: "technique only"
---

# 330x object scaling

Forge's spawn sequence only goes from -100 to 100, so using it directly as a percentage gives very little range. This method grows the size by about 3.5% per step instead, which covers everything from 1% to about 330x.

The code below is a small version written for this page. Rabid MagicMan's full script, with the team color features, is in the Halo modding Discord.

## Spawn sequence to size

| Spawn sequence | Size | | Spawn sequence | Size |
|---|---|---|---|---|
| -20 | 1% | | 80 | 1108% |
| -19 to -1 | 5% to 95%, in steps of 5 | | 100 | 2165% |
| 0 | 100% | | -100 | 2239% |
| 10 | 130% | | -80 | 4400% |
| 20 | 170% | | -60 | 8675% |
| 40 | 305% | | -40 | 17134% |
| 60 | 575% | | -21 | 32732% |

Sizes keep growing from 100 to -100 and on up to -21. Maps built for this script depend on these exact sizes, so keep the same formula if you want them to work.

**The formula**

- From -19 to -1: `100 + 5 * spawn_sequence`.
- At -20: 1.
- Otherwise start at 100 and repeat this `n` times: add `size / 33` and `size / 228`, both worked out from the size before that step. `n` is the spawn sequence if it's positive, or the spawn sequence plus 201 if it's below -20.

## Making the size update for every player

- Run the scaling from `on local`, so each machine applies it.
- `set_scale` alone doesn't show the new size. Call `copy_rotation_from` on the object with itself straight afterwards to refresh it.
- If the object is attached to something, detach it first and reattach it afterwards. Otherwise the size doesn't update for clients.
- Repeat it for the first 10 local ticks, then stop.
- Objects that spawn later also need scaling. Mark each one with a `local` priority object number so it's only scaled once.

## Saving on scripted objects

The game can only store script data for 512 objects (see [Scripted object count limit](../docs/script/scripted-object-count-limit.md)), and setting an object number uses one of those places. Setting a shape doesn't. The full script gives each scaled object a shape that contains itself, then uses `shape_contains` on itself as a free "already scaled" flag.

This has one side effect: an object that spawns late and already has a shape containing itself won't be scaled.

## What team colors do in the full script

| Team | Effect |
|---|---|
| Red | "Cosmic" scale: starts from 32732% instead of 100% |
| Green | Casts a shadow, by attaching to a `heavy_barrier` |
| Orange | No hitbox, so shots pass through. Also applies to scaled objects inside its shape |
| Purple | No physics collision, by attaching to a `flag_stand`. Stays visible at 1%, which suits lights |

**Notes**

- This is for custom games. `on local` doesn't run in Forge: see [Running scripts in Forge](forge-scripting.md).
- The code below hasn't been tested in game. It only handles objects that are there at the start of the round, and leaves out the team features.
- It needs a Forge label called `scale`.
- The anchor variable in the full script shouldn't have `local` priority. If it does, each client can spawn its own extra anchor.

## Code

```megalo
alias local_ticks = allocate global.number
declare local_ticks with network priority local
alias size = allocate global.number
alias steps = allocate global.number
alias grow_a = allocate global.number
alias grow_b = allocate global.number

function grow()
   if steps > 0 then
      steps -= 1
      grow_a = size
      grow_a /= 33
      grow_b = size
      grow_b /= 228
      size += grow_a
      size += grow_b
      grow()
   end
end

on local: do
   if local_ticks < 10 then
      local_ticks += 1
      for each object with label "scale" do
         size = 100
         steps = current_object.spawn_sequence
         if current_object.spawn_sequence < 0 and current_object.spawn_sequence > -20 then
            steps *= 5
            size += steps
            steps = 0
         end
         if current_object.spawn_sequence == -20 then
            size = 1
            steps = 0
         end
         if current_object.spawn_sequence < -20 then
            steps += 201
         end
         grow()
         current_object.set_scale(size)
         current_object.copy_rotation_from(current_object, false)
      end
   end
end
```
