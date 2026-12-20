---
title: "player.apply_traits"
section: "Script API reference"
path: "docs/script/api/player/actions/apply_traits.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/apply_traits.html"
api_kind: "action"
owner: "player"
signature: "<player>.apply_traits(traits: traits)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "juggernaut", "koth_tu", "oddball", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "rocket_hog_race", "run_from_joe", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# player.apply_traits

**Signature:** `<player>.apply_traits(traits: traits)`  
**Kind:** action on `player`

**Arguments (structured):**
- `traits` (traits)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function applies a set of player traits to the context player until the next time the script runs. There is no function to stop applying traits to a player; rather, you call this function for every tick that the player should have a given set of traits, and then revoke those traits by no longer calling this function.

## Arguments

[traits](https://davidjcobb.github.io/ReachVariantEditor/script/api/traits.html)  
The player traits to apply.

## Example

``` megalo
alias is_zombie     = player.number[0]
alias zombie_traits = script_traits[0]

for each player do
   if current_player.is_zombie == 0 then
      current_player.apply_traits(zombie_traits)
   end
end
```

## See also

- [script_traits](../../ns_unnamed/script_traits.md)
