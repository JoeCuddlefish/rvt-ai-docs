---
title: "player.biped"
section: "Script API reference"
path: "docs/script/api/player/properties/biped.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/properties/biped.html"
api_kind: "property"
owner: "player"
signature: "<player>.biped : object (read-only)"
---

# player.biped

**Signature:** `<player>.biped : object (read-only)`  
**Kind:** property on `player`

Type: [Object](../../object.md)

This property allows you to access the biped a player is currently in control of. If the player is not in control of a biped, e.g. because they haven't spawned yet or they've been killed, then this property's value will be `no_object`.

This value is read-only.

## Notes

- This is the only property that can be accessed on nested variables, e.g. `current_team.player[0].biped`.

## See also

- [player.set_biped](../actions/set_biped.md)
