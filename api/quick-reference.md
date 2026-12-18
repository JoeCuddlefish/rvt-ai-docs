# Script API quick reference

Every function, property and variable in one place: one line each with its signature, what it does and a link to the full page. Conditions belong in `if` statements; actions are statements. `<object>` means any object variable (for example `current_object`).

## Bool (`bool`, type)

The word true or the word false.

Overview: [docs/script/api/bool.md](../docs/script/api/bool.md)

## Engine Icon (`engine-icon`, type)

An icon name

Overview: [docs/script/api/engine-icon.md](../docs/script/api/engine-icon.md)

## Forge Label (`forge-label`, type)

A string literal containing the name of a Forge label, or an integer constant denoting the index of a Forge label in the game variant's label list.

Overview: [docs/script/api/forge-label.md](../docs/script/api/forge-label.md)

## Format String (`format-string`, type)

A string literal or an integer constant denoting a string index, optionally followed by up to two variables passed as additional arguments, which will be substituted into the string when it is displayed.

Overview: [docs/script/api/format-string.md](../docs/script/api/format-string.md)

## Incident (`incident`, type)

The ID of an event that the game engine can be told about.

Overview: [docs/script/api/incident.md](../docs/script/api/incident.md)

## enums (`enums`, namespace)

Contains predefined enums.

Overview: [docs/script/api/ns_enums.md](../docs/script/api/ns_enums.md)

**Members**

- `enums.damage_reporting_modifier : None` — An enum containing values that can be returned by player.get_death_damage_mod. — [doc](../docs/script/api/ns_enums/damage_reporting_modifier.md)
- `enums.damage_reporting_type : None` — An enum containing values that can be returned by player.get_death_damage_type. — [doc](../docs/script/api/ns_enums/damage_reporting_type.md)
- `enums.orientation : None` — An enum containing values that can be returned by object.get_orientation. — [doc](../docs/script/api/ns_enums/orientation.md)

## game (`game`, namespace)

Contains game state values and functions for managing game state.

Overview: [docs/script/api/ns_game.md](../docs/script/api/ns_game.md)

**Members**

- `game.betrayal_booting : number (read-only)` — Whether Betrayal Booting is enabled. — [doc](../docs/script/api/ns_game/betrayal_booting.md)
- `game.betrayal_penalty : number (read-only)` — The betrayal penalty time for respawning players, in seconds. — [doc](../docs/script/api/ns_game/betrayal_penalty.md)
- `game.current_round : number` — The current round number. — [doc](../docs/script/api/ns_game/current_round.md)
- `game.dead_players_can_talk : number (read-only)` — Whether dead players can talk. — [doc](../docs/script/api/ns_game/dead_players_can_talk.md)
- `game.dont_team_restrict_chat : number (read-only)` — Whether chat is team-restricted. — [doc](../docs/script/api/ns_game/dont_team_restrict_chat.md)
- `game.fireteams_enabled : number (read-only)` — Whether fireteams are enabled. — [doc](../docs/script/api/ns_game/fireteams_enabled.md)
- `game.friendly_fire : number (read-only)` — Whether Friendly Fire is enabled. — [doc](../docs/script/api/ns_game/friendly_fire.md)
- `game.grace_period_time : number (read-only)` — The amount of Grace Period time. — [doc](../docs/script/api/ns_game/grace_period_time.md)
- `game.grace_period_timer : timer` — The current round's remaining Grace Period time. — [doc](../docs/script/api/ns_game/grace_period_timer.md)
- `game.grenades_enabled : number (read-only)` — Whether Grenades on Map is enabled or not. — [doc](../docs/script/api/ns_game/grenades_enabled.md)
- `game.indestructible_vehicles : number (read-only)` — Whether Indestructible Vehicles are enabled or not. — [doc](../docs/script/api/ns_game/indestructible_vehicles.md)
- `game.lives_per_round : number (read-only)` — The number of lives each player has per round, as set in the Custom Game options. — [doc](../docs/script/api/ns_game/lives_per_round.md)
- `game.loadout_cam_time : number (read-only)` — The Initial Loadout Camera duration. — [doc](../docs/script/api/ns_game/loadout_cam_time.md)
- `game.perfection_enabled : number (read-only)` — Indicates whether it is possible to earn a Perfection Medal in this game variant. — [doc](../docs/script/api/ns_game/perfection_enabled.md)
- `game.powerup_duration_blue : number (read-only)` — The duration of the Blue Powerup (active camo), in seconds. — [doc](../docs/script/api/ns_game/powerup_duration_blue.md)
- `game.powerup_duration_red : number (read-only)` — The duration of the Red Powerup (overshields), in seconds. — [doc](../docs/script/api/ns_game/powerup_duration_red.md)
- `game.powerup_duration_yellow : number (read-only)` — The duration of the Yellow Powerup (custom), in seconds. — [doc](../docs/script/api/ns_game/powerup_duration_yellow.md)
- `game.proximity_voice : number (read-only)` — Whether Proximity Voice is enabled. — [doc](../docs/script/api/ns_game/proximity_voice.md)
- `game.respawn_growth : number (read-only)` — The base respawn growth time for all players, in seconds. — [doc](../docs/script/api/ns_game/respawn_growth.md)
- `game.respawn_time : number (read-only)` — The base respawn time for all players, in seconds. — [doc](../docs/script/api/ns_game/respawn_time.md)
- `game.respawn_traits_time : number (read-only)` — The number of seconds a player has Respawn Traits for. — [doc](../docs/script/api/ns_game/respawn_traits_time.md)
- `game.round_limit : number (read-only)` — The number of rounds. — [doc](../docs/script/api/ns_game/round_limit.md)
- `game.round_time_limit : number (read-only)` — The round time limit. — [doc](../docs/script/api/ns_game/round_time_limit.md)
- `game.round_timer : timer` — The current round's remaining time. — [doc](../docs/script/api/ns_game/round_timer.md)
- `game.rounds_to_win : number (read-only)` — The number of rounds that a player or team must win in order to win the match. — [doc](../docs/script/api/ns_game/rounds_to_win.md)
- `game.score_to_win : number (read-only)` — The score to win. — [doc](../docs/script/api/ns_game/score_to_win.md)
- `game.sudden_death_time : number (read-only)` — The amount of Sudden Death time. — [doc](../docs/script/api/ns_game/sudden_death_time.md)
- `game.sudden_death_timer : timer` — The current round's remaining Sudden Death time. — [doc](../docs/script/api/ns_game/sudden_death_timer.md)
- `game.suicide_penalty : number (read-only)` — The suicide penalty time for respawning players, in seconds. — [doc](../docs/script/api/ns_game/suicide_penalty.md)
- `game.symmetry : number` — Whether this match is symmetric. — [doc](../docs/script/api/ns_game/symmetry.md)
- `game.symmetry_get : number (read-only)` — Whether this match is symmetric. — [doc](../docs/script/api/ns_game/symmetry_get.md)
- `game.team_lives_per_round : number (read-only)` — The number of lives each team has per round, as set in the Custom Game options. — [doc](../docs/script/api/ns_game/team_lives_per_round.md)
- `game.teams_enabled : number (read-only)` — Whether teams are enabled. — [doc](../docs/script/api/ns_game/teams_enabled.md)

