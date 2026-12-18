---
title: "hud_target_object_team"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/hud_target_object_team.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/ns_unnamed/hud_target_object_team.html"
api_kind: "member"
owner: "unnamed"
signature: "hud_target_object_team : team (read-only)"
---

# hud_target_object_team

**Signature:** `hud_target_object_team : team (read-only)`  
**Kind:** member on `unnamed`

Type: [Team](../team.md)

Community testing indicates that this value is one of several that can be used with HUD widgets and object waypoints to display different information to each player. When setting a widget or waypoint's text, you would pass this value (or a member variable on it) as a [format string](../format-string.md) parameter. Testing suggests that this refers to the owner team for [hud_target_object](https://sopitive.github.io/ReachVariantEditor/script/api/unnamed/hud_target_object.html)'s owner team.

These values would be useful for UI code. Consider, for example, a situation where you want to put a waypoint on an object, and have that object display the value of `<self>.team.number[0]` as the waypoint's text. There wouldn't be any way to pass that unless you could write something like `hud_target_object_team.number[0]` into the format string.

## See also

- [current_team](current_team.md)
- [hud_player](hud_player.md)
- [hud_player_team](hud_player_team.md)
- [hud_target_object](hud_target_object.md)
- [hud_target_player](hud_target_player.md)
- [hud_target_player_team](hud_target_player_team.md)
- [neutral_team](neutral_team.md)
- [team](team.md)
