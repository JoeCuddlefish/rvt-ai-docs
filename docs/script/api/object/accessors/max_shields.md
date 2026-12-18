---
title: "object.max_shields"
section: "Script API reference"
path: "docs/script/api/object/accessors/max_shields.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/accessors/max_shields.html"
api_kind: "accessor"
owner: "object"
signature: "<object>.max_shields : number"
---

# object.max_shields

**Signature:** `<object>.max_shields : number`  
**Kind:** accessor on `object`

Type: [Number](../../number.md)

This accessor can be used to set an object's maximum shields.

This accessor supports write access only; you cannot read an existing value.

## Example

``` megalo
for each player do
   current_player.biped.max_shields = 50
end
```

## See also

- [object.health](health.md)
- [object.kill](../actions/kill.md)
- [object.max_health](max_health.md)
- [object.set_invincibility](../actions/set_invincibility.md)
- [object.shields](shields.md)
