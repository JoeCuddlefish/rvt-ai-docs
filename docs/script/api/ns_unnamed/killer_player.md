---
title: "killer_player"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/killer_player.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/killer_player.html"
api_kind: "member"
owner: "unnamed"
signature: "killer_player : player (read-only)"
used_in_gametypes: ["quarantine"]
---

# killer_player

**Signature:** `killer_player : player (read-only)`  
**Kind:** member on `unnamed`

**Used in commented gametypes:** [Quarantine](../../../../examples/gametypes/quarantine.txt)

Type: [Player](../player.md)

During an [object death event](../../events.md), this is the killer player.

This value is read-only.

This value is transient: it will not function properly if used in persistent format strings.

## See also

- [current_player](current_player.md)
- [death_event_damage_type](death_event_damage_type.md)
- [hud_target_player](hud_target_player.md)
- [killed_object](killed_object.md)
- [killer_object](killer_object.md)
- [local_player](local_player.md)
