---
title: "object.set_pickup_permissions"
section: "Script API reference"
path: "docs/script/api/object/actions/set_pickup_permissions.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_pickup_permissions.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_pickup_permissions(who: player-set)"
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "power_slayer", "quarantine", "scarab", "skeeball", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# object.set_pickup_permissions

**Signature:** `<object>.set_pickup_permissions(who: player-set)`  
**Kind:** action on `object`

**Arguments (structured):**
- `who` (player-set)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function allows you to control which players are allowed to pick up a given weapon. It only works on weapons (including flags, bombs, and skulls) and does nothing when used on other objects, such as vehicles and grenades.

The typical use case for this is to prevent teams from interacting with objective weapons, e.g. preventing a team from moving their own flag in Capture the Flag, or preventing a team from moving the enemy bomb in Assault.

## Arguments

[who](../../player-set.md)  
A group of players.

## Example

``` megalo
--
-- Do not allow Elites to pick up Assault Rifles.
--
for each player do
   if current_player.biped.is_of_type(elite) then
      for each object do
         if current_object.is_of_type(assault_rifle) then
            current_object.set_pickup_permissions(mod_player, current_player, 0)
         end
      end
   end
end
```

## See also

- [object.add_weapon](add_weapon.md)
- [object.get_carrier](get_carrier.md)
- [object.remove_weapon](remove_weapon.md)
- [object.set_weapon_pickup_priority](set_weapon_pickup_priority.md)
- [player.get_weapon](../../player/actions/get_weapon.md)
