---
title: "game.round_time_limit"
section: "Script API reference"
path: "docs/script/api/ns_game/round_time_limit.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/round_time_limit.html"
api_kind: "member"
owner: "game"
signature: "game.round_time_limit : number (read-only)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "juggernaut", "koth_tu", "oddball", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rocket_hog_race", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# game.round_time_limit

**Signature:** `game.round_time_limit : number (read-only)`  
**Kind:** member on `game`

**Used in commented gametypes:** [Alpha Zombies](../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../examples/gametypes/headhunter.txt), [Juggernaut](../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../examples/gametypes/quarantine.txt), [Race](../../../../examples/gametypes/race.txt), [Rocket Hog Race](../../../../examples/gametypes/rocket_hog_race.txt), [Skeeball](../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../examples/gametypes/stockpile.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Number](../number.md)

This value is the round time limit set in the Custom Game options. If there is no round time limit, then this value is 0 or negative.

This value is read-only.

## Example

``` megalo
if game.round_time_limit > 0 and game.round_timer.is_zero() then
   game.end_round()
end
```

## Notes

- The round does not automatically end when the round time limit is reached. Refer to the [round_timer](round_timer.md) documentation for more information.

## See also

- [game.grace_period](grace_period.md)
