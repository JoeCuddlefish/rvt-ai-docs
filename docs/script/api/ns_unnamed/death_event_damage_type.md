---
title: "death_event_damage_type"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/death_event_damage_type.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/death_event_damage_type.html"
api_kind: "member"
owner: "unnamed"
signature: "death_event_damage_type : number (read-only)"
---

# death_event_damage_type

**Signature:** `death_event_damage_type : number (read-only)`  
**Kind:** member on `unnamed`

Type: [Number](../number.md)

During an [object death event](../../events.md), this is the damage type that killed the object. It is presumed to be a [damage reporting type](../ns_enums/damage_reporting_type.md); testing is pending.

This value is read-only.

This value is transient: it will not function properly if used in persistent format strings.

## See also

- [killed_object](killed_object.md)
- [killer_object](killer_object.md)
- [killer_player](killer_player.md)
