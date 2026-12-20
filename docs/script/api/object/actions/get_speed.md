---
title: "object.get_speed"
section: "Script API reference"
path: "docs/script/api/object/actions/get_speed.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/get_speed.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_speed() -> number"
returns: "number"
used_in_gametypes: ["quarantine", "race", "rally", "rocket_hog_race", "scarab", "skeeball"]
---

# object.get_speed

**Signature:** `<object>.get_speed() -> number`  
**Kind:** action on `object`

**Used in commented gametypes:** [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt)

This function returns an object's speed, apparently measured in feet per second. Race multiplies the value by 109 and then divides by 100 to convert it to kilometers per hour.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
global.number[0] = current_object.get_speed()
```

## See also

- [object.attach_to](attach_to.md)
- [object.copy_rotation_from](copy_rotation_from.md)
- [object.face_toward](face_toward.md)
- [object.get_distance_to](get_distance_to.md)
- [object.get_orientation](get_orientation.md)
- [object.push_upward](push_upward.md)
