---
title: "object.get_device_position"
section: "Script API reference"
path: "docs/script/api/object/actions/get_device_position.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/get_device_position.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_device_position() -> number"
returns: "number"
---

# object.get_device_position

**Signature:** `<object>.get_device_position() -> number`  
**Kind:** action on `object`

Gets the current position level of a device machine.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
global.number[0] = current_object.get_device_position()
```

## See also

- [object.animate_device_position](animate_device_position.md)
- [object.get_device_power](get_device_power.md)
- [object.set_device_actual_position](set_device_actual_position.md)
- [object.set_device_animation_position](set_device_animation_position.md)
- [object.set_device_position](set_device_position.md)
- [object.set_device_power](set_device_power.md)
