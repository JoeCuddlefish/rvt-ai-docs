---
title: "Forge tick engine (12-30 tps)"
summary: "Run code continuously in Forge, where normally only 'on init' and 'on object death' triggers run."
author: "EliteCuddlefish"
source: "original"
permission: "own work"
---

# Forge tick engine (12-30 tps)

In Forge, script code only runs in `on init` and `on object death`. This makes a loop by spawning a biped that dies immediately. Each death runs the `on object death` trigger, which does your work and spawns the next biped.

For a faster loop, see the [60 tps version](forge-tick-engine-60.md). For background and what else works in Forge, see [Running scripts in Forge](forge-scripting.md).

**How to use it**

1. Create a Forge label called `TickMachine`.
2. Keep the necessary variables, `tick_machine()`, the `on init` block and the first half of the `on object death` block.
3. Put your own code after the comment `THE REST OF THIS IS OPTIONAL`, in place of the demo.

**Speed**

- About 30 ticks per second using an elite.
- 12 ticks per second on Condemned, which has no landmine.
- For the same speed on every map, spawn a monitor instead of an elite. That gives 12 everywhere.

**Notes**

- Your code also runs when any other object dies, not only on ticks. Move it inside the `TickMachine` check if that matters.
- `tempGlobalObj3` holds `temp_anchor`. Don't reuse it before the `TickMachine` check has finished.
- The cleanup deletes every object within the tick anchor's shape, so don't build at the anchor locations listed in the code.
- The demo uses `script_traits[0]`, which must exist in the gametype.

## Code

```megalo
-- This is a tick engine that auto starts Forge scripts at 30tps on all maps except Condemned (no land_mine), where it will run at 12tps.
-- If you want consistency on all maps, you can do 12 tps on all maps by switching the killed object from an elite to a monitor.

-- Basically, the tick engine can be placed on all maps at 2 locations: (-55, 0, 55) and (-150, 0, 150)
-- So, we try to kill objects at both of these locations, defaulting to (-150, 0, 150) if both are viable

-- NECESSARY VARIABLES
alias tick_machine_anchor = allocate global.object
alias tempGlobalObj1 = allocate global.object
alias tempGlobalObj2 = allocate global.object
alias tempGlobalObj3 = allocate global.object -- technically temp, but don't use again until after the main loop in the death trigger

alias pitch_obj = tempGlobalObj1
alias temp_anchor = tempGlobalObj3

alias temp_num1 = allocate global.number
alias recursive = temp_num1

-- OPTIONAL VARIABLES
alias tps = allocate global.number

alias tpsTimer = allocate global.timer
declare tpsTimer = 1

alias tempObjectNum1 = allocate object.number
alias maxTps = object.tempObjectNum1

function tick_machine() -- simple tick machine that spawns elite and then landmine and killball (both, since Condemned doesn't have landmine) to kill the elite
    tempGlobalObj1 = tick_machine_anchor.place_at_me(elite, "TickMachine", suppress_effect, 0, 0, 0, none) -- 30 tps if you use elite
    -- tempGlobalObj1 = tick_machine_anchor.place_at_me(monitor, "TickMachine", suppress_effect, 0, 0, 0, none) -- 12 tps if you use monitor
    tempGlobalObj2 = tempGlobalObj1.place_between_me_and(tempGlobalObj1, landmine, 0)
    tempGlobalObj2 = tempGlobalObj1.place_between_me_and(tempGlobalObj1, kill_ball, 0)
    tempGlobalObj2.attach_to(tempGlobalObj1, 0, 0, 0, relative)
    tempGlobalObj2.detach()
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

            tick_machine() -- This will start off the tick machine at tick_machine_anchor (-55, 0, 55), using an elite, not a monitor.
        end
    end
end

on object death: do
    if killed_object.has_forge_label("TickMachine") then -- checking if this is object we intentionally killed
        tick_machine_anchor.set_shape(sphere, 100) -- so we can cleanup leftover objs
        for each object do
            if tick_machine_anchor.shape_contains(current_object) and current_object != tick_machine_anchor then
                current_object.delete() -- cleanup leftover objs
            end
        end
        if killed_object.is_of_type(monitor) then -- if (-150, 0, 150) is valid location, make it our new anchor
            tick_machine_anchor = temp_anchor
        end
        tick_machine()
    end -- Because temp_anchor is assigned to tempGlobalObj3, it now falls out of scope, so you can use it again only now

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

-- In case you're wondering, no I never clean up and delete pitch_obj nor, the unused tick anchor.
-- I did this to save space. Leaving 2 sound_emitter_alarm_1's is perfectly fine lmao.
```
