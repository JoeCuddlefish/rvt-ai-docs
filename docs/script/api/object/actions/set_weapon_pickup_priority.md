---
title: "object.set_weapon_pickup_priority"
section: "Script API reference"
path: "docs/script/api/object/actions/set_weapon_pickup_priority.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/actions/set_weapon_pickup_priority.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_weapon_pickup_priority(priority)"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "oddball", "stockpile"]
---

# object.set_weapon_pickup_priority

**Signature:** `<object>.set_weapon_pickup_priority(priority)`  
**Kind:** action on `object`

**Arguments (structured):**
- `priority`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

If this function is called on a weapon, then it modifies how players pick up the weapon: you can require that players hold a button down to pick up the weapon (as is normal for most playable weapons), or make them pick the weapon up automatically when they come into contact with it.

This function does nothing when called on something that isn't a weapon. Sadly, you can't make grenades hold-to-pick-up or anything wacky like that.

## Arguments

priority  
One of the following values:

normal  
The weapon's pickup behavior is not modified.

high  
If this weapon is lying in a pile of weapons, and the player attempts to pick up a weapon from the pile, the game will preferto have them pick up this weapon. Good for objective items.

In versions of ReachVariantTool before 2.1.7, this value was called `hold_action`.

automatic  
Players automatically pick up the weapon when they come into contact with it.

## Example

``` megalo
current_object.set_weapon_pickup_priority(automatic)
```

## Notes

- Flags, bombs, and skulls are weapons and so can be used with this member function. The data cores and power cores used in Invasion are similar weapons.

## See also

- [object.add_weapon](add_weapon.md)
- [object.remove_weapon](remove_weapon.md)
- [object.set_pickup_permissions](set_pickup_permissions.md)
- [object.try_get_carrier](try_get_carrier.md)
- [player.try_get_weapon](../../player/actions/try_get_weapon.md)
