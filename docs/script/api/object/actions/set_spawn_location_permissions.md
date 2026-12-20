---
title: "object.set_spawn_location_permissions"
section: "Script API reference"
path: "docs/script/api/object/actions/set_spawn_location_permissions.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_spawn_location_permissions.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_spawn_location_permissions(who: player-set)"
aliases: ["set_respawn_filter"]
used_in_gametypes: ["invasion", "invasion_breakpoint", "invasion_slayer", "power_slayer", "quarantine", "race", "slayer_tu"]
---

# object.set_spawn_location_permissions

**Signature:** `<object>.set_spawn_location_permissions(who: player-set)`  
**Kind:** action on `object`

**Arguments (structured):**
- `who` (player-set)

**Used in commented gametypes:** [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

a.k.a. object.set_respawn_filter

This function allows you to control which players are allowed to spawn at the context object. This applies to players that have been [set to use co-op spawning](../../player/actions/set_co_op_spawning.md) .

## Arguments

[who](../../player-set.md)  
A group of players.

## Example

``` megalo
alias current_checkpoint = global.object[0]
alias next_checkpoint    = global.object[1]
--
-- Let's pretend that this is Race, and a player just reached next_checkpoint.
-- We want the player to be able to respawn at the last checkpoint they've
-- reached.
--
current_checkpoint.set_spawn_location_permissions(mod_player, current_player, 0)
next_checkpoint.set_spawn_location_permissions(mod_player, current_player, 1)
```

## See also

- [object.enable_spawn_zone](enable_spawn_zone.md)
- [object.set_spawn_location_fireteams](set_spawn_location_fireteams.md)
- [player.is_not_respawning](../../player/conditions/is_not_respawning.md)
- [player.set_co_op_spawning](../../player/actions/set_co_op_spawning.md)
- [player.set_primary_respawn_object](../../player/actions/set_primary_respawn_object.md)
- [team.set_co_op_spawning](../../team/actions/set_co_op_spawning.md)
- [team.set_primary_respawn_object](../../team/actions/set_primary_respawn_object.md)
