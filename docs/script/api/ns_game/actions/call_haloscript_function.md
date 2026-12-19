---
title: "game.call_haloscript_function"
section: "Script API reference"
path: "docs/script/api/ns_game/actions/call_haloscript_function.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/actions/call_haloscript_function.html"
api_kind: "action"
owner: "game"
signature: "game.call_haloscript_function(...)"
---

# game.call_haloscript_function

**Signature:** `game.call_haloscript_function(...)`  
**Kind:** action on `game`

This function was added to the *Halo: The Master Chief Collection* build of *Halo: Reach* in mid-July 2023, being backported from *Halo 4*'s Megalo engine. Gametypes that use this function will likely fail to load on Xbox 360 builds of *Halo: Reach* (even when played via Xbox One backward compatibility).

This function allows you to invoke HaloScript functions defined and made available to Megalo on the current map.

## Arguments

[function ID](../../number.md)  
The word `none`, or the numeric ID of a HaloScript function defined in the current map.
