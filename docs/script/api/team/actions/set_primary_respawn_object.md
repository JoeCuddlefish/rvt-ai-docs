---
title: "team.set_primary_respawn_object"
section: "Script API reference"
path: "docs/script/api/team/actions/set_primary_respawn_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/actions/set_primary_respawn_object.html"
api_kind: "action"
owner: "team"
signature: "<team>.set_primary_respawn_object(respawn: object)"
used_in_gametypes: ["invasion", "invasion_breakpoint", "invasion_slayer", "power_slayer", "quarantine", "race", "rocket_hog_race", "slayer_tu"]
---

# team.set_primary_respawn_object

**Signature:** `<team>.set_primary_respawn_object(respawn: object)`  
**Kind:** action on `team`

**Arguments (structured):**
- `respawn` (object)

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

This function appears to set a team's default respawn object, when co-op spawning is enabled.

## Arguments

[respawn](../../object.md)  
The object to use as a respawn point.

## Example

``` megalo
-- Set a team's primary respawn object to the object with a specific label 
-- and the lowest spawn sequence on the map.

do
   alias lowest = global.number[0]
   --
   lowest = 32767
   for each object with label "defend_res_zone" do
      if current_object.spawn_sequence < lowest then
         lowest = current_object.spawn_sequence
         team[0].set_primary_respawn_object(current_object)
      end
   end
end
```

## See also

- [object.enable_spawn_zone](../../object/actions/enable_spawn_zone.md)
- [object.set_spawn_location_fireteams](../../object/actions/set_spawn_location_fireteams.md)
- [object.set_spawn_location_permissions](../../object/actions/set_spawn_location_permissions.md)
- [player.is_not_respawning](../../player/conditions/is_not_respawning.md)
- [player.set_co_op_spawning](../../player/actions/set_co_op_spawning.md)
- [player.set_primary_respawn_object](../../player/actions/set_primary_respawn_object.md)
- [team.set_co_op_spawning](set_co_op_spawning.md)
