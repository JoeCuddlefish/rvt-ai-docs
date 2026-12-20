---
title: "Coordinate getter"
summary: "Read the x, y, z map position of any object. Megalo has no built-in way to do this."
author: "EliteCuddlefish"
source: "Discord, Coordinate Getter thread, 2026-06-23"
permission: "own work"
---

# Coordinate getter

Finds an object's position by trilateration: it measures the object's distance to four reference points and solves for x, y and z. Results are accurate to within 0.1 Forge units.

**Units:** Coordinates are whole numbers in tenths of a Forge unit, so 65 means 6.5 Forge units.

**How to use it**

1. Keep the aliases, the helper functions and the `on init` block. The init block builds the reference points once.
2. Set `get_coord_obj` to the object you want to measure, after checking it isn't `no_object`.
3. Call `get_object_coords()`.
4. Read the results from the object: `r1_squared_x_coord` is x, `r2_squared_y_coord` is y, `r3_squared_z_coord` is z.

**The math**

The init block places an origin and three reference points, each `a` = 8192 away from it along one negative axis:

| Point | Position from the origin | Distance to the object |
|---|---|---|
| Origin | 0, 0, 0 | r0 |
| X reference | -a, 0, 0 | r1 |
| Y reference | 0, -a, 0 | r2 |
| Z reference | 0, 0, -a | r3 |

Each distance puts the object somewhere on a sphere around that point. Subtracting the origin's sphere equation from the others cancels the squared terms and leaves:

```
x = (r1^2 - r0^2 - a^2) / 2a
y = (r2^2 - r0^2 - a^2) / 2a
z = (r3^2 - r0^2 - a^2) / 2a
```

- `a` is a power of two, so dividing by 2a is a fast bit shift (`>>= 14`).
- The origin used for measuring sits 10000 units from the map's real origin on every axis. The script adds that back at the end, which is the `origin_offset` step.

**Accuracy and cost**

This version balances accuracy against script cost. More precision is possible with repeated offset attaches, but that is much more expensive to run.

**Example use**

EliteCuddlefish's [Crash-Up Derby](https://www.youtube.com/watch?v=8b8GvfLCBAo) averages the coordinates of everyone on a platform, then uses a PID controller to tilt it, which looks like real physics.

**Notes**

- The last two blocks are a demo that shows every player's position in script widgets 0 to 2. Those widgets must exist in the gametype. Leave the demo out if you don't need it.
- The demo copies each result before recalculating it, so the displayed values are one tick old.
- To also move objects to coordinates, use [Coordinate getter and setter combined](coord-get-set-combined.md). Pasting the separate getter and setter together declares the same names twice.
- `coord_request` is declared but the solver never reads it. Call `get_object_coords()` directly.

## Code

