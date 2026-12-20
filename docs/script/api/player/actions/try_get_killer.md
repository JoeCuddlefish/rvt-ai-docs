---
title: "player.try_get_killer"
section: "Script API reference"
path: "docs/script/api/player/actions/try_get_killer.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/try_get_killer.html"
api_kind: "action"
owner: "player"
signature: "<player>.try_get_killer() -> player"
returns: "player"
aliases: ["get_killer"]
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "prop_hunt_revamped", "quarantine", "rocket_hog_race", "run_from_joe", "slayer", "slayer_tu", "speedflag", "territories"]
---

# player.try_get_killer

**Signature:** `<player>.try_get_killer() -> player`  
**Kind:** action on `player`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.get_killer

When called on a player on the exact frame that that player died, this function returns the identity of their killer, if any. If the player died by their own hand, then they themselves are the return value.

When called on any other frame, *even while the player is dead*, this function does not return a value:

- If you call `get_killer`, ReachVariantTool will silently compile in an assignment to `no_player` before the call. (Bungie and 343i do the same thing by hand.) This ensures that if you call the function at the wrong time, the variable you assign its return value to will be set to `no_player`.
- If you call `try_get_killer`, then ReachVariantTool does not compile in this failsafe. If you call `try_get_killer` at the wrong time, then the function will not return a value: the variable that you attempt to assign it to will remain unchanged.

This function returns [player](../../player.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
for each player do
   if current_player.killer_type_is(guardians | suicide | kill | betrayal | quit) then
      --
      -- The player is dead.
      --
      global.player[0] = current_player.get_killer()
      global.player[0].score += 1
   end
end
```

## See also

- [player.assisted_kill_of](../conditions/assisted_kill_of.md)
- [player.killer_type_is](../conditions/killer_type_is.md)
- [player.try_get_death_damage_mod](try_get_death_damage_mod.md)
- [player.try_get_death_damage_type](try_get_death_damage_type.md)
