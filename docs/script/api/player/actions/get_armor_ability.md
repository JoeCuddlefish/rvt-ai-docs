---
title: "player.get_armor_ability"
section: "Script API reference"
path: "docs/script/api/player/actions/get_armor_ability.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/get_armor_ability.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_armor_ability() -> object"
returns: "object"
aliases: ["try_get_armor_ability"]
used_in_gametypes: ["alpha_zombies", "ctf_tu", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "koth_tu", "prop_hunt_revamped", "slayer_tu", "territories"]
---

# player.get_armor_ability

**Signature:** `<player>.get_armor_ability() -> object`  
**Kind:** action on `player`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.try_get_armor_ability

This function can be used to access a player's readied or holstered weapon.

When Bungie and 343i use this function, they often manually clear the object variable they are assigning to before calling the function. However, reverse-engineering of the game engine suggests that this is not actually necessary; the game will always properly return a value when this function is called.

This function returns [object](../../object.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
--
-- Don't allow players to use Armor Lock:
--
for each player do
   global.object[0] = current_player.get_armor_ability()
   if global.object[0].is_of_type(armor_lock) and global.object[0].is_in_use() then
      global.object[0].delete()
      game.show_message_to(current_player, none, "nope")
   end
end
```

## Notes

- The alternate name for this function, `try_get_armor_ability`, is deprecated and originates from the oldest versions of ReachVariantTool. In older versions, the two names existed as part of a precaution that reverse-engineering has established was not actually necessary.

## See also

- [object.add_weapon](../../object/actions/add_weapon.md)
- [object.get_carrier](../../object/actions/get_carrier.md)
- [object.is_in_use](../../object/conditions/is_in_use.md)
- [object.remove_weapon](../../object/actions/remove_weapon.md)
- [player.add_weapon](add_weapon.md)
- [player.frag_grenades](../accessors/frag_grenades.md)
- [player.get_weapon](get_weapon.md)
- [player.plasma_grenades](../accessors/plasma_grenades.md)
