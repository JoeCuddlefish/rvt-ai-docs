---
title: "game.symmetry"
section: "Script API reference"
path: "docs/script/api/ns_game/symmetry.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/symmetry.html"
api_kind: "member"
owner: "game"
signature: "game.symmetry : number"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "speedflag", "territories"]
---

# game.symmetry

**Signature:** `game.symmetry : number`  
**Kind:** member on `game`

**Used in commented gametypes:** [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../examples/gametypes/invasion_slayer.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Number](../number.md)

This value indicates whether the current match is symmetric (1) or asymmetric (0). This value can be changed, but only during a "pre-game" trigger.

## Example

``` megalo
-- Code taken from CTF TU:

enum sides
   multi
   one
   neutral
   three
end

alias opt_symmetry = script_option[0]

on pregame: do
   game.symmetry = 1
   if opt_sides == sides.one then 
      game.symmetry = 0
   end
end
```

## See also

- [game.symmetry_get](symmetry_get.md)
