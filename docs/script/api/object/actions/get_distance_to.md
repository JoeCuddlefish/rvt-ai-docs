---
title: "object.get_distance_to"
section: "Script API reference"
path: "docs/script/api/object/actions/get_distance_to.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/get_distance_to.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_distance_to(other: object) -> number"
returns: "number"
used_in_gametypes: ["ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "scarab", "slayer", "slayer_tu", "speedflag", "stockpile"]
---

# object.get_distance_to

**Signature:** `<object>.get_distance_to(other: object) -> number`  
**Kind:** action on `object`

**Arguments (structured):**
- `other` (object)

**Used in commented gametypes:** [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

This function returns the distance between the context object and the object supplied as an argument. The distance is measured in tenths of Forge units, i.e. a value of 10 represents 1.0 units in Forge.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Arguments

[other](../../object.md)  
An object in the game world.

## Example

``` megalo
global.number[0] = current_object.get_distance_to(global.object[0])
if global.number[0] < 10 then
   --
   -- The objects are close!
   --
end
```

## Notes

- If this function is called on a non-existent object, or passed a non-existent object as an argument, then it returns zero. In all other cases, the value it returns will be at least 1, because it rounds up.

## See also

- [object.attach_to](attach_to.md)
- [object.copy_rotation_from](copy_rotation_from.md)
- [object.face_toward](face_toward.md)
- [object.get_orientation](get_orientation.md)
- [object.get_speed](get_speed.md)