**Actions**

- `game.end_round()` — Ends the round. — [doc](../docs/script/api/ns_game/actions/end_round.md)
- `game.hs_function_call(function ID: variant-string-id)` — MCC-exclusive: Call HaloScript functions made available by the current map; intended for mods that rely on map-and-Megalo pairs. — [doc](../docs/script/api/ns_game/actions/hs_function_call.md)
- `game.play_sound_for(who, sound: sound, immediate: bool)` — Play a sound. — [doc](../docs/script/api/ns_game/actions/play_sound_for.md)
- `game.show_message_to(who, sound: sound, text: format-string)` — Display a message in the kill feed. — [doc](../docs/script/api/ns_game/actions/show_message_to.md)

## global (`global`, namespace)

Contains global variables.

Overview: [docs/script/api/ns_global.md](../docs/script/api/ns_global.md)

**Members**

- `global.number[n] : number` — Globally scoped numbers. Twelve are available, numbered from 0 to 11. — [doc](../docs/script/api/ns_global/number.md)
- `global.object[n] : object` — Globally scoped objects. Sixteen are available, numbered from 0 to 15. — [doc](../docs/script/api/ns_global/object.md)
- `global.player[n] : player` — Globally scoped players. Eight are available, numbered from 0 to 7. — [doc](../docs/script/api/ns_global/player.md)
- `global.team[n] : team` — Globally scoped teams. Eight are available, numbered from 0 to 7. — [doc](../docs/script/api/ns_global/team.md)
- `global.timer[n] : timer` — Globally scoped timers. Eight are available, numbered from 0 to 7. — [doc](../docs/script/api/ns_global/timer.md)

## temporaries (`temporaries`, namespace)

Contains temporary variables.

Overview: [docs/script/api/ns_temporaries.md](../docs/script/api/ns_temporaries.md)

**Members**

