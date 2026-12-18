---
title: "object.shields"
section: "Script API reference"
path: "docs/script/api/object/accessors/shields.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/accessors/shields.html"
api_kind: "accessor"
owner: "object"
signature: "<object>.shields : number"
---

# object.shields

**Signature:** `<object>.shields : number`  
**Kind:** accessor on `object`

Type: [Number](../../number.md)

This accessor holds the object's current shields. A value of 100 represents 100% shields.

This accessor supports read and write access.

## Example

``` megalo
for each player do
   global.number[0] = current_player.biped.shields
   if global.number[0] > 100 then -- the player has overshields
      current_player.biped.shields /= 2
   end
end
```

## See also

- [object.health](health.md)
- [object.kill](../actions/kill.md)
- [object.max_health](max_health.md)
- [object.max_shields](max_shields.md)
- [object.set_invincibility](../actions/set_invincibility.md)
