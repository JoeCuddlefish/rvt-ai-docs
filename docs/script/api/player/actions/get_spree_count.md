---
title: "player.get_spree_count"
section: "Script API reference"
path: "docs/script/api/player/actions/get_spree_count.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/get_spree_count.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_spree_count() -> number"
returns: "number"
used_in_gametypes: ["invasion_slayer", "power_slayer", "slayer", "slayer_tu"]
---

# player.get_spree_count

**Signature:** `<player>.get_spree_count() -> number`  
**Kind:** action on `player`

**Used in commented gametypes:** [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

This function returns the number of players that the context player has killed without dying.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
alias opt_kill_points = script_option[1]
alias opt_spree_bonus = script_option[0]

for each player do
   if current_player.killer_type_is(kill) then
      alias killer = global.player[0]
      --
      killer = current_player.get_killer()
      killer.score += opt_kill_points
      global.number[0]  = killer.get_spree_count()
      global.number[0] %= 5
      if global.number[0] == 0 then
         --
         -- This is the player's 5th, 10th, 15th, etc., kill.
         --
         killer.score += opt_spree_bonus
      end
   end
end
```

## See also

- [player.get_scoreboard_pos](get_scoreboard_pos.md)
- [player.score](../properties/score.md)
- [player.script_stat](../properties/script_stat.md)
- [team.get_scoreboard_pos](../../team/actions/get_scoreboard_pos.md)
- [team.score](../../team/properties/score.md)
