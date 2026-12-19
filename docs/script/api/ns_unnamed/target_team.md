---
title: "target_team"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/target_team.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/target_team.html"
api_kind: "member"
owner: "unnamed"
signature: "target_team : team (read-only)"
aliases: ["hud_target_team"]
---

# target_team

**Signature:** `target_team : team (read-only)`  
**Kind:** member on `unnamed`

a.k.a. hud_target_teamType: [Team](../team.md)

If there is a [hud_target_player](hud_target_player.md), then this is the team that that player is on. Otherwise, it's the team of the target object. This value can be passed to HUD widgets as part of a [format string](../format-string.md) to display information about the team.

This value is read-only.

## See also

- [current_team](current_team.md)
- [hud_target_object](hud_target_object.md)
- [hud_target_player](hud_target_player.md)
- [local_player](local_player.md)
- [local_team](local_team.md)
- [neutral_team](neutral_team.md)
- [team](team.md)
