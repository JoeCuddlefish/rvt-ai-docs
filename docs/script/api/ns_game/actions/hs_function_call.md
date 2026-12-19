---
title: "game.hs_function_call"
section: "Script API reference"
path: "docs/script/api/ns_game/actions/hs_function_call.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/actions/hs_function_call.html"
api_kind: "action"
owner: "game"
signature: "game.hs_function_call(function ID: variant-string-id)"
---

# game.hs_function_call

**Signature:** `game.hs_function_call(function ID: variant-string-id)`  
**Kind:** action on `game`

**Arguments (structured):**
- `function ID` (variant-string-id)

This function was added to the *Halo: The Master Chief Collection* build of *Halo: Reach* in mid-July 2023, being backported from *Halo 4*'s Megalo engine. Gametypes that use this function will likely fail to load on Xbox 360 builds of *Halo: Reach* (even when played via Xbox One backward compatibility).

This function allows you to invoke HaloScript functions defined and made available to Megalo on the current map. Maps can make HaloScript functions available by writing the function names into the `msit` tag.

## Arguments

[function ID](../../variant-string-id.md)  
The HaloScript function name to call. ReachVariantTool has no way of reading any extra names defined in your map file, so use numeric indices here.
