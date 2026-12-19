---
title: "killer_object"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/killer_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/killer_object.html"
api_kind: "member"
owner: "unnamed"
signature: "killer_object : object (read-only)"
---

# killer_object

**Signature:** `killer_object : object (read-only)`  
**Kind:** member on `unnamed`

Type: [Object](../object.md)

During an [object death event](../../events.md), this is the killer object.

This value is read-only.

This value is transient: it will not function properly if used in persistent format strings.

## See also

- [death_event_damage_type](death_event_damage_type.md)
- [killed_object](killed_object.md)
- [killer_player](killer_player.md)
