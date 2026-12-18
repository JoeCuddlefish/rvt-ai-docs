---
title: "object.try_get_carrier"
section: "Script API reference"
path: "docs/script/api/object/actions/try_get_carrier.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/actions/try_get_carrier.html"
api_kind: "action"
owner: "object"
signature: "<object>.get_carrier() -> player"
returns: "player"
aliases: ["try_get_carrier"]
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "juggernaut", "oddball", "stockpile"]
---

# object.try_get_carrier

**Signature:** `<object>.get_carrier() -> player`  
**Kind:** action on `object`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

a.k.a. object.get_carrier

When called on a weapon or Armor Ability, this function returns the player carrying the item.

When Bungie and 343i use this function, they often manually clear the player variable they are assigning to before calling the function. That functionality is automated in this Megalo dialect: calling the function with the name `get_carrier` will compile in an assignment to `no_player` before the call, while calling the function with the name `try_get_carrier` will not.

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

## See also

- [object.add_weapon](add_weapon.md)
- [object.is_in_use](../conditions/is_in_use.md)
- [object.remove_weapon](remove_weapon.md)
- [object.set_pickup_permissions](set_pickup_permissions.md)
- [object.set_weapon_pickup_priority](set_weapon_pickup_priority.md)
- [player.add_weapon](../../player/actions/add_weapon.md)
- [player.frag_grenades](../../player/accessors/frag_grenades.md)
- [player.plasma_grenades](../../player/accessors/plasma_grenades.md)
- [player.try_get_armor_ability](../../player/actions/try_get_armor_ability.md)
- [player.try_get_weapon](../../player/actions/try_get_weapon.md)
