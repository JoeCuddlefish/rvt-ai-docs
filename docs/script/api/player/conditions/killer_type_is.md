---
title: "player.killer_type_is"
section: "Script API reference"
path: "docs/script/api/player/conditions/killer_type_is.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/conditions/killer_type_is.html"
api_kind: "condition"
owner: "player"
signature: "<player>.killer_type_is(types) [condition: use in `if`]"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "slayer", "slayer_tu", "speedflag", "speedpile", "territories"]
---

# player.killer_type_is

**Signature:** `<player>.killer_type_is(types) [condition: use in `if`]`  
**Kind:** condition on `player`

**Arguments (structured):**
- `types`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

When called on the exact script tick after a player's death, this function can be used to check the general circumstances of the player's death. Calling this function with all permitted values is the primary way to react to a player's death at the instant that it occurs.

## Arguments

types  
The word `none`, or one or more of the following flags separated with the `|` symbol:

guardians  
The player was killed by a level boundary or unexplained force.

suicide  
The player killed themselves.

kill  
The player was killed by an enemy.

betrayal  
The player was betrayed by a teammate.

quit  
The player died because they quit or disconnected from the match.

## Example

``` megalo
alias opt_kill_points = script_option[1]
alias opt_spree_bonus = script_option[0]

for each player do
   if current_player.killer_type_is(kill) then
      alias killer = global.player[0]
      --
      killer = current_player.get_killer()
      killer.score += opt_kill_points
      global.number[0]  = killer.get_spree_count()
      global.number[0] %= 5
      if global.number[0] == 0 then
         --
         -- This is the player's 5th, 10th, 15th, etc., kill.
         --
         killer.score += opt_spree_bonus
      end
   end
end
```

## See also

- [player.assisted_kill_of](assisted_kill_of.md)
- [player.try_get_death_damage_mod](../actions/try_get_death_damage_mod.md)
- [player.try_get_death_damage_type](../actions/try_get_death_damage_type.md)
- [player.try_get_killer](../actions/try_get_killer.md)