- `temporaries.number[n] : number` — Temporary numbers. Ten are available, numbered from 0 to 9. — [doc](../docs/script/api/ns_temporaries/number.md)
- `temporaries.object[n] : object` — Temporary objects. Eight are available, numbered from 0 to 7. — [doc](../docs/script/api/ns_temporaries/object.md)
- `temporaries.player[n] : player` — Temporary players. Three are available, numbered from 0 to 2. — [doc](../docs/script/api/ns_temporaries/player.md)
- `temporaries.team[n] : team` — Temporary teams. Six are available, numbered from 0 to 5. — [doc](../docs/script/api/ns_temporaries/team.md)

## Content not in any namespace (`unnamed`, namespace)

Contains various utility functions.

Overview: [docs/script/api/ns_unnamed.md](../docs/script/api/ns_unnamed.md)

**Members**

- `current_object : object (read-only)` — The current object in a for each object or for each object with label loop. — [doc](../docs/script/api/ns_unnamed/current_object.md)
- `current_player : player (read-only)` — The current player in a for each player or for each player randomly loop. — [doc](../docs/script/api/ns_unnamed/current_player.md)
- `current_team : team (read-only)` — The current team in a for each team loop. — [doc](../docs/script/api/ns_unnamed/current_team.md)
- `death_event_damage_type : number (read-only)` — During an object death event, this is the damage type that killed the object. It is presumed to be a damage reporting type; testing is pending. — [doc](../docs/script/api/ns_unnamed/death_event_damage_type.md)
- `hud_target_object : object (read-only)` — This value can be used with object waypoint text to display values related to the object that has the waypoint. — [doc](../docs/script/api/ns_unnamed/hud_target_object.md)
- `hud_target_object_team : team (read-only)` — [doc](../docs/script/api/ns_unnamed/hud_target_object_team.md)
- `hud_target_player : player (read-only)` — This value's precise meaning is unknown, but it can presumably be used with HUD widgets and object waypoints to display different information for each player. — [doc](../docs/script/api/ns_unnamed/hud_target_player.md)
- `hud_target_player_team : team (read-only)` — If there is a hud_target_player, then this is the team that that player is on. Otherwise, it's the team of the target object. This value can be passed to HUD widgets as part of a format string to display information about the team. — [doc](../docs/script/api/ns_unnamed/hud_target_player_team.md)
- `killed_object : object (read-only)` — During an object death event, this is the killed object. — [doc](../docs/script/api/ns_unnamed/killed_object.md)
- `killer_object : object (read-only)` — During an object death event, this is the killer object. — [doc](../docs/script/api/ns_unnamed/killer_object.md)
- `killer_player : player (read-only)` — During an object death event, this is the killer player. — [doc](../docs/script/api/ns_unnamed/killer_player.md)
- `local_player : player (read-only)` — This value can be used with HUD widgets and object waypoints to display different information for each player. It refers to the player that the widget or waypoint is being shown to. — [doc](../docs/script/api/ns_unnamed/hud_player.md)
- `local_team : team (read-only)` — This is the team to which the local player belongs. This value can be passed to HUD widgets as part of a format string to display information about the team. — [doc](../docs/script/api/ns_unnamed/hud_player_team.md)
- `neutral_team : team (read-only)` — A value that can be used to refer to Neutral Team. — [doc](../docs/script/api/ns_unnamed/neutral_team.md)
- `no_object : object` — A value which represents "none," usable where an object variable can appear. — [doc](../docs/script/api/ns_unnamed/no_object.md)
- `no_player : object` — A value which represents "none," usable where an player variable can appear. — [doc](../docs/script/api/ns_unnamed/no_player.md)
- `no_team : object` — A value which represents "none," usable where a team variable can appear. It is not the same as neutral_team. — [doc](../docs/script/api/ns_unnamed/no_team.md)
- `no_widget : widget` — A value which represents "none," usable where a HUD widget can appear. — [doc](../docs/script/api/ns_unnamed/no_widget.md)
- `player[n] : player (read-only)` — Allows direct access to all sixteen possible active players in a match. — [doc](../docs/script/api/ns_unnamed/player.md)
- `script_option[n] : number (read-only)` — Allows scripts to access the value of scripted Custom Game options. — [doc](../docs/script/api/ns_unnamed/script_option.md)
- `script_traits[n] : player-traits (read-only)` — One of the sixteen sets of player traits available to scripts. — [doc](../docs/script/api/ns_unnamed/script_traits.md)
- `script_widget[n] : widget (read-only)` — One of the four HUD widgets available to scripts. — [doc](../docs/script/api/ns_unnamed/script_widget.md)
- `team[n] : team (read-only)` — Allows direct access to all eight possible teams in a match. — [doc](../docs/script/api/ns_unnamed/team.md)
- `unk_14_team : team (read-only)` — [doc](../docs/script/api/ns_unnamed/unk_14_team.md)
- `unk_15_team : team (read-only)` — [doc](../docs/script/api/ns_unnamed/unk_15_team.md)

