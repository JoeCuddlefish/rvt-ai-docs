---
title: "team.set_co_op_spawning"
section: "Script API reference"
path: "docs/script/api/team/actions/set_co_op_spawning.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/actions/set_co_op_spawning.html"
api_kind: "action"
owner: "team"
signature: "<team>.set_co_op_spawning(enable: bool)"
used_in_gametypes: ["invasion", "invasion_breakpoint", "invasion_slayer", "power_slayer", "quarantine", "race", "rocket_hog_race", "slayer_tu"]
---

# team.set_co_op_spawning

**Signature:** `<team>.set_co_op_spawning(enable: bool)`  
**Kind:** action on `team`

**Arguments (structured):**
- `enable` (bool)

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

This function controls whether players use co-op spawning, an alternate spawning system that allows players to spawn at their teammates or at any object on the map that has been appropriately configured. This is the spawning system used in Invasion and Buddy Slayer (formerly called "Bro Slayer").

## Arguments

[enable](../../bool.md)  
The word `true` or the word `false`.

## Example

``` megalo
for each team do
   current_team.set_co_op_spawning(true) -- enable it
end
```

## See also

- [object.enable_spawn_zone](../../object/actions/enable_spawn_zone.md)
- [object.set_spawn_location_fireteams](../../object/actions/set_spawn_location_fireteams.md)
- [object.set_spawn_location_permissions](../../object/actions/set_spawn_location_permissions.md)
- [player.is_not_respawning](../../player/conditions/is_not_respawning.md)
- [player.set_co_op_spawning](../../player/actions/set_co_op_spawning.md)
- [player.set_primary_respawn_object](../../player/actions/set_primary_respawn_object.md)
- [team.set_primary_respawn_object](set_primary_respawn_object.md)
