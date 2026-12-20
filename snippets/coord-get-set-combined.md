---
title: "Coordinate getter and setter combined"
summary: "Read an object's coordinates and place another object relative to them, sharing one set of reference points."
author: "EliteCuddlefish"
source: "original"
permission: "own work"
---

# Coordinate getter and setter combined

The [getter](coord-getter.md) and [setter](coord-setter.md) in one script. Use this one when a gametype needs both. The demo keeps a light 1.2 Forge units above each player.

**Units:** Coordinates are whole numbers in tenths of a Forge unit, so 65 means 6.5 Forge units.

**How to use it**

- To read: set `get_coord_obj`, call `get_object_coords()`, then read `r1_squared_x_coord`, `r2_squared_y_coord` and `r3_squared_z_coord` from that object.
- To place: set `to_be_moved_obj`, `set_x`, `set_y` and `set_z`, then call `set_object_coords()`.

**Notes**

- The demo uses script widgets 0 to 2, which must exist in the gametype.

## Code

```megalo
-- =========================
-- Combined Coordinate Getter + Setter Demo
-- =========================
-- Demo behavior:
--   1) Gets each player's biped coordinates.
--   2) Shows those coordinates in script widgets.
--   3) Spawns one white light per player.
--   4) Repeatedly places that light 12 z-units above the player's biped.

-- =========================
-- Coordinate aliases/storage
-- =========================
alias true_origin_obj = allocate global.object
alias origin_obj = allocate global.object
alias scaler_mover_obj = allocate global.object
alias to_be_moved_obj = allocate global.object
alias get_dist_obj = allocate global.object
alias get_coord_obj = allocate global.object

alias pitch_obj = allocate object.object
alias yaw_obj = allocate object.object
alias roll_obj = allocate object.object

alias scale_mag = allocate global.number
alias set_x = allocate global.number
alias set_y = allocate global.number
alias set_z = allocate global.number
alias temp_num0 = allocate global.number
alias temp_num1 = allocate global.number

-- Object numbers used by coordinate solver.
alias coord_request = allocate object.number
alias r1_squared_x_coord = allocate object.number
alias r2_squared_y_coord = allocate object.number
alias r3_squared_z_coord = allocate object.number

-- Player demo storage.
alias player_coord_x = allocate player.number
alias player_coord_y = allocate player.number
alias player_coord_z = allocate player.number
alias player_light_obj = allocate player.object

alias origin_offset = 10000

-- =========================
-- Shared movement functions
-- =========================
-- Requires:
--     scaler_mover_obj = object used as the scaled parent/mover
--     to_be_moved_obj  = object being moved
--     scale_mag        = desired movement distance in map units
--
-- Axis convention:
--     yaw_obj   = negative X facer
--     roll_obj  = negative Y facer
--     pitch_obj = negative Z facer
--
-- Because the axis facers point negative, scale_mag is multiplied by -100 here.
function scale_attach_detach()
    scale_mag *= -100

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
-- Coordinate setter
-- =========================
-- Requires:
--     to_be_moved_obj = object to place
--     set_x/set_y/set_z = desired absolute map coords
function set_object_coords()
    -- Reset target object to origin first so coords are absolute, not additive.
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
-- Coordinate getter
-- =========================
-- Requires:
--     get_coord_obj = object to measure
-- Writes:
--     get_coord_obj.r1_squared_x_coord = x coord
--     get_coord_obj.r2_squared_y_coord = y coord
--     get_coord_obj.r3_squared_z_coord = z coord
function get_object_coords()
    alias a_squared_plus_r0_squared = temp_num0
    alias a_squared = temp_num1

    get_dist_obj = get_coord_obj.place_between_me_and(get_coord_obj, sound_emitter_alarm_1, 0)

    -- P0 = (0, 0, 0)      -> origin_obj
    -- P1 = (-a, 0, 0)     -> origin_obj.roll_obj
    -- P2 = (0, -a, 0)     -> origin_obj.pitch_obj
    -- P3 = (0, 0, -a)     -> origin_obj.yaw_obj
    -- x/y/z = (r1/r2/r3^2 - r0^2 - a^2) / 2a

    a_squared_plus_r0_squared = origin_obj.get_distance_to(get_dist_obj)
    a_squared_plus_r0_squared *= a_squared_plus_r0_squared
    a_squared = 8192
    a_squared <<= 13 -- a^2 = 2^26
    a_squared_plus_r0_squared += a_squared

    get_coord_obj.r1_squared_x_coord = origin_obj.roll_obj.get_distance_to(get_dist_obj)
    get_coord_obj.r1_squared_x_coord *= get_coord_obj.r1_squared_x_coord

    get_coord_obj.r2_squared_y_coord = origin_obj.pitch_obj.get_distance_to(get_dist_obj)
    get_coord_obj.r2_squared_y_coord *= get_coord_obj.r2_squared_y_coord

    get_coord_obj.r3_squared_z_coord = origin_obj.yaw_obj.get_distance_to(get_dist_obj)
    get_coord_obj.r3_squared_z_coord *= get_coord_obj.r3_squared_z_coord

    get_dist_obj.delete()

    get_coord_obj.r1_squared_x_coord -= a_squared_plus_r0_squared
    get_coord_obj.r1_squared_x_coord >>= 14 -- divide by 2a
    get_coord_obj.r1_squared_x_coord += origin_offset

    get_coord_obj.r2_squared_y_coord -= a_squared_plus_r0_squared
    get_coord_obj.r2_squared_y_coord >>= 14 -- divide by 2a
    get_coord_obj.r2_squared_y_coord += origin_offset

    get_coord_obj.r3_squared_z_coord -= a_squared_plus_r0_squared
    get_coord_obj.r3_squared_z_coord >>= 14 -- divide by 2a
    get_coord_obj.r3_squared_z_coord += origin_offset
end


-- =========================
-- Init: create origin, facers, mover, and reference points
-- =========================
on init: do
    for each object do
        if origin_obj == no_object then
            true_origin_obj = current_object
            -- Create origin + three negative-axis facers.
            origin_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)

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

            -- Reusable mover object for setter.
            scaler_mover_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)

            -- Move origin far away by origin_offset on +x/+y/+z.
            to_be_moved_obj = origin_obj

            scale_mag = origin_offset
            scaler_mover_obj.copy_rotation_from(origin_obj.yaw_obj, true)
            move_object_along_axis()

            scale_mag = origin_offset
            scaler_mover_obj.copy_rotation_from(origin_obj.roll_obj, true)
            move_object_along_axis()

            scale_mag = origin_offset
            scaler_mover_obj.copy_rotation_from(origin_obj.pitch_obj, true)
            move_object_along_axis()

            -- Create three reference points a=8192 units away in -x/-y/-z from origin_obj.
            scaler_mover_obj = origin_obj

            -- P1 = (-a, 0, 0), stored as origin_obj.roll_obj.
            scale_mag = -8192 -- a = 2^13
            origin_obj.copy_rotation_from(origin_obj.yaw_obj, true)
            to_be_moved_obj = origin_obj.roll_obj
            scale_attach_detach()

            -- P2 = (0, -a, 0), stored as origin_obj.pitch_obj.
            scale_mag = -8192 -- a = 2^13
            origin_obj.copy_rotation_from(origin_obj.roll_obj, true)
            to_be_moved_obj = origin_obj.pitch_obj
            scale_attach_detach()

            -- P3 = (0, 0, -a), stored as origin_obj.yaw_obj.
            scale_mag = -8192 -- a = 2^13
            origin_obj.copy_rotation_from(origin_obj.pitch_obj, true)
            to_be_moved_obj = origin_obj.yaw_obj
            scale_attach_detach()

            -- Restore reusable mover for setter after using origin_obj as scaler for reference placement.
            scaler_mover_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)
        end
    end
end

-- =========================
-- Runtime demo: getter + setter together
-- =========================
for each player do
    if current_player.biped != no_object then
        -- Create one persistent light per player.
        if current_player.player_light_obj == no_object then
            current_player.player_light_obj = current_player.biped.place_at_me(light_white, none, none, 0, 0, 0, none)
        end
        current_player.player_light_obj.set_waypoint_visibility(everyone)

        -- Get biped coords.
        get_coord_obj = current_player.biped
        get_object_coords()

        -- Store coords for widgets.
        current_player.player_coord_x = get_coord_obj.r1_squared_x_coord
        current_player.player_coord_y = get_coord_obj.r2_squared_y_coord
        current_player.player_coord_z = get_coord_obj.r3_squared_z_coord

        -- Place player's light 12 units above their biped.
        to_be_moved_obj = current_player.player_light_obj
        set_x = current_player.player_coord_x
        set_y = current_player.player_coord_y
        set_z = current_player.player_coord_z
        set_z += 12
        set_object_coords()
    end
end

-- =========================
-- Runtime demo widgets: show player coords
-- =========================
for each player do
    script_widget[0].set_visibility(current_player, true)
    script_widget[1].set_visibility(current_player, true)
    script_widget[2].set_visibility(current_player, true)
    script_widget[0].set_text("x = %n", hud_player.player_coord_x)
    script_widget[1].set_text("y = %n", hud_player.player_coord_y)
    script_widget[2].set_text("z = %n", hud_player.player_coord_z)
end
```
