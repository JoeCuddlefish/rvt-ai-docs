---
title: "object.set_shape_visibility"
section: "Script API reference"
path: "docs/script/api/object/actions/set_shape_visibility.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_shape_visibility.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_shape_visibility(who: player-set)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "koth_tu", "pictionary", "quarantine", "race", "rally", "rocket_hog_race", "scarab", "speedflag", "speedpile", "stockpile", "territories"]
---

# object.set_shape_visibility

**Signature:** `<object>.set_shape_visibility(who: player-set)`  
**Kind:** action on `object`

**Arguments (structured):**
- `who` (player-set)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Adjust which players can see an object's shape boundary.

## Arguments

[who](../../player-set.md)  
A group of players.

## Example

``` megalo
for each object with label "territory" do
   current_object.set_shape_visibility(everyone)
end
```

## Notes

- You cannot make spherical shapes visible. Spherical shapes are only available via scripting, not in Forge, and the game apparently has no code to display them.

## See also

- [object.apply_shape_color_from_player_member](apply_shape_color_from_player_member.md)
- [object.set_progress_bar](set_progress_bar.md)
- [object.set_shape](set_shape.md)
- [object.shape_contains](../conditions/shape_contains.md)
