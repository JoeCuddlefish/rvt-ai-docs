---
title: "game.current_round"
section: "Script API reference"
path: "docs/script/api/ns_game/current_round.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/current_round.html"
api_kind: "member"
owner: "game"
signature: "game.current_round : number"
used_in_gametypes: ["ctf_tu", "freeze_tag"]
---

# game.current_round

**Signature:** `game.current_round : number`  
**Kind:** member on `game`

**Used in commented gametypes:** [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt)

Type: [Number](../number.md)

This value indicates the current round. The first round is 0.

## Example

``` megalo
global.number[0]  = game.round_limit
global.number[0] -= 1
if game.current_round == global.number[0] then
   --
   -- This is the final round!
   --
end
```

## See also

- [game.round_limit](round_limit.md)
- [game.rounds_to_win](rounds_to_win.md)
