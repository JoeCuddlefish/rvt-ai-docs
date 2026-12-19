---
title: "script_widget[ n ]"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/script_widget.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/script_widget.html"
api_kind: "member"
owner: "unnamed"
signature: "script_widget[n] : widget (read-only)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "power_slayer", "race", "rally", "rocket_hog_race", "scarab", "speedflag", "speedpile", "territories"]
---

# script_widget\[`n`\]

**Signature:** `script_widget[n] : widget (read-only)`  
**Kind:** member on `unnamed`

**Used in commented gametypes:** [Alpha Zombies](../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../examples/gametypes/invasion_breakpoint.txt), [Power Slayer](../../../../examples/gametypes/power_slayer.txt), [Race](../../../../examples/gametypes/race.txt), [Rally](../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../examples/gametypes/speedpile.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Player Traits](../widget.md)

Scripts can be given access to [up to four HUD widgets](../../../editor/script_window/script-widgets.md). Each widget's position on screen is predefined in the game variant and cannot be altered at run-time. Widgets can be made visible or invisible on a per-player basis, but can only use the same format string and tokens for all players.

These values are read-only.

## See also

- [no_widget](no_widget.md)
