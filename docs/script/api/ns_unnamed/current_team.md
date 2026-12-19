---
title: "current_team"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/current_team.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/current_team.html"
api_kind: "member"
owner: "unnamed"
signature: "current_team : team (read-only)"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "invasion_slayer", "koth_tu", "oddball", "power_slayer", "rocket_hog_race", "slayer_tu", "speedflag", "stockpile", "territories"]
---

# current_team

**Signature:** `current_team : team (read-only)`  
**Kind:** member on `unnamed`

**Used in commented gametypes:** [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../examples/gametypes/power_slayer.txt), [Rocket Hog Race](../../../../examples/gametypes/rocket_hog_race.txt), [Slayer TU](../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Stockpile](../../../../examples/gametypes/stockpile.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Team](../team.md)

The current team in a `for each team` loop.

This value is read-only.

This value is transient: it will not function properly if used in persistent format strings.

## See also

- [current_object](current_object.md)
- [current_player](current_player.md)
- [local_team](local_team.md)
- [neutral_team](neutral_team.md)
- [target_team](target_team.md)
- [team](team.md)
