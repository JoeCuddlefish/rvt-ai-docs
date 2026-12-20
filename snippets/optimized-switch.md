---
title: "Optimized switch function"
summary: "Replace long lists of 'if spawn_sequence == n' checks with one reusable function, to save conditions and triggers."
author: "EliteCuddlefish, based on a script by Sopitive"
source: "Discord, Optimized Object Spawn Switch thread, 2025-12-02 to 2026-01-17"
permission: "own work"
---

# Optimized switch function

Megalo has no `switch` statement, so doing something different for each spawn sequence normally takes one `if` per value. Each `if` uses a condition, and usually a trigger too. This function does the check in one place instead.

In EliteCuddlefish's Forge script, using it in several places changed the totals like this:

| | Before | After |
|---|---|---|
| Triggers | 308 | 268 |
| Conditions | 480 | 430 |
| Actions | 968 | 978 |

**How it works**

1. `check` starts one below the first value.
2. Each call to `CheckSequence()` adds 1 to `check`. If it matches the spawn sequence, `tempObj` is set to the object. Otherwise `tempObj` is `no_object`.
3. The actions after each call run on `tempObj`. Actions called on `no_object` do nothing, so only the matching ones have any effect.

**When to use it**

- You're short on conditions or triggers and have some actions to spare. It costs a few extra actions, so it doesn't help if actions are your limit. See [Script budget](script-budget.md).
- There are many values, and each one does something simple.
- It works best when the same function is reused in several places.

**Notes**

- It isn't limited to spawn sequences. Compare `check` with any number variable, such as the result of `rand()`, as long as the values are consecutive.
- It's especially useful for actions that only accept constants, such as the object type in `place_at_me`.
- Values must be in order, with one call for each. To skip a value, call `CheckSequence()` without any actions after it.
- `tempPlyr` is for actions aimed at a player. `current_player` only has a value inside a `for each player` loop, so put the switch inside one to use it.
- The example needs a Forge label called `whatever`.

## Spawning objects with it

Sopitive's original version spawned a different vehicle for each spawn sequence. The second example below shows the idea, in code written for this page that hasn't been tested in game.

- Store what was spawned on the object itself, so each one only spawns once.
- Each call to the function records the result of the spawn before it. That means one more call is needed after the last spawn, or the last one is never recorded for its own object.

## Code

```megalo
alias check = allocate global.number
alias tempObj = allocate global.object
alias tempPlyr = allocate global.player
function CheckSequence()
    check += 1
    tempObj = no_object
    tempPlyr = no_player
    if check == current_object.spawn_sequence then
        tempObj = current_object
        tempPlyr = current_player
    end
end

for each object with label "whatever" do
    check = -1
    CheckSequence()
    tempObj.set_waypoint_visibility(no_one) -- ss = 0
    tempObj.set_shape_visibility(no_one)
    CheckSequence()
    tempObj.set_waypoint_text("ExplainBubble1")
    game.show_message_to(tempPlyr, none, "Use drop shield to enter spectator mode!") -- ss = 1
    CheckSequence()
    tempObj.set_waypoint_text("ExplainCamo")
    game.show_message_to(tempPlyr, none, "Use camo to place down blocks, if you've unlocked any.") -- ss = 2
end
```

Spawning version:

```megalo
alias counter = allocate global.number
alias spot = allocate global.object -- where to spawn, then what was spawned
alias my_vehicle = allocate object.object

function next_vehicle()
   counter += 1
   if spot != no_object then
      current_object.my_vehicle = spot -- record the previous spawn
   end
   spot = no_object
   if counter == current_object.spawn_sequence then
      spot = current_object
   end
end

for each object with label "vehicle_spawn" do
   if current_object.my_vehicle == no_object then
      counter = 0
      spot = no_object
      next_vehicle()
      spot = spot.place_at_me(ghost, none, suppress_effect, 0, 0, 0, none) -- 1
      next_vehicle()
      spot = spot.place_at_me(mongoose, none, suppress_effect, 0, 0, 0, none) -- 2
      next_vehicle()
      spot = spot.place_at_me(warthog, none, suppress_effect, 0, 0, 0, none) -- 3
      next_vehicle() -- records the last one
   end
end
```
