---
title: "player.get_weapon"
section: "Script API reference"
path: "docs/script/api/player/actions/get_weapon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/get_weapon.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_weapon(which) -> object"
returns: "object"
aliases: ["try_get_weapon"]
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "juggernaut", "prop_hunt_revamped", "quarantine", "stockpile"]
---

# player.get_weapon

**Signature:** `<player>.get_weapon(which) -> object`  
**Kind:** action on `player`

**Arguments (structured):**
- `which`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

a.k.a. player.try_get_weapon

This function can be used to access a player's readied or holstered weapon.

When Bungie and 343i use this function, they often manually clear the object variable they are assigning to before calling the function. However, reverse-engineering of the game engine suggests that this is not actually necessary; the game will always properly return a value when this function is called.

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

## Notes

- The alternate name for this function, `try_get_weapon`, is deprecated and originates from the oldest versions of ReachVariantTool. In older versions, the two names existed as part of a precaution that reverse-engineering has established was not actually necessary.

## See also

- [object.add_weapon](../../object/actions/add_weapon.md)
- [object.get_carrier](../../object/actions/get_carrier.md)
- [object.is_in_use](../../object/conditions/is_in_use.md)
- [object.remove_weapon](../../object/actions/remove_weapon.md)
- [object.set_pickup_permissions](../../object/actions/set_pickup_permissions.md)
- [object.set_weapon_pickup_priority](../../object/actions/set_weapon_pickup_priority.md)
- [player.add_weapon](add_weapon.md)
- [player.frag_grenades](../accessors/frag_grenades.md)
- [player.get_armor_ability](get_armor_ability.md)
- [player.plasma_grenades](../accessors/plasma_grenades.md)
