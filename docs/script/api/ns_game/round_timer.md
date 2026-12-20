---
title: "game.round_timer"
section: "Script API reference"
path: "docs/script/api/ns_game/round_timer.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/round_timer.html"
api_kind: "member"
owner: "game"
signature: "game.round_timer : timer"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# game.round_timer

**Signature:** `game.round_timer : timer`  
**Kind:** member on `game`

**Used in commented gametypes:** [Alpha Zombies](../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../examples/gametypes/quarantine.txt), [Race](../../../../examples/gametypes/race.txt), [Rally](../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../examples/gametypes/rocket_hog_race.txt), [Skeeball](../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../examples/gametypes/stockpile.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Timer](../timer.md)

This timer is the round timer; it is displayed on the HUD. By default, it is set to the round time selected in the Custom Game options; however, scripts can assign a value to it. The game will automatically make announcements as the timer's value approaches zero; however, the game will not automatically end the round when the timer hits zero.

The round timer's behavior appears to exist in order to enable Invasion to use it to display the current phase's remaining time.

## Example

``` megalo
if game.round_time_limit > 0 and game.round_timer.is_zero() then
   game.end_round()
end
```

## Notes

- If you want to implement Sudden Death, you should use the `sudden_death_timer` and the `grace_period_timer` in conjunction with the `round_timer`.

## See also

- [game.grace_period](grace_period.md)