**Actions**

- `debug_break()` — A non-functional debugging tool. In Halo: Reach's debug builds, this probably broke into a debugger. — [doc](../docs/script/api/ns_unnamed/actions/debug_break.md)
- `debug_force_player_view_count(number: number)` — A non-functional debugging tool. — [doc](../docs/script/api/ns_unnamed/actions/debug_force_player_view_count.md)
- `debug_print(text: format-string)` — A non-functional debugging tool. In Halo: Reach's debug builds, this probably writes a message to some log file. — [doc](../docs/script/api/ns_unnamed/actions/debug_print.md)
- `debug_set_tracing_enabled(enable: bool)` — A non-functional debugging tool. In Halo: Reach's debug builds, this probably set whether tracing was enabled. — [doc](../docs/script/api/ns_unnamed/actions/debug_set_tracing_enabled.md)
- `get_random_object(label: forge-label, exclude: object) -> object` — Get a random object on the map with the specified Forge label. — [doc](../docs/script/api/ns_unnamed/actions/get_random_object.md)
- `insert_theater_film_marker(offset: number, label: format-string)` — Unknown. — [doc](../docs/script/api/ns_unnamed/actions/insert_theater_film_marker.md)
- `rand(cap: number) -> number` — Generates a random number. — [doc](../docs/script/api/ns_unnamed/actions/rand.md)
- `send_incident(None: incident, cause, target)` — Send an incident. — [doc](../docs/script/api/ns_unnamed/actions/send_incident.md)
- `send_incident(None: incident, cause, target, detail: number)` — Send an incident. — [doc](../docs/script/api/ns_unnamed/actions/send_incident__int.md)
- `set_scenario_interpolator_state(which: number, state: number)` — Set the state value for a map-defined "scenario interpolator." — [doc](../docs/script/api/ns_unnamed/actions/set_scenario_interpolator_state.md)

## Number (`number`, type)

A numeric constant or variable.

Overview: [docs/script/api/number.md](../docs/script/api/number.md)

## Object Type (`object-type`, type)

A type of object that can exist in the game world.

Overview: [docs/script/api/object-type.md](../docs/script/api/object-type.md)

## Object (`object`, type)

An object in the game world.

Overview: [docs/script/api/object.md](../docs/script/api/object.md)

**Propertys**

- `<object>.spawn_sequence : number (read-only)` — The object's Spawn Sequence value set in Forge. — [doc](../docs/script/api/object/properties/spawn_sequence.md)
- `<object>.team : team` — The object's owner team. — [doc](../docs/script/api/object/properties/team.md)

**Accessors**

- `<object>.health : number` — The object's current health. — [doc](../docs/script/api/object/accessors/health.md)
- `<object>.max_health : number` — The object's maximum health. — [doc](../docs/script/api/object/accessors/max_health.md)
- `<object>.max_shields : number` — The object's maximum shields. — [doc](../docs/script/api/object/accessors/max_shields.md)
- `<object>.shields : number` — The object's current shields. — [doc](../docs/script/api/object/accessors/shields.md)

**Conditions**

- `<object>.has_forge_label(label: forge-label) [condition: use in `if`]` — Check whether this object has a given Forge label. — [doc](../docs/script/api/object/conditions/has_forge_label.md)
- `<object>.is_in_use() [condition: use in `if`]` — Check whether this object is an Armor Ability currently being used by a player. — [doc](../docs/script/api/object/conditions/is_in_use.md)
- `<object>.is_of_type(type: object-type) [condition: use in `if`]` — Check whether this object is of a given type. — [doc](../docs/script/api/object/conditions/is_of_type.md)
- `<object>.is_out_of_bounds() [condition: use in `if`]` — Check whether this object is out of bounds. — [doc](../docs/script/api/object/conditions/is_out_of_bounds.md)
- `<object>.shape_contains(other: object) [condition: use in `if`]` — Check whether this object's shape boundary contains another object. — [doc](../docs/script/api/object/conditions/shape_contains.md)

**Actions**

