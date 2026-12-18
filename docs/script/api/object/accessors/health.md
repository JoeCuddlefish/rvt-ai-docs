---
title: "object.health"
section: "Script API reference"
path: "docs/script/api/object/accessors/health.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/accessors/health.html"
api_kind: "accessor"
owner: "object"
signature: "<object>.health : number"
---

# object.health

**Signature:** `<object>.health : number`  
**Kind:** accessor on `object`

Type: [Number](../../number.md)

This accessor holds the object's current health. A value of 100 represents 100% health.

This accessor supports read and write access.

## Example

``` megalo
for each player do
   global.number[0] = current_player.biped.health
   if global.number[0] <= 50 then
      current_player.biped.health *= 2
   end
end
```

## See also

- [object.kill](../actions/kill.md)
- [object.max_health](max_health.md)
- [object.max_shields](max_shields.md)
- [object.set_invincibility](../actions/set_invincibility.md)
- [object.shields](shields.md)
