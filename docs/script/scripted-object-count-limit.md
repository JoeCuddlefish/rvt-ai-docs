---
title: "Scripted object count limit"
section: "Scripting language"
path: "docs/script/scripted-object-count-limit.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/scripted-object-count-limit.html"
---

# Scripted object count limit

Objects are capable of having variables attached to them — numbers, timers, and references to teams, players, and other objects. However, the game needs someplace to actually store the values of these variables.

In practice, the game only makes enough room for 512 objects' worth of scripted object data (256 on Xbox 360). This data includes nested variables, but also includes a variety of properties and options that can be set on objects via scripts. If there already exist 512 objects (256 on Xbox 360) with scripted object data, any attempt to set any of this data on a 513th object (257th on Xbox 360) will silently fail.

The following operations may create scripted object data for an object, depending on what objects they're called on. This list is based on reverse-engineering of the game executable, and should be considered best-effort, not definitive.

- Setting any nested variable on an object
- Checking the [timer.is_zero](api/timer/conditions/is_zero.md) condition on an `object.timer` variable, unless the timer variable's [initial value](declare.md) is a negative number.
- [player.set_primary_respawn_object](api/player/actions/set_primary_respawn_object.md), for whatever is used as the respawn object
- [team.set_primary_respawn_object](api/team/actions/set_primary_respawn_object.md), for whatever is used as the respawn object
- object.[timer.reset](api/timer/actions/reset.md)
- object.[timer.set_rate](api/timer/actions/set_rate.md)
- [object.apply_shape_color_from_player_member](api/object/actions/apply_shape_color_from_player_member.md)
- [object.set_pickup_permissions](api/object/actions/set_pickup_permissions.md)
- [object.set_progress_bar](api/object/actions/set_progress_bar.md)
- [object.set_shape_visibility](api/object/actions/set_shape_visibility.md), though this doesn't appear to occur if the object in question is any player's [biped](api/player/properties/biped.md)
- [object.spawn_location_fireteams](api/object/actions/set_spawn_location_fireteams.md)
- [object.spawn_location_permissions](api/object/actions/set_spawn_location_permissions.md)
- [object.set_waypoint_icon](api/object/actions/set_waypoint_icon.md)
- [object.set_waypoint_priority](api/object/actions/set_waypoint_priority.md)
- [object.set_waypoint_range](api/object/actions/set_waypoint_range.md)
- [object.set_waypoint_text](api/object/actions/set_waypoint_text.md), though this doesn't appear to occur if the object in question is any player's [biped](api/player/properties/biped.md)
- [object.set_waypoint_timer](api/object/actions/set_waypoint_timer.md)
- [object.set_waypoint_visibility](api/object/actions/set_waypoint_visibility.md)
- [object.set_weapon_pickup_priority](api/object/actions/set_weapon_pickup_priority.md), but only if the priority used is `automatic`