- `<object>.add_weapon(weapon: object-type, mode)` — Give a weapon to a biped, even if it isn't player-controlled. — [doc](../docs/script/api/object/actions/add_weapon.md)
- `<object>.animate_device_position(animation_target: number, animation_duration: number, acceleration: number, deceleration: number)` — Animate a device machine's position over time. — [doc](../docs/script/api/object/actions/animate_device_position.md)
- `<object>.apply_shape_color_from_player_member(member)` — Recolor an object's shape boundary based on a player variable. — [doc](../docs/script/api/object/actions/apply_shape_color_from_player_member.md)
- `<object>.attach_to(basis: object, x: vector3:x, y: vector3:y, z: vector3:z, reference_frame)` — Attaches this object to another one. — [doc](../docs/script/api/object/actions/attach_to.md)
- `<object>.copy_rotation_from(other: object, all_axes: bool)` — Rotate one object to match another. — [doc](../docs/script/api/object/actions/copy_rotation_from.md)
- `<object>.delete()` — Delete this object from the game world. — [doc](../docs/script/api/object/actions/delete.md)
- `<object>.detach()` — Detaches this object from anything it is attached to. — [doc](../docs/script/api/object/actions/detach.md)
- `<object>.enable_spawn_zone(enable: number)` — Sets whether a Respawn Zone is enabled and able to affect spawning. — [doc](../docs/script/api/object/actions/enable_spawn_zone.md)
- `<object>.face_toward(other: object, x: vector3:x, y: vector3:y, z: vector3:z)` — Rotate one object to face another. — [doc](../docs/script/api/object/actions/face_toward.md)
- `<object>.get_carrier() -> player` — Identify the player carrying a weapon or Armor Ability. — [doc](../docs/script/api/object/actions/try_get_carrier.md)
- `<object>.get_device_position() -> number` — Gets the current position level of a device machine. — [doc](../docs/script/api/object/actions/get_device_position.md)
- `<object>.get_device_power() -> number` — Gets the current power level of a device machine. — [doc](../docs/script/api/object/actions/get_device_power.md)
- `<object>.get_distance_to(other: object) -> number` — Returns the distance between this object and another. — [doc](../docs/script/api/object/actions/get_distance_to.md)
- `<object>.get_orientation() -> number` — Returns a number representing the object's overall rotation. — [doc](../docs/script/api/object/actions/get_orientation.md)
- `<object>.get_speed() -> number` — Returns the object's speed in feet per second. — [doc](../docs/script/api/object/actions/get_speed.md)
- `<object>.kill(silent: bool)` — Kill an object. — [doc](../docs/script/api/object/actions/kill.md)
- `<object>.place_at_me(type: object-type, label: forge-label, flags, x: vector3:x, y: vector3:y, z: vector3:z, None: variant-string-id) -> object` — Spawn a new object at this object. — [doc](../docs/script/api/object/actions/place_at_me.md)
- `<object>.place_between_me_and(other: object, type: object-type, radius: number) -> object` — Spawn a new object between this object and another. — [doc](../docs/script/api/object/actions/place_between_me_and.md)
- `<object>.push_upward()` — Apply a random mostly-upward force to the object. — [doc](../docs/script/api/object/actions/push_upward.md)
- `<object>.remove_weapon(mode, delete: bool)` — Remove a weapon from a biped. — [doc](../docs/script/api/object/actions/remove_weapon.md)
- `<object>.set_device_actual_position(position: number)` — [doc](../docs/script/api/object/actions/set_device_actual_position.md)
- `<object>.set_device_animation_position(animation: variant-string-id, position: number)` — Sets the current animation and position of a device machine. — [doc](../docs/script/api/object/actions/set_device_animation_position.md)
- `<object>.set_device_position(position: number)` — Sets the current position level of a device machine. — [doc](../docs/script/api/object/actions/set_device_position.md)
- `<object>.set_device_power(power: number)` — Sets the current power level of a device machine. — [doc](../docs/script/api/object/actions/set_device_power.md)
- `<object>.set_garbage_collection_disabled(disable: number)` — Disables garbage collection for objects. — [doc](../docs/script/api/object/actions/set_garbage_collection_disabled.md)
- `<object>.set_hidden(should_hide: bool) -> number` — MCC-exclusive: Make an object invisible. — [doc](../docs/script/api/object/actions/set_hidden.md)
- `<object>.set_invincibility(state: number)` — Make an object invincible. — [doc](../docs/script/api/object/actions/set_invincibility.md)
- `<object>.set_pickup_permissions(who: player-set)` — Adjust which players can pick up a weapon. — [doc](../docs/script/api/object/actions/set_pickup_permissions.md)
- `<object>.set_progress_bar(timer, who: player-set)` — Set whether an object displays a progress bar, and who should be able to see it. — [doc](../docs/script/api/object/actions/set_progress_bar.md)
- `<object>.set_scale(scale: number)` — Resize an object. — [doc](../docs/script/api/object/actions/set_scale.md)
- `<object>.set_shape(type, dimensions...: number)` — Change an object's shape boundary. — [doc](../docs/script/api/object/actions/set_shape.md)
- `<object>.set_shape_visibility(who: player-set)` — Adjust which players can see an object's shape boundary. — [doc](../docs/script/api/object/actions/set_shape_visibility.md)
- `<object>.set_spawn_location_fireteams()` — Adjust which fireteam can spawn at a location. — [doc](../docs/script/api/object/actions/set_spawn_location_fireteams.md)
- `<object>.set_spawn_location_permissions(who: player-set)` — Adjust which players can spawn at a location. — [doc](../docs/script/api/object/actions/set_spawn_location_permissions.md)
- `<object>.set_waypoint_icon(icon: waypoint-icon)` — Change the icon that this waypoint displays. — [doc](../docs/script/api/object/actions/set_waypoint_icon.md)
- `<object>.set_waypoint_priority(priority)` — Change the waypoint's visual priority. — [doc](../docs/script/api/object/actions/set_waypoint_priority.md)
- `<object>.set_waypoint_range(min: number, max: number)` — Change the distances at which waypoints are visible. — [doc](../docs/script/api/object/actions/set_waypoint_range.md)
- `<object>.set_waypoint_text(text: format-string)` — Set the text of an object's waypoint. — [doc](../docs/script/api/object/actions/set_waypoint_text.md)
- `<object>.set_waypoint_timer(timer)` — Change the timer that a waypoint displays. — [doc](../docs/script/api/object/actions/set_waypoint_timer.md)
- `<object>.set_waypoint_visibility(who: player-set)` — Adjust who can see this object's waypoint. — [doc](../docs/script/api/object/actions/set_waypoint_visibility.md)
- `<object>.set_weapon_pickup_priority(priority)` — Set how a weapon is picked up. — [doc](../docs/script/api/object/actions/set_weapon_pickup_priority.md)

