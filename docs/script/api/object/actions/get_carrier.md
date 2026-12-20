---
title: "object.get_carrier"
section: "Script API reference"
path: "docs/script/api/object/actions/get_carrier.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/get_carrier.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_carrier() -> player"
returns: "player"
aliases: ["try_get_carrier"]
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "juggernaut", "oddball", "quarantine", "stockpile"]
---

# object.get_carrier

**Signature:** `<object>.get_carrier() -> player`  
**Kind:** action on `object`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

a.k.a. object.try_get_carrier

When called on a weapon or Armor Ability, this function returns the player carrying the item.

When Bungie and 343i use this function, they often manually clear the player variable they are assigning to before calling the function. However, reverse-engineering of the game engine suggests that this is not actually necessary; the game will always properly return a value when this function is called.

This function returns [player](../../player.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
for each object with label "awful_gun" do
   global.player[0] = current_object.get_carrier()
   if global.player[0] != no_player then
      global.player[0].kill(false)
   end
end
```

## Notes

- If the context object doesn't exist, then this function returns `no_player`. It's safe to call this function without checking whether the object variable you're using is `no_object`.

- The alternate name for this function, `try_get_carrier`, is deprecated and originates from the oldest versions of ReachVariantTool. In older versions, the two names existed as part of a precaution that reverse-engineering has established was not actually necessary.

## See also

- [object.add_weapon](add_weapon.md)
- [object.is_in_use](../conditions/is_in_use.md)
- [object.remove_weapon](remove_weapon.md)
- [object.set_pickup_permissions](set_pickup_permissions.md)
- [object.set_weapon_pickup_priority](set_weapon_pickup_priority.md)
- [player.add_weapon](../../player/actions/add_weapon.md)
- [player.frag_grenades](../../player/accessors/frag_grenades.md)
- [player.get_armor_ability](../../player/actions/get_armor_ability.md)
- [player.get_weapon](../../player/actions/get_weapon.md)
- [player.plasma_grenades](../../player/accessors/plasma_grenades.md)
