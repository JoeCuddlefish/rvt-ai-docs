---
title: "object.set_device_position"
section: "Script API reference"
path: "docs/script/api/object/actions/set_device_position.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_device_position.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_device_position(position: number)"
used_in_gametypes: ["invasion", "invasion_breakpoint", "invasion_slayer"]
---

# object.set_device_position

**Signature:** `<object>.set_device_position(position: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `position` (number)

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt)

Sets the current position level of a device machine.

## Arguments

[position](../../number.md)  
A numeric constant or variable.

## Example

``` megalo
current_object.set_device_position(100)
```

## See also

- [object.animate_device_position](animate_device_position.md)
- [object.get_device_position](get_device_position.md)
- [object.get_device_power](get_device_power.md)
- [object.set_device_actual_position](set_device_actual_position.md)
- [object.set_device_animation_position](set_device_animation_position.md)
- [object.set_device_power](set_device_power.md)
