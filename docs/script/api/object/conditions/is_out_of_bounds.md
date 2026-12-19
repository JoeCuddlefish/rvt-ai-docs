---
title: "object.is_out_of_bounds"
section: "Script API reference"
path: "docs/script/api/object/conditions/is_out_of_bounds.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/conditions/is_out_of_bounds.html"
api_kind: "condition"
owner: "object"
signature: "<object>.is_out_of_bounds() [condition: use in `if`]"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "juggernaut", "oddball", "scarab", "skeeball", "speedflag", "speedpile", "stockpile"]
---

# object.is_out_of_bounds

**Signature:** `<object>.is_out_of_bounds() [condition: use in `if`]`  
**Kind:** condition on `object`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

This condition function tests as true if the context object is outside of the level's defined playable space, or if the context object is inside of a Forge-placed Kill Boundary or Soft Kill Boundary.

## Example

``` megalo
--
-- Delete objects that fall out of bounds.
--
for each object do
   if current_object.is_out_of_bounds() then
      current_object.delete()
   end
end
```

## Notes

- If the context object does not exist, then this condition returns false.
