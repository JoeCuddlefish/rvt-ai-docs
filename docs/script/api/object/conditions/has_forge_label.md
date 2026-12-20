---
title: "object.has_forge_label"
section: "Script API reference"
path: "docs/script/api/object/conditions/has_forge_label.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/conditions/has_forge_label.html"
api_kind: "condition"
owner: "object"
signature: "<object>.has_forge_label(label: forge-label) [condition: use in `if`]"
used_in_gametypes: ["alpha_zombies", "ctf_tu", "freeze_tag", "headhunter", "koth_tu", "quarantine", "scarab", "slayer_tu", "territories"]
---

# object.has_forge_label

**Signature:** `<object>.has_forge_label(label: forge-label) [condition: use in `if`]`  
**Kind:** condition on `object`

**Arguments (structured):**
- `label` (forge-label)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Check whether this object has a given Forge label.

## Arguments

[label](../../forge-label.md)  
A string literal containing the name of a Forge label, or an integer constant denoting the index of a Forge label in the game variant's label list.

## Example

``` megalo
for each player do
   global.object[0] = current_player.get_weapon(primary)
   if global.object[0].has_forge_label("bad_weapon") then
      current_player.biped.kill(false)
   end
end
```
