---
title: "object.get_device_power"
section: "Script API reference"
path: "docs/script/api/object/actions/get_device_power.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/get_device_power.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_device_power() -> number"
returns: "number"
---

# object.get_device_power

**Signature:** `<object>.get_device_power() -> number`  
**Kind:** action on `object`

Gets the current power level of a device machine.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
global.number[0] = current_object.get_device_power()
```

## See also

- [object.animate_device_position](animate_device_position.md)
- [object.get_device_position](get_device_position.md)
- [object.set_device_actual_position](set_device_actual_position.md)
- [object.set_device_animation_position](set_device_animation_position.md)
- [object.set_device_position](set_device_position.md)
- [object.set_device_power](set_device_power.md)
