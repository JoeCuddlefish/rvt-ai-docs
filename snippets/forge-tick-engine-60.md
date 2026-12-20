---
title: "Forge tick engine (60 tps)"
summary: "Run code 60 times per second in Forge on every map, by ramming two elites into each other at high speed."
author: "EliteCuddlefish, with velocity script by Sopitive"
source: "Discord, Ultimate Forge Tick Engine"
permission: "granted by author"
---

# Forge tick engine (60 tps)

In Forge, script code only runs in `on init` and `on object death`. Like the [12-30 tps version](forge-tick-engine.md), this makes a loop by killing a biped whose death triggers the next one. It's faster because it launches two elites into each other instead of waiting for a landmine or kill ball.

For background and what else works in Forge, see [Running scripts in Forge](forge-scripting.md).

**Which version to use**

| | 12-30 tps | 60 tps |
|---|---|---|
| Speed | About 30, or 12 on Condemned | 60 on every map |
| Interruptions | None known | A gap of 3 ticks every 10 seconds, when the physics engine resets |
| Global objects | 4 | 6 |

**How to use it**

1. Create a Forge label called `TickMachine`.
2. Keep the necessary variables, `ApplyVelocity()`, `tick_machine()`, the `on init` block and the first half of the `on object death` block.
3. Put your own code after the comment `THE REST OF THIS IS OPTIONAL`, in place of the demo.

**The velocity script**

`ApplyVelocity()` is by Sopitive. To use it on its own, see [Apply velocity to an object](apply-velocity.md). Its inputs are:

- `moveObj`: the object to launch.
- `copyMe`: an object facing the way it should go.
- `recursive`: how many times to push. More pushes make it faster. The tick engine uses 40 for one elite and 5 for the other.

**Notes**

- Your code also runs when any other object dies, not only on ticks. Move it inside the `TickMachine` check if that matters.
- `tempGlobalObj5` holds `temp_anchor`. Don't reuse it before the `TickMachine` check has finished.
- The cleanup deletes every object within the tick anchor's shape, so don't build at the anchor locations listed in the code.
- The demo uses `script_traits[0]`, which must exist in the gametype.

## Code

