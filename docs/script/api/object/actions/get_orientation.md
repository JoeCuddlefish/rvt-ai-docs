---
title: "object.get_orientation"
section: "Script API reference"
path: "docs/script/api/object/actions/get_orientation.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/get_orientation.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_orientation() -> number"
returns: "number"
used_in_gametypes: ["rocket_hog_race"]
---

# object.get_orientation

**Signature:** `<object>.get_orientation() -> number`  
**Kind:** action on `object`

**Used in commented gametypes:** [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt)

This function returns a number between 1 and 6 representing an object's overall rotation. The values seem to indicate which side of an object is facing up, i.e. if you were to imagine a cube enclosing the object, the values would each correspond to one side of the cube.

The different values are available in the [orientation enum](../../ns_enums/orientation.md).

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
global.number[0] = current_object.get_orientation()
if global.number[0] != 1 then
   --
   -- object isn't upright
   --
end
```

## Notes

- This function may not work on all object types, or its efficacy may depend on an object's physics. It works on vehicles, but phased-physics objects that have been pre-rotated in Forge seem to always test as being upright.

## See also

- [object.attach_to](attach_to.md)
- [object.copy_rotation_from](copy_rotation_from.md)
- [object.face_toward](face_toward.md)
- [object.get_distance_to](get_distance_to.md)
- [object.get_speed](get_speed.md)
- [object.push_upward](push_upward.md)