## Player Set (`player-set`, type)

A group of players.

Overview: [docs/script/api/player-set.md](../docs/script/api/player-set.md)

## Player Traits (`widget`, type)

A script-defined set of player traits.

Overview: [docs/script/api/player-traits.md](../docs/script/api/player-traits.md)

**Actions**

- `<widget>.set_icon(icon: widget-icon)` — Set the HUD widget's icon. — [doc](../docs/script/api/widget/actions/set_icon.md)
- `<widget>.set_meter_params(type)` — Set the HUD widget's meter parameters. — [doc](../docs/script/api/widget/actions/set_meter_params.md)
- `<widget>.set_text(text: format-string)` — Set the HUD widget's text. — [doc](../docs/script/api/widget/actions/set_text.md)
- `<widget>.set_value_text(text: format-string)` — Set the HUD widget's value text. — [doc](../docs/script/api/widget/actions/set_value_text.md)
- `<widget>.set_visibility(who: player, visible: bool)` — Control whether a player can see this HUD widget. — [doc](../docs/script/api/widget/actions/set_visibility.md)

## Player (`player`, type)

A player that is or was present in the current match.

Overview: [docs/script/api/player.md](../docs/script/api/player.md)

**Propertys**

- `<player>.biped : object (read-only)` — The player's current biped. — [doc](../docs/script/api/player/properties/biped.md)
- `<player>.rating : number (read-only)` — The player's Arena rating. — [doc](../docs/script/api/player/properties/rating.md)
- `<player>.score : number` — The player's current score. — [doc](../docs/script/api/player/properties/score.md)
- `<player>.script_stat[n] : number` — The value of a scripted Post-Game Carnage Report stat for this player. — [doc](../docs/script/api/player/properties/script_stat.md)
- `<player>.team : team` — The player's owner team. — [doc](../docs/script/api/player/properties/team.md)
- `<player>.unknown_09 : number` — The player's money, to spend on requisitings as part of an unimplemented gameplay system. — [doc](../docs/script/api/player/properties/unknown_09.md)

**Accessors**

- `<player>.frag_grenades : number` — The player's current frag grenade count. — [doc](../docs/script/api/player/accessors/frag_grenades.md)
- `<player>.plasma_grenades : number` — The player's current plasma grenade count. — [doc](../docs/script/api/player/accessors/plasma_grenades.md)

**Conditions**

- `<player>.assisted_kill_of(victim: player) [condition: use in `if`]` — Checks whether one player assisted another in killing a third. — [doc](../docs/script/api/player/conditions/assisted_kill_of.md)
- `<player>.is_elite() [condition: use in `if`]` — Checks whether a player's current species is Elite. — [doc](../docs/script/api/player/conditions/is_elite.md)
- `<player>.is_fireteam_leader() [condition: use in `if`]` — This function always returns false. — [doc](../docs/script/api/player/conditions/is_fireteam_leader.md)
- `<player>.is_monitor() [condition: use in `if`]` — Checks whether a player's current species is Monitor. — [doc](../docs/script/api/player/conditions/is_monitor.md)
- `<player>.is_not_respawning() [condition: use in `if`]` — Checks whether a player is not respawning. — [doc](../docs/script/api/player/conditions/is_not_respawning.md)
- `<player>.is_spartan() [condition: use in `if`]` — Checks whether a player's current species is Spartan. — [doc](../docs/script/api/player/conditions/is_spartan.md)
- `<player>.killer_type_is(types) [condition: use in `if`]` — Check what killed a player. — [doc](../docs/script/api/player/conditions/killer_type_is.md)

