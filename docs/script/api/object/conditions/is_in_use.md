---
title: "object.is_in_use"
section: "Script API reference"
path: "docs/script/api/object/conditions/is_in_use.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/conditions/is_in_use.html"
api_kind: "condition"
owner: "object"
signature: "<object>.is_in_use() [condition: use in `if`]"
used_in_gametypes: ["alpha_zombies", "ctf_tu", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "koth_tu", "prop_hunt_revamped", "slayer_tu", "territories"]
---

# object.is_in_use

**Signature:** `<object>.is_in_use() [condition: use in `if`]`  
**Kind:** condition on `object`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Check whether this object is an Armor Ability currently being used by a player.

## Example

``` megalo
for each player do
   global.object[0] = current_player.get_armor_ability()
   if global.object[0].is_of_type(armor_lock) and global.object[0].is_in_use() then
      global.object[0].delete()
      game.show_message_to(current_player, none, "don't do that")
   end
end
```

## Notes

- This function doesn't appear to ever actually return `true` when called on the Hologram armor ability.

## See also

- [object.add_weapon](../actions/add_weapon.md)
- [object.get_carrier](../actions/get_carrier.md)
- [object.remove_weapon](../actions/remove_weapon.md)
- [player.add_weapon](../../player/actions/add_weapon.md)
- [player.frag_grenades](../../player/accessors/frag_grenades.md)
- [player.get_armor_ability](../../player/actions/get_armor_ability.md)
- [player.get_weapon](../../player/actions/get_weapon.md)
- [player.plasma_grenades](../../player/accessors/plasma_grenades.md)
