---
title: "hud_target_player"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/hud_target_player.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/ns_unnamed/hud_target_player.html"
api_kind: "member"
owner: "unnamed"
signature: "hud_target_player : player (read-only)"
---

# hud_target_player

**Signature:** `hud_target_player : player (read-only)`  
**Kind:** member on `unnamed`

Type: [Player](../player.md)

Community reverse-engineering indicates that this value is one of several that can be used with HUD widgets and object waypoints to display different information to each player. When setting a widget or waypoint's text, you would pass this value (or a member variable on it) as a [format string](../format-string.md) parameter. However, while community reverse-engineering indicates that this would refer to a "HUD target player" of some kind, testing has failed to determine any specifics.

This value is read-only.

## See also

- [current_player](current_player.md)
- [hud_player](hud_player.md)
- [hud_player_team](hud_player_team.md)
- [hud_target_object](hud_target_object.md)
- [hud_target_object_team](hud_target_object_team.md)
- [hud_target_player_team](hud_target_player_team.md)
- [killer_player](killer_player.md)
