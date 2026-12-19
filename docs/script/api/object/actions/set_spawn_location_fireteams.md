---
title: "object.set_spawn_location_fireteams"
section: "Script API reference"
path: "docs/script/api/object/actions/set_spawn_location_fireteams.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_spawn_location_fireteams.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_spawn_location_fireteams()"
aliases: ["set_fireteam_respawn_filter"]
used_in_gametypes: ["invasion", "invasion_breakpoint", "power_slayer", "slayer_tu"]
---

# object.set_spawn_location_fireteams

**Signature:** `<object>.set_spawn_location_fireteams()`  
**Kind:** action on `object`

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

a.k.a. object.set_fireteam_respawn_filter

This function allows you to limit a spawn location to a specific fireteam. This applies to players that have been [set to use co-op spawning](../../player/actions/set_co_op_spawning.md) .

## Arguments

The word none, the word all, or a comma-separated list of fireteam indices (starting at 0) that should be able to use this object as a spawn location.

## Example

``` megalo
for each object with label "fireteam_1_spawn" do
   current_object.set_spawn_location_fireteams(0)
   current_object.set_spawn_location_permissions(allies)
end
```

## See also

- [object.enable_spawn_zone](enable_spawn_zone.md)
- [object.set_spawn_location_permissions](set_spawn_location_permissions.md)
- [player.is_not_respawning](../../player/conditions/is_not_respawning.md)
- [player.set_co_op_spawning](../../player/actions/set_co_op_spawning.md)
- [player.set_primary_respawn_object](../../player/actions/set_primary_respawn_object.md)
- [team.set_co_op_spawning](../../team/actions/set_co_op_spawning.md)
- [team.set_primary_respawn_object](../../team/actions/set_primary_respawn_object.md)
