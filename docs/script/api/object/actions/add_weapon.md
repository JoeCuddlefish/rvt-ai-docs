---
title: "object.add_weapon"
section: "Script API reference"
path: "docs/script/api/object/actions/add_weapon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/add_weapon.html"
api_kind: "action"
owner: "object"
signature: "<object>.add_weapon(weapon: object-type, mode)"
used_in_gametypes: ["escalation_slayer", "forge_race", "freeze_tag", "juggernaut", "prop_hunt_revamped", "quarantine"]
---

# object.add_weapon

**Signature:** `<object>.add_weapon(weapon: object-type, mode)`  
**Kind:** action on `object`

**Arguments (structured):**
- `weapon` (object-type)
- `mode`

**Used in commented gametypes:** [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt)

This function attempts to create a new weapon of the desired type, and give it to the biped that the function is called on. If that biped is already carrying two weapons, then the function will fail, and no new weapon will be created. Similarly, the function doesn't seem to do anything when called on something that is not a biped.

## Arguments

[weapon](../../object-type.md)  
A type of object that can exist in the game world.

mode  
One of the following values:

primary  
Attempts to give the weapon to the biped. If successful, then any weapon the biped was already holding will be holstered, and the new weapon will be switched into their hands.

secondary  
Attempts to give the weapon to the biped.

force  
Forcibly adds the weapon to the biped and switches them to use it.

## Example

``` megalo
global.object[0].add_weapon(assault_rifle, force)
```

## Notes

- If the biped is player-controlled and the player's Weapon Pickup trait is set to Disabled, then you must use the "force" mode to add the weapon.

- Remember that this function works differently from `player.add_weapon`: the object function takes an object type and spawns a new weapon; while the player function takes an existing weapon object.

## See also

- [object.get_carrier](get_carrier.md)
- [object.is_in_use](../conditions/is_in_use.md)
- [object.remove_weapon](remove_weapon.md)
- [object.set_pickup_permissions](set_pickup_permissions.md)
- [object.set_weapon_pickup_priority](set_weapon_pickup_priority.md)
- [player.add_weapon](../../player/actions/add_weapon.md)
- [player.frag_grenades](../../player/accessors/frag_grenades.md)
- [player.get_armor_ability](../../player/actions/get_armor_ability.md)
- [player.get_weapon](../../player/actions/get_weapon.md)
- [player.plasma_grenades](../../player/accessors/plasma_grenades.md)
