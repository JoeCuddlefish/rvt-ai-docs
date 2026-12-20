---
title: "timer.set_rate"
section: "Script API reference"
path: "docs/script/api/timer/actions/set_rate.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/timer/actions/set_rate.html"
api_kind: "action"
owner: "timer"
signature: "<timer>.set_rate(rate)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# timer.set_rate

**Signature:** `<timer>.set_rate(rate)`  
**Kind:** action on `timer`

**Arguments (structured):**
- `rate`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Set the rate and direction in which the timer advances.

## Arguments

rate  
The rate and direction at which the timer should advance. Positive values will make the timer's value increase away from zero, while negative values will make the timer's value decrease to (but not past) zero. You may use any of the following rates (prefixed with a minus sign for negative values):

- 0%
- 10%
- 25%
- 50%
- 75%
- 100%
- 125%
- 150%
- 175%
- 200%
- 300%
- 400%
- 500%
- 1000%

## Example

``` megalo
--
-- A common use of timers is to announce the gametype name at the 
-- start of a round, by "sending an incident" a few seconds after 
-- script processing begins.
--
alias announced_start = allocate player.number
alias announced_timer = allocate player.timer
declare player.announced_timer = 5
--
for each player do
   if current_player.announced_start == 0 then
      current_player.announced_timer.set_rate(-100%)
      if current_player.announced_timer.is_zero() then
         current_player.announced_start = 1
         send_incident(action_sack_game_start, current_player, no_player)
      end
   end
end
```
