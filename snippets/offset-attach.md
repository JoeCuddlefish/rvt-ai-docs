---
title: "Offset attach (attach in place)"
summary: "Attach an object to another one while keeping its current position, at any angle or variable distance."
author: "EliteCuddlefish"
source: "Discord, Most compact offset_attach() / attach_in_place() script, 2025-12-28"
permission: "own work"
---

# Offset attach (attach in place)

`attach_to` needs constant offsets, so you normally can't say "attach this object exactly where it is now". This places a helper that points at the object, then scales the helper by the measured distance to make up the offset.

**Inputs**

- `basis`: the object to attach to. It needs a shape, because the function only attaches objects inside it.
- `lookat_obj`: the object to attach.

**How to use it**

1. Set `basis` and `lookat_obj`.
2. Call `offset_attach()`. The object now moves with `basis`.
3. To undo it, detach `lookat_obj`, then delete `lookat_obj.helper_obj`.

**Why the numbers work**

The object is attached 100 units from the helper, and the helper is then scaled by the measured distance. A scale of 100 means 100%, so a distance of 250 gives 250% of 100 units, which is exactly 250. Attaching at 100 was Sopitive's suggestion, and removes a multiplication.

**Example use**

EliteCuddlefish's [Move Group of Objects in Forge](https://www.youtube.com/watch?v=Zhl_OhQr7u4) uses this to pick up and move several objects together.

**Notes**

- Each attached object keeps one `sound_emitter_alarm_1` helper alive until you delete it.
- To attach objects that aren't inside the shape of `basis`, remove the `shape_contains` check.
- Pieces whose origin isn't in their middle, such as ramps and tall blocks, can jump to a slightly different place when they're attached: the helper points at the middle, but the distance is measured to the origin. In a simulator, a block with its origin 1 unit off-center moved 1 unit. `make_seat()` in [Join rooms together](join-rooms.md) avoids this by placing a small object on the origin first and pointing at that.

## Code

```megalo
alias helper_obj = allocate object.object -- we attach lookat_obj to this obj, scale it up, and attach to basis to offset attach it appropriately
alias basis = allocate global.object -- this is the obj we're attaching to
alias lookat_obj = allocate global.object -- this is obj we're offset_attaching to basis
alias offset_scale = allocate global.number -- how far we attach obj

function offset_attach()
    if lookat_obj != basis and not lookat_obj.is_of_type(sound_emitter_alarm_1) and basis.shape_contains(lookat_obj) then
        -- place helper object
        lookat_obj.helper_obj = basis.place_between_me_and(lookat_obj, sound_emitter_alarm_1, 0) -- top of alarm is facing lookat_obj
        -- place helper obj at lookat_obj (to account for any origin offset), get offset value, and convert our forge units to scale units
        lookat_obj.helper_obj.attach_to(lookat_obj, 0,0,0, relative)
        lookat_obj.helper_obj.detach()
        offset_scale = basis.get_distance_to(lookat_obj.helper_obj)
        -- attach-offset lookat_obj by attaching to and scaling helper_obj
        lookat_obj.attach_to(lookat_obj.helper_obj, 0,0,100, relative) -- place 100 units above the obj (relative to helper_obj rotation)
        lookat_obj.helper_obj.set_scale(offset_scale)
        lookat_obj.helper_obj.copy_rotation_from(lookat_obj.helper_obj, true) -- update scale
        lookat_obj.helper_obj.attach_to(basis, 0, 0, 0, absolute) -- attach to basis so it moves with (if desired)
    end
end

-- lookat_obj is now effectively attached in place to basis
-- Whenever you're done, just detach lookat_obj and delete lookat_obj.helper_obj
```
