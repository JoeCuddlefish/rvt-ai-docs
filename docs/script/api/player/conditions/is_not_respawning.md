---
title: "player.is_not_respawning"
section: "Script API reference"
path: "docs/script/api/player/conditions/is_not_respawning.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/conditions/is_not_respawning.html"
api_kind: "condition"
owner: "player"
signature: "<player>.is_not_respawning() [condition: use in `if`]"
used_in_gametypes: ["freeze_tag", "juggernaut"]
---

# player.is_not_respawning

**Signature:** `<player>.is_not_respawning() [condition: use in `if`]`  
**Kind:** condition on `player`

**Used in commented gametypes:** [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt)

Checks whether a player *is not* respawning.

## Notes

- If a match has just started, and a player is waiting to spawn for the first time, then they are not respawning. If you need to know whether the player is or isn't alive, testing whether they have a [biped](../properties/biped.md) may be more reliable.

## See also

- [object.enable_spawn_zone](../../object/actions/enable_spawn_zone.md)
- [object.set_spawn_location_fireteams](../../object/actions/set_spawn_location_fireteams.md)
- [object.set_spawn_location_permissions](../../object/actions/set_spawn_location_permissions.md)
- [player.set_co_op_spawning](../actions/set_co_op_spawning.md)
- [player.set_primary_respawn_object](../actions/set_primary_respawn_object.md)
- [team.set_co_op_spawning](../../team/actions/set_co_op_spawning.md)
- [team.set_primary_respawn_object](../../team/actions/set_primary_respawn_object.md)
