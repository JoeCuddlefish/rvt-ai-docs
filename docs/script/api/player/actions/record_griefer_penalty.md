---
title: "player.record_griefer_penalty"
section: "Script API reference"
path: "docs/script/api/player/actions/record_griefer_penalty.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/record_griefer_penalty.html"
api_kind: "action"
owner: "player"
signature: "<player>.record_griefer_penalty(penalty amount: number)"
---

# player.record_griefer_penalty

**Signature:** `<player>.record_griefer_penalty(penalty amount: number)`  
**Kind:** action on `player`

**Arguments (structured):**
- `penalty amount` (number)

The specific function of this action is not known. Presumably it has something to do with keeping track of bad behavior in-game.

## Arguments

[penalty amount](../../number.md)  
The penalty amount to add to the player. The precise scale is not known, but the values that you specify are divided by 100 when the game engine runs this function.
