---
title: "current_object"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/current_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/current_object.html"
api_kind: "member"
owner: "unnamed"
signature: "current_object : object (read-only)"
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "race", "rally", "rocket_hog_race", "scarab", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# current_object

**Signature:** `current_object : object (read-only)`  
**Kind:** member on `unnamed`

**Used in commented gametypes:** [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../examples/gametypes/power_slayer.txt), [Race](../../../../examples/gametypes/race.txt), [Rally](../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../examples/gametypes/stockpile.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Object](../object.md)

The current object in a `for each object` or `for each object with label` loop.

This value is read-only.

This value is transient: it will not function properly if used in persistent format strings.

## See also

- [current_player](current_player.md)
- [current_team](current_team.md)
- [hud_target_object](hud_target_object.md)
