---
title: "player.force_into_vehicle"
section: "Script API reference"
path: "docs/script/api/player/actions/force_into_vehicle.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/force_into_vehicle.html"
api_kind: "action"
owner: "player"
signature: "<player>.force_into_vehicle(vehicle: object)"
used_in_gametypes: ["race", "rally", "rocket_hog_race", "scarab"]
---

# player.force_into_vehicle

**Signature:** `<player>.force_into_vehicle(vehicle: object)`  
**Kind:** action on `player`

**Arguments (structured):**
- `vehicle` (object)

**Used in commented gametypes:** [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt)

Force a player into a vehicle if any seat is available.

## Arguments

[vehicle](../../object.md)  
The vehicle to force the player into.

## Example

``` megalo
--
-- Force players into Sabres.
--
for each player do
   --
   -- First, let's make sure the player is actually spawned on the map.
   --
   if current_player.biped != no_object then
      global.object[0] = current_player.get_vehicle()
      if global.object[0] == no_object then
         global.object[0] = current_player.biped.place_at_me(sabre, none, none, 0, 0, 0, none)
         current_player.force_into_vehicle(global.object[0])
      end
   end
end
```

## Notes

- If the vehicle is flipped, then the player will be moved to it, but will not be forced into it.

## See also

- [player.try_get_vehicle](try_get_vehicle.md)
