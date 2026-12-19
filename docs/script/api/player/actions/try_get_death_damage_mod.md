---
title: "player.try_get_death_damage_mod"
section: "Script API reference"
path: "docs/script/api/player/actions/try_get_death_damage_mod.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/try_get_death_damage_mod.html"
api_kind: "action"
owner: "player"
signature: "<player>.try_get_death_damage_mod() -> number"
returns: "number"
aliases: ["get_death_damage_mod"]
used_in_gametypes: ["alpha_zombies", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion_slayer", "koth_tu", "oddball", "power_slayer", "slayer", "slayer_tu", "territories"]
---

# player.try_get_death_damage_mod

**Signature:** `<player>.try_get_death_damage_mod() -> number`  
**Kind:** action on `player`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.get_death_damage_mod

When called on a player on the exact frame that that player died, this function returns a number representing a modifier for their cause of death. This number complements the "[damage reporting types](../../ns_enums/damage_reporting_type.md)" that can be listed in a Post-Game Carnage Report. The potential values are listed and named in the [damage reporting modifier enum](../../ns_enums/damage_reporting_modifier.md).

When called on any other frame, *even while the player is dead*, this function does not return a value:

- If you call `get_death_damage_mod`, ReachVariantTool will silently compile in an assignment to `0` before the call. (Bungie and 343i do the same thing by hand.) This ensures that if you call the function at the wrong time, the variable you assign its return value to will be set to `0`.
- If you call `try_get_death_damage_mod`, then ReachVariantTool does not compile in this failsafe. If you call `try_get_death_damage_mod` at the wrong time, then the function will not return a value: the variable that you attempt to assign it to will remain unchanged.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
--
-- Award points for killing any other player (including allies) with a splatter.
--
for each player do
   if current_player.killer_type_is(guardians | suicide | kill | betrayal | quit) then
      --
      -- The player is dead.
      --
      global.number[0] = current_player.get_death_damage_mod()
      if global.number[0] == enums.damage_reporting_mod.splatter then
         global.player[0] = current_player.get_killer()
         global.player[0].score += 1
      end
   end
end
```

## See also

- [player.assisted_kill_of](../conditions/assisted_kill_of.md)
- [player.killer_type_is](../conditions/killer_type_is.md)
- [player.try_get_death_damage_type](try_get_death_damage_type.md)
- [player.try_get_killer](try_get_killer.md)
