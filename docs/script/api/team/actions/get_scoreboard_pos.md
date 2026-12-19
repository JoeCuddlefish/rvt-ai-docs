---
title: "team.get_scoreboard_pos"
section: "Script API reference"
path: "docs/script/api/team/actions/get_scoreboard_pos.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/actions/get_scoreboard_pos.html"
api_kind: "action"
owner: "team"
signature: "<team>.get_scoreboard_pos() -> number"
returns: "number"
used_in_gametypes: ["escalation_slayer", "race", "slayer", "slayer_tu", "stockpile"]
---

# team.get_scoreboard_pos

**Signature:** `<team>.get_scoreboard_pos() -> number`  
**Kind:** action on `team`

**Used in commented gametypes:** [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Race](../../../../../examples/gametypes/race.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

This function returns a team's position on the scoreboard. A value of 1 represents 1st place, while a value of 0 results if the function is called on `no_player`.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
alias leader = global.team[0]

for each team do
   leader = no_team
   global.number[0] = current_team.get_scoreboard_pos()
   if global.number[0] == 1 then
      leader = current_team
   end
end
```

## See also

- [player.get_scoreboard_pos](../../player/actions/get_scoreboard_pos.md)
- [player.get_spree_count](../../player/actions/get_spree_count.md)
- [player.score](../../player/properties/score.md)
- [player.script_stat](../../player/properties/script_stat.md)
- [team.score](../properties/score.md)
