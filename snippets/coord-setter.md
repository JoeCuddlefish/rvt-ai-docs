---
title: "Coordinate setter"
summary: "Move any object to exact x, y, z map coordinates held in variables."
author: "EliteCuddlefish"
source: "original"
permission: "own work"
---

# Coordinate setter

`attach_to` offsets must be constants from -128 to 127. This gets around that by attaching the object to a helper and scaling the helper, once per axis, so the position can come from variables and reach the whole map.

**Units:** Coordinates are whole numbers in tenths of a Forge unit, so 65 means 6.5 Forge units.

**How to use it**

1. Keep the aliases, the helper functions and the `on init` block.
2. Set `to_be_moved_obj` to the object to move.
3. Set `set_x`, `set_y` and `set_z`.
4. Call `set_object_coords()`.

**Notes**

- The position is absolute: the object is first reset to the origin, then moved along each axis.
- `coord_test_obj` and the last block are a demo that keeps placing a test object at fixed coordinates. Leave them out of a real gametype.
- The init block puts visible waypoints on the origin and the test object. Remove the `set_waypoint_visibility` lines to hide them.

## Code

```megalo
alias true_origin_obj = allocate global.object
alias origin_obj = allocate global.object
alias scaler_mover_obj = allocate global.object
alias to_be_moved_obj = allocate global.object
alias coord_test_obj = allocate global.object

alias pitch_obj = allocate object.object
alias yaw_obj = allocate object.object
alias roll_obj = allocate object.object

alias scale_mag = allocate global.number
alias set_x = allocate global.number
alias set_y = allocate global.number
alias set_z = allocate global.number

-- =========================
-- Shared movement functions
-- =========================
function scale_attach_detach()
    scale_mag *= -100 -- negative because shared axis facers point negative X/Y/Z

    if scale_mag < 0 then
        scaler_mover_obj.face_toward(scaler_mover_obj, -1, 0, 0)
        scale_mag *= -1
    end

    to_be_moved_obj.attach_to(scaler_mover_obj, 1, 0, 0, relative)
    scaler_mover_obj.set_scale(scale_mag)
    scaler_mover_obj.copy_rotation_from(scaler_mover_obj, false)
    to_be_moved_obj.detach()
    scaler_mover_obj.set_scale(100)
    scaler_mover_obj.copy_rotation_from(scaler_mover_obj, false)
end

function move_object_along_axis()
    scaler_mover_obj.attach_to(to_be_moved_obj, 0, 0, 0, absolute)
    scaler_mover_obj.detach()
    scale_attach_detach()
end

-- =========================
-- Reusable coord setter
-- =========================
-- Requires:
--     to_be_moved_obj = object to place
--     set_x/set_y/set_z = desired map coords
function set_object_coords()
    -- reset target object to origin first so coords are absolute, not additive
    to_be_moved_obj.attach_to(true_origin_obj, 0, 0, 0, absolute)
    to_be_moved_obj.detach()

    -- X
    scale_mag = set_x
    scaler_mover_obj.copy_rotation_from(origin_obj.yaw_obj, true)
    move_object_along_axis()

    -- Y
    scale_mag = set_y
    scaler_mover_obj.copy_rotation_from(origin_obj.roll_obj, true)
    move_object_along_axis()

    -- Z
    scale_mag = set_z
    scaler_mover_obj.copy_rotation_from(origin_obj.pitch_obj, true)
    move_object_along_axis()
end

-- =========================
-- Init: create origin, facers, mover, and test object
-- =========================
on init: do
    for each object do 
        if origin_obj == no_object then
            true_origin_obj = current_object
            -- Create origin + three negative-axis facers.
            origin_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)
            origin_obj.set_waypoint_visibility(everyone)

            origin_obj.roll_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)
            origin_obj.pitch_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)
            origin_obj.yaw_obj = current_object.place_at_me(sound_emitter_alarm_1, none, none, 0, 0, 0, none)

            -- Orient pitch_obj perpendicular to roll/yaw.
            origin_obj.pitch_obj.attach_to(origin_obj.yaw_obj, 0, 0, 0, absolute)
            origin_obj.yaw_obj.face_toward(origin_obj.yaw_obj, 0, 1, 0)
            origin_obj.pitch_obj.detach()

            -- Standardized negative-axis facers:
            -- yaw_obj   = negative X
            -- roll_obj  = negative Y
            -- pitch_obj = negative Z
            origin_obj.yaw_obj.face_toward(origin_obj.yaw_obj, 0, 1, 0)
            origin_obj.roll_obj.face_toward(origin_obj.roll_obj, 0, 1, 0)
            origin_obj.pitch_obj.face_toward(origin_obj.pitch_obj, -1, 0, 0)

            -- Reusable mover object.
            scaler_mover_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)

            -- Test object that will repeatedly get placed at target coords.
            coord_test_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)
            coord_test_obj.set_waypoint_visibility(everyone)
        end
    end
end

-- =========================
-- Runtime demo:
-- repeatedly place test object at same coords
-- =========================
do
    if coord_test_obj != no_object then
        to_be_moved_obj = coord_test_obj

        set_x = -448
        set_y = -1479
        set_z = 50

        set_object_coords()
    end
end
```
