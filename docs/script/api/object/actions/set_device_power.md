---
title: "object.set_device_power"
section: "Script API reference"
path: "docs/script/api/object/actions/set_device_power.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_device_power.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_device_power(power: number)"
used_in_gametypes: ["invasion"]
---

# object.set_device_power

**Signature:** `<object>.set_device_power(power: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `power` (number)

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt)

Sets the current power level of a device machine.

## Arguments

[power](../../number.md)  
A numeric constant or variable.

## Example

``` megalo
current_object.set_device_power(100)
```

## See also

- [object.animate_device_position](animate_device_position.md)
- [object.get_device_position](get_device_position.md)
- [object.get_device_power](get_device_power.md)
- [object.set_device_actual_position](set_device_actual_position.md)
- [object.set_device_animation_position](set_device_animation_position.md)
- [object.set_device_position](set_device_position.md)
