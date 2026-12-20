---
title: "player.set_primary_respawn_object"
section: "Script API reference"
path: "docs/script/api/player/actions/set_primary_respawn_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_primary_respawn_object.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_primary_respawn_object(respawn: object)"
used_in_gametypes: ["invasion", "invasion_breakpoint", "invasion_slayer", "power_slayer", "quarantine", "race", "rocket_hog_race", "slayer_tu"]
---

# player.set_primary_respawn_object

**Signature:** `<player>.set_primary_respawn_object(respawn: object)`  
**Kind:** action on `player`

**Arguments (structured):**
- `respawn` (object)

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

This function appears to set a player's default respawn object, when co-op spawning is enabled.

## Arguments

[respawn](../../object.md)  
The object to use as a respawn point.

## Example

``` megalo
--
-- Excerpt from Invasion:
--
for each object with label "inv_res_p1" do
   --
   -- Ensure that Phase 1 respawn zones cannot be picked up or destroyed:
   --
   current_object.set_spawn_location_permissions(no_one)
   current_object.set_invincibility(1)
   current_object.set_pickup_permissions(no_one)
   --
   if global.number[2] == 1 then -- current phase is Phase 1?
      --
      -- Control which fireteams are allowed to spawn at this respawn zone:
      --
      for each object with label "inv_res_p1" do
         if current_object.spawn_sequence == 0 then 
            current_object.set_spawn_location_fireteams(0)
         end
      end
      for each object with label "inv_res_p1" do
         if current_object.spawn_sequence == 1 then 
            current_object.set_spawn_location_fireteams(1)
         end
      end
      for each object with label "inv_res_p1" do
         if current_object.spawn_sequence == 2 then 
            current_object.set_spawn_location_fireteams(2)
         end
      end
      for each object with label "inv_res_p1" do
         if current_object.spawn_sequence > 2 then 
            current_object.set_spawn_location_fireteams(all)
         end
      end
      --
      -- Use the respawn zone's Spawn Sequence to determine which fireteam 
      -- should use it as their default spawn:
      --
      current_object.set_spawn_location_permissions(allies)
      for each player do
         if current_object.team == current_player.team then 
            global.number[8] = 0
            global.number[8] = current_player.get_fireteam()
            if current_object.spawn_sequence == global.number[8] then 
               current_player.set_primary_respawn_object(current_object)
            end
         end
      end
   end
end
```

## See also

- [object.enable_spawn_zone](../../object/actions/enable_spawn_zone.md)
- [object.set_spawn_location_fireteams](../../object/actions/set_spawn_location_fireteams.md)
- [object.set_spawn_location_permissions](../../object/actions/set_spawn_location_permissions.md)
- [player.is_not_respawning](../conditions/is_not_respawning.md)
- [player.set_co_op_spawning](set_co_op_spawning.md)
- [team.set_co_op_spawning](../../team/actions/set_co_op_spawning.md)
- [team.set_primary_respawn_object](../../team/actions/set_primary_respawn_object.md)
