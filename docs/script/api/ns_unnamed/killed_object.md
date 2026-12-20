---
title: "killed_object"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/killed_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/killed_object.html"
api_kind: "member"
owner: "unnamed"
signature: "killed_object : object (read-only)"
used_in_gametypes: ["koth_tu", "quarantine", "scarab", "speedpile"]
---

# killed_object

**Signature:** `killed_object : object (read-only)`  
**Kind:** member on `unnamed`

**Used in commented gametypes:** [KOTH TU](../../../../examples/gametypes/koth_tu.txt), [Quarantine](../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../examples/gametypes/scarab.txt), [Speedpile](../../../../examples/gametypes/speedpile.txt)

Type: [Object](../object.md)

During an [object death event](../../events.md), this is the killed object.

This value is read-only.

This value is transient: it will not function properly if used in persistent format strings.

## See also

- [death_event_damage_type](death_event_damage_type.md)
- [killer_object](killer_object.md)
- [killer_player](killer_player.md)
