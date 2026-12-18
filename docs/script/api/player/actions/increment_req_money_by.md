---
title: "player.increment_req_money_by"
section: "Script API reference"
path: "docs/script/api/player/actions/increment_req_money_by.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/increment_req_money_by.html"
api_kind: "action"
owner: "player"
signature: "<player>.increment_req_money_by(money: number)"
---

# player.increment_req_money_by

**Signature:** `<player>.increment_req_money_by(money: number)`  
**Kind:** action on `player`

**Arguments (structured):**
- `money` (number)

This function increments the player's requisition money. This appears to be a development leftover for a scrapped design idea.

## Arguments

[money](../../number.md)  
The amount of money to add.

## Example

``` megalo
for each player do
   current_player.increment_req_money_by(9001)
end
```

## See also

- [player.set_req_purchase_modes](set_req_purchase_modes.md)
- [player.set_requisition_palette](set_requisition_palette.md)
