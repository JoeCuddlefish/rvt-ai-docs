---
title: "object.set_invincibility"
section: "Script API reference"
path: "docs/script/api/object/actions/set_invincibility.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_invincibility.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_invincibility(state: number)"
used_in_gametypes: ["assault", "ctf_tu", "forge_race", "freeze_tag", "invasion", "invasion_breakpoint", "invasion_slayer", "power_slayer", "quarantine", "race", "scarab", "slayer_tu", "speedflag", "stockpile"]
---

# object.set_invincibility

**Signature:** `<object>.set_invincibility(state: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `state` (number)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

This function makes an object invulnerable. Invulnerable objects cannot be killed or destroyed by weapons, explosions, physics, Forge-placed level boundaries, a map's built-in level boundaries, or (in the case of bipeds) the destruction of the vehicle they are piloting, or any other form of damage.

## Arguments

[state](../../number.md)  
If this value is non-zero, the object is made invincible.

## Example

``` megalo
for each player do
   current_player.biped.set_invincibility(1)
end
```

## See also

- [object.health](../accessors/health.md)
- [object.kill](kill.md)
- [object.max_health](../accessors/max_health.md)
- [object.max_shields](../accessors/max_shields.md)
- [object.shields](../accessors/shields.md)
