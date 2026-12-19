---
title: "player.set_vehicle_spawning_enabled"
section: "Script API reference"
path: "docs/script/api/player/actions/set_vehicle_spawning_enabled.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_vehicle_spawning_enabled.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_vehicle_spawning_enabled(enable: bool)"
---

# player.set_vehicle_spawning_enabled

**Signature:** `<player>.set_vehicle_spawning_enabled(enable: bool)`  
**Kind:** action on `player`

**Arguments (structured):**
- `enable` (bool)

This function was added to the *Halo: The Master Chief Collection* build of *Halo: Reach* in mid-July 2023, being backported from *Halo 4*'s Megalo engine. Gametypes that use this function will likely fail to load on Xbox 360 builds of *Halo: Reach* (even when played via Xbox One backward compatibility).

This function was intended to let you control whether players spawn in a vehicle or not; it would allow you to set a spawn vehicle via [set_respawn_vehicle](set_respawn_vehicle.md), without having to set the spawn vehicle type to none in order to disable vehicle spawning.

In tests, this function doesn't actually do anything. Disassembly of haloreach.dll shows that it is, as of this writing, a no-op: it contains no code and has no effect.

## Arguments

[enable](../../bool.md)  
Control whether this player spawns in a vehicle (true) or not (false).

## Example

``` megalo
for each player do
   current_player.set_respawn_vehicle(warthog)
   current_player.set_vehicle_spawning_enabled(false)
end
```

## See also

- [player.set_respawn_vehicle](set_respawn_vehicle.md)
- [team.set_respawn_vehicle](../../team/actions/set_respawn_vehicle.md)
- [team.set_vehicle_spawning_enabled](../../team/actions/set_vehicle_spawning_enabled.md)
