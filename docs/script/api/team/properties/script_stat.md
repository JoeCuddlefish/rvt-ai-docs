---
title: "team.script_stat[ n ]"
section: "Script API reference"
path: "docs/script/api/team/properties/script_stat.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/properties/script_stat.html"
api_kind: "property"
owner: "team"
signature: "<team>.script_stat[n] : number"
---

# team.script_stat\[`n`\]

**Signature:** `<team>.script_stat[n] : number`  
**Kind:** property on `team`

Type: [Number](../../number.md)

This member allows you to access the values of script-defined Post-Game Carnage Report stats on a per-team basis. Stats can be read or modified. Their values persist between rounds, making them a useful way to persist state between rounds.

Scripted stats cannot hold values outside the range \[-32,768, 32,767\].

## Example

``` megalo
for each team do
   current_team.script_stat[3] += 5
end
```

## See also

- [player.script_stat](../../player/properties/script_stat.md)
