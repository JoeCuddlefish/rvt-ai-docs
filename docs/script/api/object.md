---
title: "Object"
section: "Script API reference"
path: "docs/script/api/object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object.html"
api_kind: "type"
name: "object"
---

# Object

Object variables refer to objects that are currently present on the map. Objects that have not spawned do not count.

There are sixteen global object variables, numbered from 0 to 15, which can be accessed as `global.object[n]`.

This type contains nested variables. There are 8 nested [numbers](number.md), 4 nested [objects](object.md), 4 nested [players](player.md), 2 nested [teams](team.md), and 4 nested [timers](timer.md) available. Note that only 256 objects on the map can have variables at a time; if you try to set variables on objects past that limit, Megalo may fail to set variables on the new objects, or it may clear variables off of the old objects.

## Properties

[spawn_sequence](object/properties/spawn_sequence.md)  
The object's Spawn Sequence value set in Forge.

[team](object/properties/team.md)  
The object's owner team.

## Accessors

[health](object/accessors/health.md)  
The object's current health.

[max_health](object/accessors/max_health.md)  
The object's maximum health.

[max_shields](object/accessors/max_shields.md)  
The object's maximum shields.

[shields](object/accessors/shields.md)  
The object's current shields.

## Member conditions

[has_forge_label](object/conditions/has_forge_label.md)  
Check whether this object has a given Forge label.

[is_in_use](object/conditions/is_in_use.md)  
Check whether this object is an Armor Ability currently being used by a player.

[is_of_type](object/conditions/is_of_type.md)  
Check whether this object is of a given type.

[is_out_of_bounds](object/conditions/is_out_of_bounds.md)  
Check whether this object is out of bounds.

[shape_contains](object/conditions/shape_contains.md)  
Check whether this object's shape boundary contains another object.

## Member actions

[add_weapon](object/actions/add_weapon.md)  
Give a weapon to a biped, even if it isn't player-controlled.

[animate_device_position](object/actions/animate_device_position.md)  
Animate a device machine's position over time.

[apply_shape_color_from_player_member](object/actions/apply_shape_color_from_player_member.md)  
Recolor an object's shape boundary based on a player variable.

[attach_to](object/actions/attach_to.md)  
Attaches this object to another one.

[copy_rotation_from](object/actions/copy_rotation_from.md)  
Rotate one object to match another.

[delete](object/actions/delete.md)  
Delete this object from the game world.

[detach](object/actions/detach.md)  
Detaches this object from anything it is attached to.

[enable_spawn_zone](object/actions/enable_spawn_zone.md)  
Sets whether a Respawn Zone is enabled and able to affect spawning.

[face_toward](object/actions/face_toward.md)  
Rotate one object to face another.

[get_carrier a.k.a. try_get_carrier](object/actions/get_carrier.md)  
Identify the player carrying a weapon or Armor Ability.

[get_device_position](object/actions/get_device_position.md)  
Gets the current position level of a device machine.

[get_device_power](object/actions/get_device_power.md)  
Gets the current power level of a device machine.

[get_distance_to](object/actions/get_distance_to.md)  
Returns the distance between this object and another.

[get_orientation](object/actions/get_orientation.md)  
Returns a number representing the object's overall rotation.

[get_speed](object/actions/get_speed.md)  
Returns the object's speed in feet per second.

[kill](object/actions/kill.md)  
Kill an object.

[place_at_me a.k.a. create_object](object/actions/place_at_me.md)  
Spawn a new object at this object.

[place_between_me_and](object/actions/place_between_me_and.md)  
Spawn a new object between this object and another.

[push_upward a.k.a. apply_upward_impulse](object/actions/push_upward.md)  
Apply a random mostly-upward force to the object.

[remove_weapon](object/actions/remove_weapon.md)  
Remove a weapon from a biped.

[set_device_actual_position](object/actions/set_device_actual_position.md)  
No description available.

[set_device_animation_position](object/actions/set_device_animation_position.md)  
Sets the current animation and position of a device machine.

[set_device_position](object/actions/set_device_position.md)  
Sets the current position level of a device machine.

[set_device_power](object/actions/set_device_power.md)  
Sets the current power level of a device machine.

[set_garbage_collection_disabled](object/actions/set_garbage_collection_disabled.md)  
Disables garbage collection for objects.

[set_hidden](object/actions/set_hidden.md)  
MCC-exclusive: Make an object invisible.

[set_invincibility](object/actions/set_invincibility.md)  
Make an object invincible.

[set_pickup_permissions](object/actions/set_pickup_permissions.md)  
Adjust which players can pick up a weapon.

[set_progress_bar](object/actions/set_progress_bar.md)  
Set whether an object displays a progress bar to certain players when they're inside of the object's shape volume, and sets which players are eligible to see it.

[set_scale](object/actions/set_scale.md)  
Resize an object.

[set_shape a.k.a. set_boundary](object/actions/set_shape.md)  
Change an object's shape boundary.

[set_shape_visibility](object/actions/set_shape_visibility.md)  
Adjust which players can see an object's shape boundary.

[set_spawn_location_fireteams a.k.a. set_fireteam_respawn_filter](object/actions/set_spawn_location_fireteams.md)  
Adjust which fireteam can spawn at a location.

[set_spawn_location_permissions a.k.a. set_respawn_filter](object/actions/set_spawn_location_permissions.md)  
Adjust which players can spawn at a location.

[set_waypoint_icon](object/actions/set_waypoint_icon.md)  
Change the icon that this waypoint displays.

[set_waypoint_priority](object/actions/set_waypoint_priority.md)  
Change the waypoint's visual priority.

[set_waypoint_range](object/actions/set_waypoint_range.md)  
Change the distances at which waypoints are visible.

[set_waypoint_text](object/actions/set_waypoint_text.md)  
Set the text of an object's waypoint.

[set_waypoint_timer](object/actions/set_waypoint_timer.md)  
Change the timer that a waypoint displays.

[set_waypoint_visibility](object/actions/set_waypoint_visibility.md)  
Adjust who can see this object's waypoint.

[set_weapon_pickup_priority](object/actions/set_weapon_pickup_priority.md)  
Set how a weapon is picked up.