**Actions**

- `<player>.add_weapon(weapon: object)` — Give a weapon to a player. — [doc](../docs/script/api/player/actions/add_weapon.md)
- `<player>.apply_traits(traits: traits)` — Apply a set of player traits to a player for the current tick. — [doc](../docs/script/api/player/actions/apply_traits.md)
- `<player>.force_into_vehicle(vehicle: object)` — Force a player into a vehicle if any seat is available. — [doc](../docs/script/api/player/actions/force_into_vehicle.md)
- `<player>.get_armor_ability() -> object` — Identify the player's current Armor Ability. — [doc](../docs/script/api/player/actions/try_get_armor_ability.md)
- `<player>.get_button_time(button) -> number` — MCC-exclusive: Detect whether a player is holding a given button down. Intended for debugging purposes only. — [doc](../docs/script/api/player/actions/get-button-time.md)
- `<player>.get_crosshair_target() -> object` — Identify the object that the player is aiming at, if that object is changing the player's reticle color. — [doc](../docs/script/api/player/actions/get_crosshair_target.md)
- `<player>.get_fireteam() -> number` — Returns the index of the fireteam that a player is on. — [doc](../docs/script/api/player/actions/get_fireteam.md)
- `<player>.get_scoreboard_pos() -> number` — Get a player's position on the scoreboard. — [doc](../docs/script/api/player/actions/get_scoreboard_pos.md)
- `<player>.get_spree_count() -> number` — Get the number of players that someone has killed without dying. — [doc](../docs/script/api/player/actions/get_spree_count.md)
- `<player>.get_vehicle() -> object` — Identify the vehicle that a player is in. — [doc](../docs/script/api/player/actions/try_get_vehicle.md)
- `<player>.get_weapon(which) -> object` — Identify the player's current weapon. — [doc](../docs/script/api/player/actions/try_get_weapon.md)
- `<player>.increment_req_money_by(money: number)` — A development leftover related to a scrapped Requisition system. — [doc](../docs/script/api/player/actions/increment_req_money_by.md)
- `<player>.record_griefer_penalty(penalty amount: number)` — The specific function of this action is not known. Presumably it has something to do with keeping track of bad behavior in-game. — [doc](../docs/script/api/player/actions/record_griefer_penalty.md)
- `<player>.set_biped(biped: object)` — Revoke control of a player's current biped, and grant control of another one. — [doc](../docs/script/api/player/actions/set_biped.md)
- `<player>.set_co_op_spawning(enable: bool)` — Control whether a player uses co-op spawning. — [doc](../docs/script/api/player/actions/set_co_op_spawning.md)
- `<player>.set_fireteam(index: number)` — Sets a player's current fireteam index. — [doc](../docs/script/api/player/actions/set_fireteam.md)
- `<player>.set_loadout_palette(palette)` — Sets which loadout palette a player can select loadouts from. — [doc](../docs/script/api/player/actions/set_loadout_palette.md)
- `<player>.set_objective_allegiance_icon(icon: engine-icon)` — Change the round card's icon. — [doc](../docs/script/api/player/actions/set_round_card_icon.md)
- `<player>.set_objective_allegiance_name(text: format-string)` — Change the round card's icon caption. — [doc](../docs/script/api/player/actions/set_round_card_text.md)
- `<player>.set_objective_text(text: format-string)` — Change the round card's description text. — [doc](../docs/script/api/player/actions/set_round_card_title.md)
- `<player>.set_primary_respawn_object(respawn: object)` — This function appears to set a player's default respawn object, when co-op spawning is enabled. — [doc](../docs/script/api/player/actions/set_primary_respawn_object.md)
- `<player>.set_req_purchase_modes(modes, enable: number)` — A development leftover related to a scrapped Requisition system. — [doc](../docs/script/api/player/actions/set_req_purchase_modes.md)
- `<player>.set_requisition_palette(palette)` — A development leftover related to a scrapped Requisition system. — [doc](../docs/script/api/player/actions/set_requisition_palette.md)
- `<player>.set_respawn_vehicle(vehicle type: object_type)` — MCC-exclusive: Automatically spawn players inside of vehicles, without having to manually create vehicles and force players into them. — (no page; XML only)
- `<player>.set_vehicle_spawning_enabled(enable: bool)` — MCC-exclusive: Although intended to let you control whether players spawn in vehicles or not, this function doesn't appear to actually do anything. — [doc](../docs/script/api/player/actions/set-vehicle-spawning-enabled.md)
- `<player>.try_get_death_damage_mod() -> number` — Identify the modifier for the damage that killed this player. — [doc](../docs/script/api/player/actions/try_get_death_damage_mod.md)
- `<player>.try_get_death_damage_type() -> number` — Identify the type of damage that killed this player. — [doc](../docs/script/api/player/actions/try_get_death_damage_type.md)
- `<player>.try_get_killer() -> player` — Identify the player who killed this player. — [doc](../docs/script/api/player/actions/try_get_killer.md)