```megalo
-- =========================
-- Coordinate aliases/storage
-- =========================
alias origin_obj = allocate global.object
alias scaler_mover_obj = allocate global.object
alias to_be_moved_obj = allocate global.object

-- Reuse movement temp objects for coord-getting.
alias get_dist_obj = scaler_mover_obj
alias get_coord_obj = to_be_moved_obj

alias pitch_obj = allocate object.object
alias yaw_obj = allocate object.object
alias roll_obj = allocate object.object

alias scale_mag = allocate global.number
alias temp_num0 = allocate global.number
alias temp_num1 = allocate global.number

-- object numbers used by the coordinate solver
alias coord_request = allocate object.number
alias r1_squared_x_coord = allocate object.number
alias r2_squared_y_coord = allocate object.number
alias r3_squared_z_coord = allocate object.number

-- Optional player vars for demonstration in widget
alias player_coord_x = allocate player.number
alias player_coord_y = allocate player.number
alias player_coord_z = allocate player.number

alias origin_offset = 10000

-- =========================
-- Scale/attach helper functions
-- =========================
-- Requires:
--     scaler_mover_obj = object used as the scaled parent/mover
--     to_be_moved_obj  = object being moved
--     scale_mag        = distance * 100
function scale_attach_detach()
    scale_mag *= -100 -- to make forge units equivalent in terms of scale, negative because our axes are oriented negatively
    if scale_mag < 0 then
        scaler_mover_obj.face_toward(scaler_mover_obj, -1, 0, 0) -- rotate 180 degrees to look in positive axis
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

-- Requires get_coord_obj to be set.
-- Writes coords to get_coord_obj.r1/r2/r3.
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

function set_trilateration_scale()
    scale_mag = origin_offset
end

-- =========================
-- Init: build coordinate reference points
-- =========================
on init: do
    for each object do
        if origin_obj == no_object then -- create coordinate-getting points
            origin_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0) -- place this at greatest positive xyz coords
            origin_obj.roll_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0) -- negative z-axis facer as well
            origin_obj.pitch_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0) -- negative y-axis facer as well
            origin_obj.yaw_obj = current_object.place_at_me(sound_emitter_alarm_1, none, none, 0, 0, 0, none) -- negative x-axis facer as well
            
            origin_obj.pitch_obj.attach_to(origin_obj.yaw_obj, 0, 0, 0, absolute) -- attach to yaw object to properly orient (roll right now)
            origin_obj.yaw_obj.face_toward(origin_obj.yaw_obj, 0, 1, 0) -- rotate pitch_obj 90 degrees, so its perpindicular to roll and yaw
            origin_obj.pitch_obj.detach() -- pitch_obj now rotated 90 degrees from origin_obj.roll_obj, meaning our rotational axes objs are all set up!
            origin_obj.yaw_obj.face_toward(origin_obj.yaw_obj, 0, 1, 0) -- rotate 90 more degrees, face in negative x direction
            origin_obj.roll_obj.face_toward(origin_obj.roll_obj, 0, 1, 0) -- rotate 90 degrees, face in negative y direction
            origin_obj.pitch_obj.face_toward(origin_obj.pitch_obj, -1, 0, 0) -- rotate 180 degrees, face in negative z direction

            -- Move origin far away by origin_offset on +x/+y/+z.
            scaler_mover_obj = current_object.place_between_me_and(current_object, sound_emitter_alarm_1, 0)
            to_be_moved_obj = origin_obj

            -- Move origin +x.
            set_trilateration_scale()
            scaler_mover_obj.copy_rotation_from(origin_obj.yaw_obj, true)
            move_object_along_axis()

            -- Move origin +y.
            set_trilateration_scale()
            scaler_mover_obj.copy_rotation_from(origin_obj.roll_obj, true)
            move_object_along_axis()

            -- Move origin +z.
            set_trilateration_scale()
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
        end
    end
end

-- =========================
-- Request coords for a given object
-- =========================
-- Set get_coord_obj to the object you want measured, call get_object_coords(), then read:
--     some_object.r1_squared_x_coord  -- x coord
--     some_object.r2_squared_y_coord  -- y coord
--     some_object.r3_squared_z_coord  -- z coord

-- =========================
-- Runtime coordinate solver
-- =========================
for each player do
    get_coord_obj = current_player.biped
    current_player.player_coord_x = get_coord_obj.r1_squared_x_coord
    current_player.player_coord_y = get_coord_obj.r2_squared_y_coord
    current_player.player_coord_z = get_coord_obj.r3_squared_z_coord
    if get_coord_obj != no_object then
        get_object_coords()
    end
end

for each player do
    script_widget[0].set_visibility(current_player, true)
    script_widget[1].set_visibility(current_player, true)
    script_widget[2].set_visibility(current_player, true)
    script_widget[0].set_text("x = %n", hud_player.player_coord_x)
    script_widget[1].set_text("y = %n", hud_player.player_coord_y)
    script_widget[2].set_text("z = %n", hud_player.player_coord_z)
end
```
