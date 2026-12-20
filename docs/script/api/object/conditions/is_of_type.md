---
title: "object.is_of_type"
section: "Script API reference"
path: "docs/script/api/object/conditions/is_of_type.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/conditions/is_of_type.html"
api_kind: "condition"
owner: "object"
signature: "<object>.is_of_type(type: object-type) [condition: use in `if`]"
used_in_gametypes: ["assault", "ctf_tu", "forge_race", "freeze_tag", "invasion", "invasion_breakpoint", "juggernaut", "oddball", "prop_hunt_revamped", "quarantine", "run_from_joe", "speedflag", "stockpile", "territories"]
---

# object.is_of_type

**Signature:** `<object>.is_of_type(type: object-type) [condition: use in `if`]`  
**Kind:** condition on `object`

**Arguments (structured):**
- `type` (object-type)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function checks whether the context object is of a given type.

## Arguments

[type](../../object-type.md)  
A type of object that can exist in the game world.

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

## Notes

- If the context object does not exist, then this condition returns false.

- Holograms do not test as being of type `spartan` or `elite`.
