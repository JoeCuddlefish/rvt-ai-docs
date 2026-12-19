---
title: "game.loadout_cam_time"
section: "Script API reference"
path: "docs/script/api/ns_game/loadout_cam_time.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/loadout_cam_time.html"
api_kind: "member"
owner: "game"
signature: "game.loadout_cam_time : number (read-only)"
used_in_gametypes: ["escalation_slayer", "freeze_tag", "invasion", "invasion_breakpoint", "koth_tu"]
---

# game.loadout_cam_time

**Signature:** `game.loadout_cam_time : number (read-only)`  
**Kind:** member on `game`

**Used in commented gametypes:** [Escalation Slayer](../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../examples/gametypes/invasion_breakpoint.txt), [KOTH TU](../../../../examples/gametypes/koth_tu.txt)

Type: [Number](../number.md)

This is the Initial Loadout Camera duration, as specified in the game variant settings.

Script execution — and the Initial Loadout Camera period — begins about three seconds before the Initial Loadout Camera view is actually visible, while the screen is still fully black.

This value is read-only.
