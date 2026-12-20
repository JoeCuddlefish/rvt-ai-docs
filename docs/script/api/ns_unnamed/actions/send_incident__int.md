---
title: "send_incident"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/send_incident__int.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/send_incident__int.html"
api_kind: "action"
owner: "unnamed"
signature: "send_incident(None: incident, cause, target, detail: number)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# send_incident

**Signature:** `send_incident(None: incident, cause, target, detail: number)`  
**Kind:** action on `unnamed`

**Arguments (structured):**
- `None` (incident)
- `cause`
- `target`
- `detail` (number)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function sends an "incident" to the game engine. Incidents can be announcer voiceovers, medals (to be awarded to the "cause" player), or even triggers for unlocking achievements.

## Arguments

[incident](../../incident.md)  
The ID of an event that the game engine can be told about.

cause  
The cause of the incident: a [player](../../player.md) or [team](../../team.md) , or the value `all_players`.

target  
The target of the incident: a [player](../../player.md) or [team](../../team.md) , or the value `all_players`.

[detail](../../number.md)  
A numeric constant or variable.

## Example

``` megalo
--
-- Code for awarding the "Dive Bomber" DLC achievement, which you earn by 
-- killing a player with an assassination while they're using a jetpack:
--
-- (Assumes Forge Label #0 is an unnamed label referring to jetpacks.)
--
for each player do -- award Dive Bomber achievement as appropriate
   alias killer    = global.player[0]
   alias killer_aa = global.object[0]
   alias death_mod = global.number[2]
   if current_player.killer_type_is(kill) then 
      killer    = no_player
      killer    = current_player.try_get_killer()
      death_mod = 0
      death_mod = current_player.try_get_death_damage_mod()
      if death_mod == enums.damage_reporting_modifier.assassination then 
         killer_aa = no_object
         killer_aa = killer.try_get_armor_ability()
         if killer_aa.has_forge_label(0) and killer_aa.is_in_use() then 
            send_incident(dlc_achieve_2, killer, killer, 65)
         end
      end
   end
end
```
