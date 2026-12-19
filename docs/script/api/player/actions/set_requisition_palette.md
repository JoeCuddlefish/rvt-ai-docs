---
title: "player.set_requisition_palette"
section: "Script API reference"
path: "docs/script/api/player/actions/set_requisition_palette.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_requisition_palette.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_requisition_palette(palette)"
---

# player.set_requisition_palette

**Signature:** `<player>.set_requisition_palette(palette)`  
**Kind:** action on `player`

**Arguments (structured):**
- `palette`

This function sets which requisition palette the player can use. This appears to be a development leftover for a scrapped design idea.

## Arguments

palette  
The index of a palette to use. Values between 0 and 15, inclusive, are possible, but the actual valid range is not known.

## See also

- [player.money](../properties/money.md)
- [player.set_req_purchase_modes](set_req_purchase_modes.md)