## Sound (`sound`, type)

A sound to play.

Overview: [docs/script/api/sound.md](../docs/script/api/sound.md)

## Team (`team`, type)

A team.

Overview: [docs/script/api/team.md](../docs/script/api/team.md)

**Propertys**

- `<team>.score : number` — The team's current score. — [doc](../docs/script/api/team/properties/score.md)
- `<team>.script_stat[n] : number` — The value of a scripted Post-Game Carnage Report stat for this player. — [doc](../docs/script/api/team/properties/script_stat.md)

**Conditions**

- `<team>.has_alliance_status(other: team, status) [condition: use in `if`]` — Check this team's relationship with another team. — [doc](../docs/script/api/team/conditions/has_alliance_status.md)
- `<team>.has_any_players() [condition: use in `if`]` — Check whether a team still has players on it. — [doc](../docs/script/api/team/conditions/has_any_players.md)

**Actions**

- `<team>.get_scoreboard_pos() -> number` — Get a team's position on the scoreboard. — [doc](../docs/script/api/team/actions/get_scoreboard_pos.md)
- `<team>.set_co_op_spawning(enable: bool)` — Control whether a team uses co-op spawning. — [doc](../docs/script/api/team/actions/set_co_op_spawning.md)
- `<team>.set_primary_respawn_object(respawn: object)` — This function appears to set a team's default respawn object, when co-op spawning is enabled. — [doc](../docs/script/api/team/actions/set_primary_respawn_object.md)
- `<team>.set_respawn_vehicle(vehicle type: object_type)` — MCC-exclusive: Automatically spawn players inside of vehicles, without having to manually create vehicles and force players into them. — (no page; XML only)
- `<team>.set_vehicle_spawning_enabled(enable: bool)` — MCC-exclusive: Although intended to let you control whether players spawn in vehicles or not, this function doesn't appear to actually do anything. — (no page; XML only)

## Timer (`timer`, type)

A variable meant to represent time. It can be set to count up or down.

Overview: [docs/script/api/timer.md](../docs/script/api/timer.md)

**Conditions**

- `<timer>.is_zero() [condition: use in `if`]` — Checks whether the timer's value is zero. — [doc](../docs/script/api/timer/conditions/is_zero.md)

**Actions**

- `<timer>.reset()` — Reset a timer to its initial value. — [doc](../docs/script/api/timer/actions/reset.md)
- `<timer>.set_rate(rate)` — Set the rate and direction in which the timer advances. — [doc](../docs/script/api/timer/actions/set_rate.md)

## Variant ID (`variant-string-id`, type)

A predefined value which can refer to an object variant or to an animation name.

Overview: [docs/script/api/variant-string-id.md](../docs/script/api/variant-string-id.md)

## Waypoint Icon (`waypoint-icon`, type)

An icon name suitable for use with an object waypoint, along with additional data as appropriate.

Overview: [docs/script/api/waypoint-icon.md](../docs/script/api/waypoint-icon.md)

## HUD Widget Icon (`widget-icon`, type)

An icon name that can be displayed on a HUD widget

Overview: [docs/script/api/widget-icon.md](../docs/script/api/widget-icon.md)

## HUD Widget (`widget`, type)

A script-defined HUD widget.

Overview: [docs/script/api/widget.md](../docs/script/api/widget.md)

**Actions**

- `<widget>.set_icon(icon: widget-icon)` — Set the HUD widget's icon. — [doc](../docs/script/api/widget/actions/set_icon.md)
- `<widget>.set_meter_params(type)` — Set the HUD widget's meter parameters. — [doc](../docs/script/api/widget/actions/set_meter_params.md)
- `<widget>.set_text(text: format-string)` — Set the HUD widget's text. — [doc](../docs/script/api/widget/actions/set_text.md)
- `<widget>.set_value_text(text: format-string)` — Set the HUD widget's value text. — [doc](../docs/script/api/widget/actions/set_value_text.md)
- `<widget>.set_visibility(who: player, visible: bool)` — Control whether a player can see this HUD widget. — [doc](../docs/script/api/widget/actions/set_visibility.md)
