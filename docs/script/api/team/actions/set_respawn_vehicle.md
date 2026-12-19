---
title: "team.set_respawn_vehicle"
section: "Script API reference"
path: "docs/script/api/team/actions/set_respawn_vehicle.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/actions/set_respawn_vehicle.html"
api_kind: "action"
owner: "team"
signature: "<team>.set_respawn_vehicle(vehicle type: object_type)"
---

# team.set_respawn_vehicle

**Signature:** `<team>.set_respawn_vehicle(vehicle type: object_type)`  
**Kind:** action on `team`

**Arguments (structured):**
- `vehicle type` (object_type)

This function was added to the *Halo: The Master Chief Collection* build of *Halo: Reach* in mid-July 2023, being backported from *Halo 4*'s Megalo engine. Gametypes that use this function will likely fail to load on Xbox 360 builds of *Halo: Reach* (even when played via Xbox One backward compatibility).

This function allows you to set the respawn vehicle type for players on a given team: when one of those players respawns, the game engine will automatically create a vehicle of this type and then force the player into one of its seats, preferring the driver's seat if accessible (and if compatible with the player's biped). In essence, this automates the task of using [player.biped.place_at_me](../../object/actions/place_at_me.md) and [player.force_into_vehicle](../../player/actions/force_into_vehicle.md) in tandem.

## Arguments

[vehicle type](../../object-type.md)  
The vehicle type that players on this team should respawn in.

## Example

``` megalo
for each team do
   current_team.set_respawn_vehicle(warthog)
end
```

## Notes

- If you specify an object type that is not defined on the current map, then the game will stop spawning the target players in vehicles. However, if you specify an object type that isn't a vehicle and is defined on the current map, then this function will have no effect, and the team's respawn vehicle will remain unchanged.

## See also

- [player.set_respawn_vehicle](../../player/actions/set_respawn_vehicle.md)
- [player.set_vehicle_spawning_enabled](../../player/actions/set_vehicle_spawning_enabled.md)
- [team.set_vehicle_spawning_enabled](set_vehicle_spawning_enabled.md)
