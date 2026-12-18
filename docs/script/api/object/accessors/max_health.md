---
title: "object.max_health"
section: "Script API reference"
path: "docs/script/api/object/accessors/max_health.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/accessors/max_health.html"
api_kind: "accessor"
owner: "object"
signature: "<object>.max_health : number"
---

# object.max_health

**Signature:** `<object>.max_health : number`  
**Kind:** accessor on `object`

Type: [Number](../../number.md)

This accessor can be used to set an object's maximum health.

This accessor supports write access only; you cannot read an existing value.

## Example

``` megalo
for each player do
   current_player.biped.max_health = 50
end
```

## See also

- [object.health](health.md)
- [object.kill](../actions/kill.md)
- [object.max_shields](max_shields.md)
- [object.set_invincibility](../actions/set_invincibility.md)
- [object.shields](shields.md)
