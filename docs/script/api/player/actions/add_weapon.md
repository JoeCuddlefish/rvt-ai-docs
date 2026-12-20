---
title: "player.add_weapon"
section: "Script API reference"
path: "docs/script/api/player/actions/add_weapon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/add_weapon.html"
api_kind: "action"
owner: "player"
signature: "<player>.add_weapon(weapon: object)"
used_in_gametypes: ["escalation_slayer", "forge_race", "freeze_tag", "juggernaut", "prop_hunt_revamped", "quarantine"]
---

# player.add_weapon

**Signature:** `<player>.add_weapon(weapon: object)`  
**Kind:** action on `player`

**Arguments (structured):**
- `weapon` (object)

**Used in commented gametypes:** [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt)

Give a weapon to a player.

## Arguments

[weapon](../../object.md)  
An object in the game world.

## Example

``` megalo
global.player[0].add_weapon(global.object[0])
```

## Notes

- Remember that this function works differently from `object.add_weapon`: the object function takes an object type and spawns a new weapon; while the player function takes an existing weapon object.

## See also

- [object.add_weapon](../../object/actions/add_weapon.md)
- [object.get_carrier](../../object/actions/get_carrier.md)
- [object.is_in_use](../../object/conditions/is_in_use.md)
- [object.remove_weapon](../../object/actions/remove_weapon.md)
- [player.frag_grenades](../accessors/frag_grenades.md)
- [player.get_armor_ability](get_armor_ability.md)
- [player.get_weapon](get_weapon.md)
- [player.plasma_grenades](../accessors/plasma_grenades.md)
