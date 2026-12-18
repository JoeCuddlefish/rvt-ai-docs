---
title: "player.try_get_killer"
section: "Script API reference"
path: "docs/script/api/player/actions/try_get_killer.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/try_get_killer.html"
api_kind: "action"
owner: "player"
signature: "<player>.try_get_killer() -> player"
returns: "player"
aliases: ["get_killer"]
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "rocket_hog_race", "slayer", "slayer_tu", "speedflag", "territories"]
---

# player.try_get_killer

**Signature:** `<player>.try_get_killer() -> player`  
**Kind:** action on `player`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.get_killer

When called on a player who is dead, this function returns the player that killed them, if any.

When Bungie and 343i use this function, they often manually clear the player variable they are assigning to before calling the function. That functionality is automated in this Megalo dialect: calling the function with the name `get_killer` will compile in an assignment to `no_player` before the call, while calling the function with the name `try_get_killer` will not.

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
