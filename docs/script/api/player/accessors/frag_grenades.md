---
title: "player.frag_grenades"
section: "Script API reference"
path: "docs/script/api/player/accessors/frag_grenades.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/accessors/frag_grenades.html"
api_kind: "accessor"
owner: "player"
signature: "<player>.frag_grenades : number"
---

# player.frag_grenades

**Signature:** `<player>.frag_grenades : number`  
**Kind:** accessor on `player`

Type: [Number](../../number.md)

The player's current frag grenade count. The count is capped at 4; attempting to increase it past this number will simply set it to 4 instead.

This accessor supports write access only; you cannot read an existing value.

## Example

``` megalo
for each player do
   current_player.frag_grenades += 1
end
```

## See also

- [object.add_weapon](../../object/actions/add_weapon.md)
- [object.is_in_use](../../object/conditions/is_in_use.md)
- [object.remove_weapon](../../object/actions/remove_weapon.md)
- [object.try_get_carrier](../../object/actions/try_get_carrier.md)
- [player.add_weapon](../actions/add_weapon.md)
- [player.plasma_grenades](plasma_grenades.md)
- [player.try_get_armor_ability](../actions/try_get_armor_ability.md)
- [player.try_get_weapon](../actions/try_get_weapon.md)
