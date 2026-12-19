---
title: "player.get_crosshair_target"
section: "Script API reference"
path: "docs/script/api/player/actions/get_crosshair_target.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/get_crosshair_target.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_crosshair_target() -> object"
returns: "object"
---

# player.get_crosshair_target

**Signature:** `<player>.get_crosshair_target() -> object`  
**Kind:** action on `player`

This function returns the object that the current player is aiming at, if that object is giving the player a red or green reticle. It only appears to work when called on host.

This function returns [object](../../object.md). Calling this function without storing its return value in a variable is an error.
