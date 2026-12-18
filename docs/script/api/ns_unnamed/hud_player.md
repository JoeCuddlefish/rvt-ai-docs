---
title: "hud_player"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/hud_player.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/ns_unnamed/hud_player.html"
api_kind: "member"
owner: "unnamed"
signature: "local_player : player (read-only)"
aliases: ["hud_player"]
---

# hud_player

**Signature:** `local_player : player (read-only)`  
**Kind:** member on `unnamed`

Type: [Player](../player.md)

This value can be used with HUD widgets and object waypoints to display different information for each player. It refers to the player that the widget or waypoint is being shown to.

This value is read-only.

## Example

``` megalo
alias speed_raw = player.number[0]
alias speed_kph = player.number[1]
declare player.speed_raw with network priority local
declare player.speed_kph with network priority local
--
-- Allow each player to see how fast they're moving.
--
for each player do
   script_widget[0].set_text("%n KPH", hud_player.speed_kph)
end
on local: for each player do
   current_player.speed_raw = current_player.biped.get_speed()
   current_player.speed_kph = current_player.speed_raw
   current_player.speed_kph *= 109
   current_player.speed_kph /= 100 -- to KPH
end
```

## See also

- [current_player](current_player.md)
- [hud_player_team](hud_player_team.md)
- [hud_target_object](hud_target_object.md)
- [hud_target_object_team](hud_target_object_team.md)
- [hud_target_player](hud_target_player.md)
- [hud_target_player_team](hud_target_player_team.md)
- [killer_player](killer_player.md)
