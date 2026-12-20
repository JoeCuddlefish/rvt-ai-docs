---
title: "timer.reset"
section: "Script API reference"
path: "docs/script/api/timer/actions/reset.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/timer/actions/reset.html"
api_kind: "action"
owner: "timer"
signature: "<timer>.reset()"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "pictionary", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "scarab", "skeeball", "speedflag", "speedpile", "stockpile", "territories"]
---

# timer.reset

**Signature:** `<timer>.reset()`  
**Kind:** action on `timer`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Reset a timer to its initial value.

## Example

``` megalo
--
-- Do something every ten seconds:
--
declare global.timer[0] = 10

do
   global.timer[0].set_rate(-100%)
   if global.timer[0].is_zero() then
      global.timer[0].reset()
      --
      -- ...and do the thing here
      --
   end
end
```
