---
title: "Content not in any namespace"
section: "Script API reference"
path: "docs/script/api/ns_unnamed.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/ns_unnamed.html"
api_kind: "namespace"
name: "unnamed"
---

# Content not in any namespace

Contains various utility functions.

## Members

[current_object](ns_unnamed/current_object.md)  
The current object in a `for each object` or `for each object with label` loop.

[current_player](ns_unnamed/current_player.md)  
The current player in a `for each player` or `for each player randomly` loop.

[current_team](ns_unnamed/current_team.md)  
The current team in a `for each team` loop.

[death_event_damage_type](ns_unnamed/death_event_damage_type.md)  
During an [object death event](../events.md), this is the damage type that killed the object. It is presumed to be a [damage reporting type](ns_enums/damage_reporting_type.md); testing is pending.

[hud_player](ns_unnamed/hud_player.md)  
This value can be used with HUD widgets and object waypoints to display different information for each player. It refers to the player that the widget or waypoint is being shown to.

[hud_player_team](ns_unnamed/hud_player_team.md)  
This value's precise meaning is unknown, but it can presumably be used with HUD widgets and object waypoints to display different information for each player.

[hud_target_object](ns_unnamed/hud_target_object.md)  
This value can be used with object waypoint text to display values related to the object that has the waypoint.

[hud_target_object_team](ns_unnamed/hud_target_object_team.md)  
This value is believed to refer to the owner team for `hud_target_object`.

[hud_target_player](ns_unnamed/hud_target_player.md)  
This value's precise meaning is unknown, but it can presumably be used with HUD widgets and object waypoints to display different information for each player.

[hud_target_player_team](ns_unnamed/hud_target_player_team.md)  
This value's precise meaning is unknown, but it can presumably be used with HUD widgets and object waypoints to display different information for each player.

[killed_object](ns_unnamed/killed_object.md)  
During an [object death event](../events.md), this is the killed object.

[killer_object](ns_unnamed/killer_object.md)  
During an [object death event](../events.md), this is the killer object.

[killer_player](ns_unnamed/killer_player.md)  
During an [object death event](../events.md), this is the killer player.

[neutral_team](ns_unnamed/neutral_team.md)  
A value that can be used to refer to Neutral Team.

[no_object](ns_unnamed/no_object.md)  
A value which represents "none," usable where an object variable can appear.

[no_player](ns_unnamed/no_player.md)  
A value which represents "none," usable where an player variable can appear.

[no_team](ns_unnamed/no_team.md)  
A value which represents "none," usable where a team variable can appear. It is not the same as `neutral_team`.

[no_widget](ns_unnamed/no_widget.md)  
A value which represents "none," usable where a HUD widget can appear.

[player\[`n`\]](ns_unnamed/player.md)  
Allows direct access to all sixteen possible active players in a match.

[script_option\[`n`\]](ns_unnamed/script_option.md)  
Allows scripts to access the value of scripted Custom Game options.

[script_traits\[`n`\]](ns_unnamed/script_traits.md)  
One of the sixteen sets of player traits available to scripts.

[script_widget\[`n`\]](ns_unnamed/script_widget.md)  
One of the four HUD widgets available to scripts.

[team\[`n`\]](ns_unnamed/team.md)  
Allows direct access to all eight possible teams in a match.

[unk_15_team](ns_unnamed/unk_15_team.md)  
Unknown, and potentially unused.

## Member actions

[debug_break](ns_unnamed/actions/debug_break.md)  
A non-functional debugging tool. In Halo: Reach's debug builds, this probably broke into a debugger.

[debug_force_player_view_count](ns_unnamed/actions/debug_force_player_view_count.md)  
A non-functional debugging tool.

[debug_print](ns_unnamed/actions/debug_print.md)  
A non-functional debugging tool. In Halo: Reach's debug builds, this probably writes a message to some log file.

[debug_set_tracing_enabled](ns_unnamed/actions/debug_set_tracing_enabled.md)  
A non-functional debugging tool. In Halo: Reach's debug builds, this probably set whether tracing was enabled.

[get_random_object](ns_unnamed/actions/get_random_object.md)  
Get a random object on the map with the specified Forge label.

[insert_theater_film_marker](ns_unnamed/actions/insert_theater_film_marker.md)  
Unknown.

[rand](ns_unnamed/actions/rand.md)  
Generates a random number.

[send_incident](ns_unnamed/actions/send_incident.md)  
Send an incident.

[send_incident (with integer)](ns_unnamed/actions/send_incident__int.md)  
Send an incident.

[set_scenario_interpolator_state](ns_unnamed/actions/set_scenario_interpolator_state.md)  
Set the state value for a map-defined "scenario interpolator."
