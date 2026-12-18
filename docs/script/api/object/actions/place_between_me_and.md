---
title: "object.place_between_me_and"
section: "Script API reference"
path: "docs/script/api/object/actions/place_between_me_and.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/actions/place_between_me_and.html"
api_kind: "action"
owner: "object"
signature: "<object>.place_between_me_and(other: object, type: object-type, radius: number) -> object"
returns: "object"
used_in_gametypes: ["scarab"]
---

# object.place_between_me_and

**Signature:** `<object>.place_between_me_and(other: object, type: object-type, radius: number) -> object`  
**Kind:** action on `object`

**Arguments (structured):**
- `other` (object)
- `type` (object-type)
- `radius` (number)

**Used in commented gametypes:** [Scarab](../../../../../examples/gametypes/scarab.txt)

Spawn a new object between this object and another.

This function returns [object](../../object.md).

## Arguments

[other](../../object.md)  
The other object to use as a basis.

[type](../../object-type.md)  
A type of object that can exist in the game world.

[radius](../../number.md)  
The radius the object is allowed to spawn near the target object.

## Example

``` megalo
global.object[0] = global.object[1].place_between_me_and(global.object[2], skull, 0)
```

## Notes

- Unlike [object.place_at_me](place_at_me.md), this function appears to spawn objects exactly in place, provided they aren't solid or obstructed. It will also place an object "looking" straight upward.

## See also

- [object.delete](delete.md)
- [object.kill](kill.md)
- [object.place_at_me](place_at_me.md)
- [object.set_garbage_collection_disabled](set_garbage_collection_disabled.md)
