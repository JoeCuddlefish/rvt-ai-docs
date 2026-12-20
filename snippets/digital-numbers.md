---
title: "Digital number display"
summary: "Build a seven-segment digit out of Forge blocks that shows each team's score on the map."
author: "EliteCuddlefish"
source: "Discord, 2025-03-30"
permission: "own work"
---

# Digital number display

Builds a digit from seven `block_1x1_flat` objects and hides or shows the segments to match a team's score. Each digit is stored as a 7-bit number, with one bit per segment.

**Setup**

- Create a Forge label called `scoreboard`. Place an object with that label where the digit should go, and set its team to the team whose score it shows. Objects with no team are ignored.
- The object's spawn sequence sets the size of the digit. The digit is centered on the object, which is then deleted.
- The last block also scales any object labelled `scale`. Create that label too, or remove the block.

**Notes**

- EliteCuddlefish uses this in a soccer gametype. The digits update by themselves when a score changes.
- It shows one digit, so scores above 9 appear blank. Two digits need a second label and the score split into tens and units.
- The header counts 9 triggers, 32 conditions and 86 actions, which is a large part of a gametype's script budget.

## Code

```megalo
-- Required: 1 label "scoreboard", 1 object number, 1 global number, 3 global objects
-- This script as is has 9 triggers, 32 conditions, 86 actions

alias obj_scale_nmb = allocate object.number -- for scaling
alias num_part = object.obj_scale_nmb -- this refers to which part of the digital number this obj is (0-6)
alias temp_num0 = allocate global.number -- used for math
alias temp_scale_math = temp_num0
alias part_num = temp_num0
alias part_turned_on = temp_num0

-- Allocates 3 global objects. These are used to create the digital number parts and can be re-used after init.
alias temp_obj = allocate global.object -- actual object parts, can be re-used after init
alias center_obj = allocate global.object -- intermediary object for placing parts, can be re-used after init
alias roll_obj = allocate global.object -- roll object for copying rotation, can be re-used after init


alias part_num = allocate global.number -- can be re-used after init

function get_scale_num() -- this is traditional scaling operation, but made into function so we can easily scale the scoreboard as well
    if current_object.obj_scale_nmb == 0 then 
        temp_scale_math = 100
        current_object.obj_scale_nmb = current_object.spawn_sequence
        if current_object.spawn_sequence < -9 then
            temp_scale_math += 1 
            if current_object.spawn_sequence < -10 then 
                temp_scale_math -= 1 
                current_object.obj_scale_nmb += 101
                current_object.obj_scale_nmb *= 2
                temp_scale_math += 1000
                if current_object.spawn_sequence > -71 then 
                    current_object.obj_scale_nmb *= 2
                    temp_scale_math += -600
                    if current_object.spawn_sequence > -41 then 
                    current_object.obj_scale_nmb *= 3
                    current_object.obj_scale_nmb /= 2
                    temp_scale_math += -1200
                    end
                end
            end
        end
        current_object.obj_scale_nmb *= 10
        current_object.obj_scale_nmb += temp_scale_math
        if current_object.team == team[7] then
            current_object.obj_scale_nmb *= current_object.obj_scale_nmb
        end
    end
end

function make_number_parts() -- this recursive function creates all parts of the digital number (minus center) and attaches them to the center object
    temp_obj = current_object.place_at_me(block_1x1_flat, "scoreboard", none,  0,0,0, none)
    temp_obj.set_scale(current_object.obj_scale_nmb)
    temp_obj.num_part = part_num -- assign part number for bitwise later
    if part_num == 1 or part_num == 2 or part_num == 4 or part_num == 5 then -- upright parts
        temp_obj.copy_rotation_from(roll_obj, true)
    end
    if part_num == 0 then -- top
        temp_obj.attach_to(center_obj, 0, 0, 10, absolute)
    end
    if part_num == 1 then -- top left
        temp_obj.attach_to(center_obj, 0, -5, 5, absolute)
    end
    if part_num == 2 then -- top right
        temp_obj.attach_to(center_obj, 0, 5, 5, absolute)
    end
    if part_num == 3 then -- center (already made)
        temp_obj.delete()
    end
    if part_num == 4 then -- bottom left
        temp_obj.attach_to(center_obj, 0, -5, -5, absolute)
    end
    if part_num == 5 then -- bottom right
        temp_obj.attach_to(center_obj, 0, 5, -5, absolute)
    end
    if part_num == 6 then -- bottom
        temp_obj.attach_to(center_obj, 0, 0, -10, absolute)
    end
    part_num += 1
    if part_num < 7 then
        make_number_parts()
    end
end

on init: do
    for each object with label "scoreboard" do
        if current_object.team != no_team then
            get_scale_num() -- current_object.obj_scale_nmb is scale var
             -- create center obj, each other part of our digital number, scale appropriately, attach to center obj in correct position, then scale center obj
            center_obj = current_object.place_at_me(block_1x1_flat, "scoreboard", none,  0,0,0, none)
            center_obj.face_toward(center_obj, 0, 1, 0) -- rotates 90deg, let's us skip roll stuff later
            center_obj.num_part = 3 -- assign part number for bitwise later
            center_obj.attach_to(current_object, 0, 0, 0, absolute) -- to get exacat positioning
            center_obj.detach()
            roll_obj = current_object.place_between_me_and(current_object, block_1x1_flat, 0) -- creates object in roll position purely for rotation reference
            part_num = 0 -- this number goes 0 up to 6 to create the parts
            make_number_parts()
            roll_obj.delete() -- no longer needed
            center_obj.set_scale(current_object.obj_scale_nmb) -- scale this obj last, which scales the whol digit appropriately
            center_obj.copy_rotation_from(current_object, true)
            center_obj.team = current_object.team -- keep the same team as the original scoreboard object
            current_object.delete() -- no longer needed
            for each object with label "scoreboard" do
                if current_object.team == no_team then -- get all new scoreboard objects, assign proper team, and detach
                    current_object.team = center_obj.team
                    current_object.detach()
                end
            end
        end
    end
end

for each team do
    alias bin_num = allocate temporary number
    bin_num = 0
    -- the following are binary representations for which digitial number part needs turned on for the corresponding number
    if current_team.score == 0 then
        bin_num ^= 0b1110111
    end
    if current_team.score == 1 then
        bin_num ^= 0b0010010
    end
    if current_team.score == 2 then
        bin_num ^= 0b1011101
    end
    if current_team.score == 3 then
        bin_num ^= 0b1011011
    end
    if current_team.score == 4 then
        bin_num ^= 0b0111010
    end
    if current_team.score == 5 then
        bin_num ^= 0b1101011
    end
    if current_team.score == 6 then
        bin_num ^= 0b1101111
    end
    if current_team.score == 7 then
        bin_num ^= 0b1010010
    end
    if current_team.score == 8 then
        bin_num ^= 0b1111111
    end
    if current_team.score == 9 then
        bin_num ^= 0b1111011
    end

    for each object with label "scoreboard" do
        if current_object.team == current_team then
            current_object.set_hidden(true) -- set all hidden initially
            part_turned_on = bin_num -- get binary number for current score
            part_turned_on >>= current_object.num_part -- shift right by part number to get correct bit in right-most position
            part_turned_on &= 0b0000001 -- isolate the right-most bit to see if we need to make this part visible
            if part_turned_on == 1 then
                current_object.set_hidden(false)
            end
        end
    end
end

for each object with label "scale" do
    get_scale_num()
    current_object.set_scale(current_object.obj_scale_nmb)
    current_object.copy_rotation_from(current_object, false)
end
```
