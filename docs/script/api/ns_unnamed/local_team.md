---
title: "local_team"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/local_team.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/local_team.html"
api_kind: "member"
owner: "unnamed"
signature: "local_team : team (read-only)"
aliases: ["hud_player_team"]
---

# local_team

**Signature:** `local_team : team (read-only)`  
**Kind:** member on `unnamed`

a.k.a. hud_player_teamType: [Team](../team.md)

This is the team to which the [local player](local_player.md) belongs. This value can be passed to HUD widgets as part of a [format string](../format-string.md) to display information about the team.

This value is read-only.

## Example

``` megalo
alias owned_vehicle_count = team.number[0]

for each player do
   script_widget[0].set_text("Your team has %n vehicles.", local_team.owned_vehicle_count)
end
```

## See also

- [current_team](current_team.md)
- [hud_target_object](hud_target_object.md)
- [hud_target_player](hud_target_player.md)
- [local_player](local_player.md)
- [neutral_team](neutral_team.md)
- [target_team](target_team.md)
- [team](team.md)
