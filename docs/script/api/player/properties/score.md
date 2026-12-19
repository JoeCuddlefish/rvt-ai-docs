---
title: "player.score"
section: "Script API reference"
path: "docs/script/api/player/properties/score.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/properties/score.html"
api_kind: "property"
owner: "player"
signature: "<player>.score : number"
---

# player.score

**Signature:** `<player>.score : number`  
**Kind:** property on `player`

Type: [Number](../../number.md)

The player's current score. The value is capped at 30,000; attempting to increase it past 30,000 will simply set it to 30,000.

Player scores cannot hold values outside the range \[-32,768, 32,767\].

## Example

``` megalo
--
-- Award a player one point for every frame they spend alive:
--
for each player do
   if current_player.biped != no_object then
      --
      -- If the player has a biped on the map, then they must be alive.
      --
      current_player.score += 1
   end
end
```

## See also

- [player.get_scoreboard_pos](../actions/get_scoreboard_pos.md)
- [player.get_spree_count](../actions/get_spree_count.md)
- [player.script_stat](script_stat.md)
- [team.get_scoreboard_pos](../../team/actions/get_scoreboard_pos.md)
- [team.score](../../team/properties/score.md)