```megalo
-- This is a tick engine that auto starts Forge scripts at 60tps on all maps!
-- Basically, the tick engine can be placed on all maps at 2 locations: (-55, 0, 55) and (-150, 0, 150)
-- So, we try to kill objects at both of these locations, defaulting to (-150, 0, 150) if both are viable
-- We use Sopitive's velocity scripts to get 60tps
-- Every 10 seconds, there will be a 3 tick lapse, which is when the physics engine resets.
-- Shouldn't really mess anything up realistically, but just keep in mind.

-- NECESSARY VARIABLES
alias tick_machine_anchor = allocate global.object
alias tempGlobalObj1 = allocate global.object
alias tempGlobalObj2 = allocate global.object
alias tempGlobalObj3 = allocate global.object
alias tempGlobalObj4 = allocate global.object
alias tempGlobalObj5 = allocate global.object -- technically temp, but don't use again until after the main loop in the death trigger

alias pitch_obj = tempGlobalObj1
alias temp_anchor = tempGlobalObj5

alias copyMe = tempGlobalObj1
alias biped2 = tempGlobalObj2
alias moveObj = tempGlobalObj3
alias pusher = tempGlobalObj4

alias temp_num1 = allocate global.number
alias recursive = temp_num1

-- OPTIONAL VARIABLES
alias tps = allocate global.number

alias tpsTimer = allocate global.timer
declare tpsTimer = 1

alias tempObjectNum1 = allocate object.number
alias maxTps = object.tempObjectNum1

function ApplyVelocity() -- Sop's magical velocity script that powers 60tps
    recursive -= 1
    pusher = moveObj.place_at_me(sound_emitter_alarm_1, none, suppress_effect, 0, 0, 0, none)
    pusher.copy_rotation_from(copyMe, true)
    pusher.attach_to(moveObj, 0, 0, 0, relative)
    pusher.detach()
    copyMe.attach_to(pusher, -1, 0, 0, relative)
    pusher.attach_to(copyMe, 0, 0, 0, relative)
    copyMe.detach()
    moveObj.attach_to(pusher, 1, 0, 0, relative)
    moveObj.detach()
    pusher.delete()
    if recursive > 0 then
        ApplyVelocity()
    end
end

function tick_machine() -- this is what runs each time an object dies that keeps the machine in motion, rams two elites into each other I guess
    moveObj = tick_machine_anchor.place_at_me(elite, "TickMachine", suppress_effect, 0, 0, 5, none)
    biped2 = tick_machine_anchor.place_at_me(elite, "TickMachine", suppress_effect, 0, 0, 0, none)
    recursive = 40
    copyMe = tick_machine_anchor.place_between_me_and(tick_machine_anchor, sound_emitter_alarm_1, 0)
    ApplyVelocity()
    biped2.attach_to(moveObj, 0, 0, -5, relative)
    biped2.detach()
    moveObj = biped2
    recursive = 5
    ApplyVelocity()
    copyMe.delete()
end

on init: do
    for each object do 
        if tick_machine_anchor == no_object then -- create our 2 anchor objects at (-55, 0, 55) and (-150, 0, 150)
            -- create out anchor objs
            tick_machine_anchor = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0) -- anchor 1
            temp_anchor = current_object.place_at_me(sound_emitter_alarm_1, none, none, 0, 0, 0, none) -- anchor 2
            pitch_obj = tick_machine_anchor.place_at_me(sound_emitter_alarm_1, none, none, 0, 0, 0, none) -- obj used to position anchors via set_scale()
            
            -- Attach anchor_objs at calculated distances and scale to move to desired coordinates
            temp_anchor.attach_to(pitch_obj, -75, 0, 75, relative) -- will be at (-150, 0, 150) after scaling
            tick_machine_anchor.attach_to(pitch_obj, -27, 0, 27, relative) -- will be at (-54, 0, 54) after scaling
            pitch_obj.set_scale(2000) -- anchors now at desired location
            pitch_obj.copy_rotation_from(pitch_obj, false) -- update obj to ensure it scales
            
            -- These two objects are placed at temp_anchor (-150, 0, 150), which is our prefered location farther from player.
            -- If the monitor dies, it is a valid location for the tick machine, and it will become our new tick_machine_anchor.
            -- This doesn't work on Condemned (no landmine), so on that map the tick machine defaults to (-55, 0, 55) location.
            tempGlobalObj1 = temp_anchor.place_at_me(monitor, "TickMachine", suppress_effect, 0, 0, 0, none)
            tempGlobalObj2 = tempGlobalObj1.place_between_me_and(tempGlobalObj1, landmine, 0)

            tick_machine() -- This will start off the tick machine at tick_machine_anchor (-55, 0, 55), using elites, not monitors.
        end
    end
end

on object death: do
    if killed_object.has_forge_label("TickMachine") then -- checking if this is object we intentionally killed
        tick_machine_anchor.set_shape(sphere, 30) -- so we can cleanup leftover objs
        for each object do
            if tick_machine_anchor.shape_contains(current_object) and current_object != tick_machine_anchor then
                current_object.delete() -- cleanup leftover objs
            end
        end
        if killed_object.is_of_type(monitor) then -- if (-150, 0, 150) is valid location, make it our new anchor
            tick_machine_anchor = temp_anchor
        end
        tick_machine()
    end -- Because temp_anchor is assigned to tempGlobalObj5, it now falls out of scope, so you can use it again only now

    -- THE REST OF THIS IS OPTIONAL

     -- Showoff new Forge script capabilities
    for each player do
        current_player.apply_traits(script_traits[0]) -- Traits can now be applied in Forge!
        current_player.biped.set_invincibility(1) -- Invincibility is flawless in Forge now!
    end

    -- Make tps counter
    tpsTimer.set_rate(-100%)
    tps += 1
    tick_machine_anchor.set_waypoint_visibility(everyone)
    if tpsTimer.is_zero() then
        tpsTimer.reset()
        tick_machine_anchor.maxTps = tps
        tick_machine_anchor.set_waypoint_text("TPS: %n", tick_machine_anchor.maxTps)
        game.show_message_to(all_players, none,"TPS: %n", tick_machine_anchor.maxTps)
        tps = 0
    end
end

-- In case you're wondering, no I never clean up and delete pitch_obj, nor the unused tick anchor.
-- I did this to save space. Leaving 2 sound_emitter_alarm_1's is perfectly fine lmao.
```
