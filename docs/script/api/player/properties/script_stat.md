---
title: "player.script_stat[ n ]"
section: "Script API reference"
path: "docs/script/api/player/properties/script_stat.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/properties/script_stat.html"
api_kind: "property"
owner: "player"
signature: "<player>.script_stat[n] : number"
---

# player.script_stat\[`n`\]

**Signature:** `<player>.script_stat[n] : number`  
**Kind:** property on `player`

Type: [Number](../../number.md)

This member allows you to access the values of script-defined Post-Game Carnage Report stats on a per-player basis. Stats can be read or modified. Their values persist between rounds, making them a useful way to persist state between rounds.

Scripted stats cannot hold values outside the range \[-32,768, 32,767\].

## Example

``` megalo
for each player do
   current_player.script_stat[3] += 5
end
```

## See also

- [player.get_scoreboard_pos](../actions/get_scoreboard_pos.md)
- [player.get_spree_count](../actions/get_spree_count.md)
- [player.score](score.md)
- [team.get_scoreboard_pos](../../team/actions/get_scoreboard_pos.md)
- [team.score](../../team/properties/score.md)
- [team.script_stat](../../team/properties/script_stat.md)
