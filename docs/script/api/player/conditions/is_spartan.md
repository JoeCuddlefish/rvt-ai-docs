---
title: "player.is_spartan"
section: "Script API reference"
path: "docs/script/api/player/conditions/is_spartan.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/conditions/is_spartan.html"
api_kind: "condition"
owner: "player"
signature: "<player>.is_spartan() [condition: use in `if`]"
---

# player.is_spartan

**Signature:** `<player>.is_spartan() [condition: use in `if`]`  
**Kind:** condition on `player`

This function checks whether a player should spawn as a Spartan based on their team settings and (when relevant) their preferred species. Its result is not affected by a script forcing a player into a biped of a different species.

## Example

``` megalo
for each player do
   if current_player.is_spartan() then 
      current_player.set_loadout_palette(spartan_tier_1)
   alt
      current_player.set_loadout_palette(elite_tier_1)
   end
end
```

## See also

- [player.is_elite](is_elite.md)
- [player.is_monitor](is_monitor.md)
