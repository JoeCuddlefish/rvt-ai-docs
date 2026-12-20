---
title: "object.copy_rotation_from"
section: "Script API reference"
path: "docs/script/api/object/actions/copy_rotation_from.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/copy_rotation_from.html"
api_kind: "action"
owner: "object"
signature: "<object>.copy_rotation_from(other: object, all_axes: bool)"
used_in_gametypes: ["forge_race", "pictionary", "prop_hunt_revamped", "quarantine", "run_from_joe", "scarab", "speedflag", "speedpile"]
---

# object.copy_rotation_from

**Signature:** `<object>.copy_rotation_from(other: object, all_axes: bool)`  
**Kind:** action on `object`

**Arguments (structured):**
- `other` (object)
- `all_axes` (bool)

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt)

Rotate one object to match another.

## Arguments

[other](../../object.md)  
The object whose rotation should be copied.

[all_axes](../../bool.md)  
A boolean indicating whether to copy all of the other object's axes of rotation (`true`) or just its heading (`false`).

## Example

``` megalo
global.object[0].copy_rotation_from(global.object[1], true)
```

## Notes

- Passing `true` as the boolean argument will perform the rotation without doing any further collision checking or physics. If the object being rotated is physics-simulated, and the rotation causes the object to clip into something else, then it may end up being launched away if something bumps it and updates its physics simulation.

- This function can fail to do anything if it is called on an object that is attached to something else.

## See also

- [object.attach_to](attach_to.md)
- [object.face_toward](face_toward.md)
- [object.get_distance_to](get_distance_to.md)
- [object.get_orientation](get_orientation.md)
- [object.get_speed](get_speed.md)
