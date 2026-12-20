---
title: "object.remove_weapon"
section: "Script API reference"
path: "docs/script/api/object/actions/remove_weapon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/remove_weapon.html"
api_kind: "action"
owner: "object"
signature: "<object>.remove_weapon(mode, delete: bool)"
used_in_gametypes: ["escalation_slayer", "forge_race", "freeze_tag", "juggernaut", "quarantine", "scarab"]
---

# object.remove_weapon

**Signature:** `<object>.remove_weapon(mode, delete: bool)`  
**Kind:** action on `object`

**Arguments (structured):**
- `mode`
- `delete` (bool)

**Used in commented gametypes:** [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../../examples/gametypes/scarab.txt)

Remove a weapon from a biped.

## Arguments

mode  
One of the following values:

primary  
Remove the biped's primary weapon.

secondary  
Remove the biped's secondary weapon.

[delete](../../bool.md)  
A boolean indicating whether to delete the weapon (`true`) or merely drop it (`false`).

## Example

``` megalo
--
-- Fore all players to be unarmed:
--
for each player do
   current_player.biped.remove_weapon(secondary, true)
   current_player.biped.remove_weapon(primary, true)
end
```

## See also

- [object.add_weapon](add_weapon.md)
- [object.get_carrier](get_carrier.md)
- [object.is_in_use](../conditions/is_in_use.md)
- [object.set_pickup_permissions](set_pickup_permissions.md)
- [object.set_weapon_pickup_priority](set_weapon_pickup_priority.md)
- [player.add_weapon](../../player/actions/add_weapon.md)
- [player.frag_grenades](../../player/accessors/frag_grenades.md)
- [player.get_armor_ability](../../player/actions/get_armor_ability.md)
- [player.get_weapon](../../player/actions/get_weapon.md)
- [player.plasma_grenades](../../player/accessors/plasma_grenades.md)
