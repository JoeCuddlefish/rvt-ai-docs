---
title: "object.shape_contains"
section: "Script API reference"
path: "docs/script/api/object/conditions/shape_contains.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/conditions/shape_contains.html"
api_kind: "condition"
owner: "object"
signature: "<object>.shape_contains(other: object) [condition: use in `if`]"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "koth_tu", "oddball", "pictionary", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "skeeball", "speedflag", "speedpile", "stockpile", "territories"]
---

# object.shape_contains

**Signature:** `<object>.shape_contains(other: object) [condition: use in `if`]`  
**Kind:** condition on `object`

**Arguments (structured):**
- `other` (object)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function checks whether the context object contains `other`'s pivot point. An object's pivot point is usually its centerpoint or center of mass, but there are exceptions; for example, a Sabre's pivot point is located roughly at the bottom of its landing gear, while a Dice's pivot point is located very slightly off-center on the "six" face.

If `other` is attached to some parent object, then this function tests the parent object's pivot point rather than `other`'s pivot point.

## Arguments

[other](../../object.md)  
An object in the game world.

## Example

``` megalo
--
-- Drain the shields of all players in the hill.
--
for each player do
   if current_hill.shape_contains(current_player.biped) then
      current_player.biped.shields = 0
   end
end
```

## See also

- [object.apply_shape_color_from_player_member](../actions/apply_shape_color_from_player_member.md)
- [object.set_shape](../actions/set_shape.md)
- [object.set_shape_visibility](../actions/set_shape_visibility.md)
