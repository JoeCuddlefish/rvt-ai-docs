---
title: "player.try_get_weapon"
section: "Script API reference"
path: "docs/script/api/player/actions/try_get_weapon.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/try_get_weapon.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_weapon(which) -> object"
returns: "object"
aliases: ["try_get_weapon"]
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "freeze_tag", "juggernaut", "stockpile"]
---

# player.try_get_weapon

**Signature:** `<player>.get_weapon(which) -> object`  
**Kind:** action on `player`

**Arguments (structured):**
- `which`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

a.k.a. player.get_weapon

This function can be used to access a player's readied or holstered weapon.

When Bungie and 343i use this function, they often manually clear the object variable they are assigning to before calling the function. That functionality is automated in this Megalo dialect: calling the function with the name `get_weapon` will compile in an assignment to `no_object` before the call, while calling the function with the name `try_get_weapon` will not.

This function returns [object](../../object.md). Calling this function without storing its return value in a variable is an error.

## Arguments

which  
Any one of the following values

primary  
The weapon that the player is currently using

secondary  
The weapon that the player has holstered.

## Example

``` megalo
--
-- Delete the player's weapon if it is not a Gravity Hammer:
--
for each player do
   global.object[0] = current_player.get_weapon(secondary)
   if not global.object[0].is_of_type(gravity_hammer) then
      global.object[0].delete()
   end
   global.object[0] = current_player.get_weapon(primary)
   if not global.object[0].is_of_type(gravity_hammer) then
      global.object[0].delete()
   end
end
```

## See also

- [object.add_weapon](../../object/actions/add_weapon.md)
- [object.is_in_use](../../object/conditions/is_in_use.md)
- [object.remove_weapon](../../object/actions/remove_weapon.md)
- [object.set_pickup_permissions](../../object/actions/set_pickup_permissions.md)
- [object.set_weapon_pickup_priority](../../object/actions/set_weapon_pickup_priority.md)
- [object.try_get_carrier](../../object/actions/try_get_carrier.md)
- [player.add_weapon](add_weapon.md)
- [player.frag_grenades](../accessors/frag_grenades.md)
- [player.plasma_grenades](../accessors/plasma_grenades.md)
- [player.try_get_armor_ability](try_get_armor_ability.md)
