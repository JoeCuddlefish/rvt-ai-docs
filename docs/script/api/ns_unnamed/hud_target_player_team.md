---
title: "hud_target_player_team"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/hud_target_player_team.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/ns_unnamed/hud_target_player_team.html"
api_kind: "member"
owner: "unnamed"
signature: "hud_target_player_team : team (read-only)"
aliases: ["hud_target_team", "target_team"]
---

# hud_target_player_team

**Signature:** `hud_target_player_team : team (read-only)`  
**Kind:** member on `unnamed`

Type: [Team](../team.md)

Community reverse-engineering indicates that this value is one of several that can be used with HUD widgets and object waypoints to display different information to each player. When setting a widget or waypoint's text, you would pass this value (or a member variable on it) as a [format string](../format-string.md) parameter. However, while community reverse-engineering indicates that this would refer to the team that [hud_target_player](https://sopitive.github.io/ReachVariantEditor/script/api/unnamed/hud_taret_player.html) belongs to, testing has failed to verify this.

This value is read-only.

## See also

- [current_team](current_team.md)
- [hud_player](hud_player.md)
- [hud_player_team](hud_player_team.md)
- [hud_target_object](hud_target_object.md)
- [hud_target_object_team](hud_target_object_team.md)
- [hud_target_player](hud_target_player.md)
- [neutral_team](neutral_team.md)
- [team](team.md)
