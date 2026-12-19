---
title: "player.get_scoreboard_pos"
section: "Script API reference"
path: "docs/script/api/player/actions/get_scoreboard_pos.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/get_scoreboard_pos.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_scoreboard_pos() -> number"
returns: "number"
used_in_gametypes: ["escalation_slayer", "race", "slayer", "slayer_tu", "stockpile"]
---

# player.get_scoreboard_pos

**Signature:** `<player>.get_scoreboard_pos() -> number`  
**Kind:** action on `player`

**Used in commented gametypes:** [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Race](../../../../../examples/gametypes/race.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

This function returns a player's position on the scoreboard. A value of 1 represents 1st place, while a value of 0 results if the function is called on `no_player`.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
alias leader_traits = script_traits[0]

for each player do
   global.number[0] = current_player.get_scoreboard_pos()
   if global.number[0] == 1 then
      current_player.apply_traits(leader_traits)
   end
end
```

## See also

- [player.get_spree_count](get_spree_count.md)
- [player.score](../properties/score.md)
- [player.script_stat](../properties/script_stat.md)
- [team.get_scoreboard_pos](../../team/actions/get_scoreboard_pos.md)
- [team.score](../../team/properties/score.md)
