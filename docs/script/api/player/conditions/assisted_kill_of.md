---
title: "player.assisted_kill_of"
section: "Script API reference"
path: "docs/script/api/player/conditions/assisted_kill_of.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/conditions/assisted_kill_of.html"
api_kind: "condition"
owner: "player"
signature: "<player>.assisted_kill_of(victim: player) [condition: use in `if`]"
---

# player.assisted_kill_of

**Signature:** `<player>.assisted_kill_of(victim: player) [condition: use in `if`]`  
**Kind:** condition on `player`

**Arguments (structured):**
- `victim` (player)

This function checks whether the context player assisted in killing the argument player. Note that players don't count as "assisting" themselves.

## Arguments

[victim](../../player.md)  
A player that is or was present in the current match.

## Example

``` megalo
alias opt_kill_points   = script_option[0]
alias opt_assist_points = script_option[1]

for each player do
   if current_player.killer_type_is(kill) then
      alias killer = global.player[0]
      alias victim = global.player[1]
      --
      victim = current_player
      killer = current_player.get_killer()
      killer.score += opt_kill_points
      --
      for each player do
         if current_player != victim and current_player.assisted_kill_of(victim) then
            current_player.score += opt_assist_points
         end
      end
   end
end
```

## See also

- [player.killer_type_is](killer_type_is.md)
- [player.try_get_death_damage_mod](../actions/try_get_death_damage_mod.md)
- [player.try_get_death_damage_type](../actions/try_get_death_damage_type.md)
- [player.try_get_killer](../actions/try_get_killer.md)
