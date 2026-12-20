---
title: "hud_target_object"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/hud_target_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/hud_target_object.html"
api_kind: "member"
owner: "unnamed"
signature: "hud_target_object : object (read-only)"
used_in_gametypes: ["forge_race", "quarantine", "scarab"]
---

# hud_target_object

**Signature:** `hud_target_object : object (read-only)`  
**Kind:** member on `unnamed`

**Used in commented gametypes:** [Forge Race](../../../../examples/gametypes/forge_race.txt), [Quarantine](../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../examples/gametypes/scarab.txt)

Type: [Object](../object.md)

When setting the text of an object's waypoint, you can use this value with [format string](../format-string.md) parameters in order to display information about the object in question.

This value is read-only.

## Example

``` megalo
--
-- Have an object's waypoint display the name of a player, based on one of 
-- the object's player variables.
--
if current_object.player[0] != no_player then
   current_object.set_waypoint_visibility(everyone)
   current_object.set_waypoint_text("%p", hud_target_object.player[0])
end
```

## See also

- [current_object](current_object.md)
- [hud_target_player](hud_target_player.md)
- [local_player](local_player.md)
- [local_team](local_team.md)
- [target_team](target_team.md)
