---
title: "player.is_elite"
section: "Script API reference"
path: "docs/script/api/player/conditions/is_elite.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/conditions/is_elite.html"
api_kind: "condition"
owner: "player"
signature: "<player>.is_elite() [condition: use in `if`]"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "juggernaut", "koth_tu", "oddball", "power_slayer", "race", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# player.is_elite

**Signature:** `<player>.is_elite() [condition: use in `if`]`  
**Kind:** condition on `player`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Race](../../../../../examples/gametypes/race.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function checks whether a player should spawn as an Elite based on their team settings and (when relevant) their preferred species. Its result is not affected by a script forcing a player into a biped of a different species.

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

## See also

- [player.is_monitor](is_monitor.md)
- [player.is_spartan](is_spartan.md)
