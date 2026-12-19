---
title: "object.enable_spawn_zone"
section: "Script API reference"
path: "docs/script/api/object/actions/enable_spawn_zone.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/enable_spawn_zone.html"
api_kind: "action"
owner: "object"
signature: "<object>.enable_spawn_zone(enable: number)"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "speedflag"]
---

# object.enable_spawn_zone

**Signature:** `<object>.enable_spawn_zone(enable: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `enable` (number)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt)

Sets whether a Respawn Zone is enabled and able to affect spawning.

## Arguments

[enable](../../number.md)  
If this argument is 1, the respawn zone will be enabled; if it is 0, the respawn zone will be disabled.

## Example

``` megalo
alias flag    = team.object[0]
alias is_away = object.number[0]

for each object with label "ctf_res_zone_away" do
   current_object.enable_spawn_zone(0)
   --
   global.team[0]   = current_object.team
   global.object[0] = global.team[0].flag
   if global.object[0].is_away == 1 then
      current_object.enable_spawn_zone(1)
   end
end
```

## See also

- [object.set_spawn_location_fireteams](set_spawn_location_fireteams.md)
- [object.set_spawn_location_permissions](set_spawn_location_permissions.md)
- [player.is_not_respawning](../../player/conditions/is_not_respawning.md)
- [player.set_co_op_spawning](../../player/actions/set_co_op_spawning.md)
- [player.set_primary_respawn_object](../../player/actions/set_primary_respawn_object.md)
- [team.set_co_op_spawning](../../team/actions/set_co_op_spawning.md)
- [team.set_primary_respawn_object](../../team/actions/set_primary_respawn_object.md)
