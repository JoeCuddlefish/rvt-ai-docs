---
title: "game.round_limit"
section: "Script API reference"
path: "docs/script/api/ns_game/round_limit.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/round_limit.html"
api_kind: "member"
owner: "game"
signature: "game.round_limit : number (read-only)"
used_in_gametypes: ["assault", "ctf_tu", "speedflag"]
---

# game.round_limit

**Signature:** `game.round_limit : number (read-only)`  
**Kind:** member on `game`

**Used in commented gametypes:** [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt)

Type: [Number](../number.md)

This value indicates the maximum number of rounds. If there is no round limit, then this value will be 0.

This value is read-only.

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

- [game.current_round](current_round.md)
