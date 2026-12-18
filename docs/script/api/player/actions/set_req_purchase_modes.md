---
title: "player.set_req_purchase_modes"
section: "Script API reference"
path: "docs/script/api/player/actions/set_req_purchase_modes.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/set_req_purchase_modes.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_req_purchase_modes(modes, enable: number)"
---

# player.set_req_purchase_modes

**Signature:** `<player>.set_req_purchase_modes(modes, enable: number)`  
**Kind:** action on `player`

**Arguments (structured):**
- `modes`
- `enable` (number)

This function apparently modifies what requisition types a player is allowed to purchase. This appears to be a development leftover for a scrapped design idea.

## Arguments

modes  
The word `none`, or one or more of the following flags separated with the `|` symbol:

alive_weapons  
Unknown.

alive_equipment  
Unknown.

alive_vehicles  
Unknown.

dead_weapons  
Unknown.

dead_equipment  
Unknown.

## Example

``` megalo
for each player do
   current_player.set_req_purchase_modes(alive_weapons | alive_equipment | alive_vehicles | dead_weapons | dead_equipment)
end
```

## See also

- [player.increment_req_money_by](increment_req_money_by.md)
