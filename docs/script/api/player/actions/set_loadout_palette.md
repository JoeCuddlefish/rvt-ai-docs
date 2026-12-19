---
title: "player.set_loadout_palette"
section: "Script API reference"
path: "docs/script/api/player/actions/set_loadout_palette.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_loadout_palette.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_loadout_palette(palette)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "race", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# player.set_loadout_palette

**Signature:** `<player>.set_loadout_palette(palette)`  
**Kind:** action on `player`

**Arguments (structured):**
- `palette`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Race](../../../../../examples/gametypes/race.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Sets which loadout palette a player can select loadouts from.

## Arguments

palette  
Any of the following values:

- none
- spartan_tier_1
- spartan_tier_2
- spartan_tier_3
- elite_tier_1
- elite_tier_2
- elite_tier_3

## Example

``` megalo
for each player do
   if current_player.is_elite() then 
      current_player.set_loadout_palette(elite_tier_1)
   alt
      current_player.set_loadout_palette(spartan_tier_1)
   end
end
```
