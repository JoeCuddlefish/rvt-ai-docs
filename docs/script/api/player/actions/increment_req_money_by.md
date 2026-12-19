---
title: "player.increment_req_money_by"
section: "Script API reference"
path: "docs/script/api/player/actions/increment_req_money_by.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/increment_req_money_by.html"
---

# player.increment_req_money_by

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

- [player.money](../properties/money.md)
- [player.set_req_purchase_modes](set_req_purchase_modes.md)
- [player.set_requisition_palette](set_requisition_palette.md)
