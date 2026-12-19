---
title: "player[ n ]"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/player.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/player.html"
api_kind: "member"
owner: "unnamed"
signature: "player[n] : player (read-only)"
---

# player\[`n`\]

**Signature:** `player[n] : player (read-only)`  
**Kind:** member on `unnamed`

Type: [Player](../player.md)

The sixteen players that can exist in a match can be accessed directly via `player[n]`, where `n` is a number between 0 and 15, inclusive.

It is unclear how players are sorted within the list.

These values are read-only.
