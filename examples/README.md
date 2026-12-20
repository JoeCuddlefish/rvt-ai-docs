# Commented gametypes (examples)

Commented Megalo scripts for Halo: Reach's built-in gametypes and a few other variants. Each file is a complete script you can read as a worked example. They come from the *Commented Game Variants* page of the [sopitive/ReachVariantEditor](https://sopitive.github.io/ReachVariantEditor/concepts/game-variants.html) fork. They were written for older RVT versions, so some may use older function names; `api/api.json` lists those as aliases.

<!-- community -->
These were added from the community and are not on that page. They are shared with their authors' permission and belong to them, and the CC0 license does not cover them:

- [Forge Race](gametypes/forge_race.txt), by Sofasleeper5: Players take turns buying objects to build a track and racing on it.
- [Pictionary](gametypes/pictionary.txt), by Sofasleeper5: One player draws by shooting blocks, and the others stand in the zone with the right answer.
- [Prop Hunt Revamped](gametypes/prop_hunt_revamped.txt), by Sofasleeper5: Props disguise themselves as the nearest Forge object and score by staying close to hunters.
- [Quarantine](gametypes/quarantine.txt), by Gamergotten: Co-op survival against scripted zombies, with buyable doors, weapons and a store.
- [Run From Joe](gametypes/run_from_joe.txt), by EliteCuddlefish: A checkpoint chase where falling behind Joe is fatal.

The details below were extracted automatically from each script. Function matching is by name, so a function shared by several types (for example `set_waypoint_icon`) is counted wherever that name is called.

## Alpha Zombies
File: [examples/gametypes/alpha_zombies.txt](gametypes/alpha_zombies.txt) · 414 lines · 1 HUD widgets · 4 trait sets

Script option aliases: `opt_zombie_count`, `opt_last_man_standing`, `opt_safe_havens`, `opt_haven_timer`, `opt_zombie_win_points`, `opt_survivor_win_points`, `opt_haven_points`, `opt_kill_points`, `opt_suicide_points`, `opt_betrayal_points`, `opt_zombie_kill_points`, `opt_last_man_points`, `opt_suicides_to_zombies`, `opt_alpha_zombies`
Functions used: `game.end_round`, `get_random_object`, `object.has_forge_label`, `object.is_in_use`, `object.kill`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `send_incident`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Assault
File: [examples/gametypes/assault.txt](gametypes/assault.txt) · 792 lines · 3 HUD widgets · 2 trait sets

Script option aliases: `opt_sides`, `opt_arm_time`, `opt_fuse_time`, `opt_disarm_time`, `opt_reset_time`, `opt_reset_on_disarm`, `opt_carrier_cooldown`
Events: `on pregame`
Functions used: `game.end_round`, `object.attach_to`, `object.delete`, `object.detach`, `object.enable_spawn_zone`, `object.get_carrier`, `object.is_of_type`, `object.is_out_of_bounds`, `object.kill`, `object.place_at_me`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.apply_traits`, `player.get_weapon`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_allegiance_icon`, `player.set_objective_allegiance_name`, `player.set_objective_text`, `player.try_get_killer`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## CTF TU
File: [examples/gametypes/ctf_tu.txt](gametypes/ctf_tu.txt) · 848 lines · 3 HUD widgets · 2 trait sets

Script option aliases: `opt_flag_return_time`, `opt_flag_return_points`, `opt_flag_reset_time`, `opt_sides`, `opt_enemy_flag_points`, `opt_neutral_flag_points`, `opt_kill_points`, `opt_carrier_kill_bonus`, `opt_flag_at_home`, `opt_carrier_cooldown`, `opt_super_shields`, `opt_flag_return_radius`, `opt_flag_preserve_radius`
Events: `on pregame`
Functions used: `game.end_round`, `object.attach_to`, `object.delete`, `object.enable_spawn_zone`, `object.get_carrier`, `object.get_distance_to`, `object.has_forge_label`, `object.is_in_use`, `object.is_of_type`, `object.is_out_of_bounds`, `object.place_at_me`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.get_vehicle`, `player.get_weapon`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_allegiance_icon`, `player.set_objective_allegiance_name`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `rand`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_icon`, `widget.set_text`, `widget.set_visibility`

## Escalation Slayer
File: [examples/gametypes/escalation_slayer.txt](gametypes/escalation_slayer.txt) · 640 lines · 2 HUD widgets · 3 trait sets

Script option aliases: `opt_super_shields`, `opt_weapon_suite`, `opt_weapon_swap_time`, `opt_points_per_weapon`, `opt_assassination_behavior`, `opt_grenade_stick_behavior`, `opt_catch_up_timer`, `opt_headshot_bonus`
Events: `on init`
Functions used: `game.end_round`, `game.show_message_to`, `object.add_weapon`, `object.delete`, `object.place_at_me`, `object.remove_weapon`, `object.set_pickup_permissions`, `player.add_weapon`, `player.apply_traits`, `player.get_scoreboard_pos`, `player.get_weapon`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_death_damage_type`, `player.try_get_killer`, `rand`, `send_incident`, `team.get_scoreboard_pos`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Forge Race
File: [examples/gametypes/forge_race.txt](gametypes/forge_race.txt) · 1670 lines · 4 HUD widgets · 10 trait sets · by Sofasleeper5

Events: `on init`, `on local`
Functions used: `game.end_round`, `game.play_sound_for`, `game.show_message_to`, `get_random_object`, `object.add_weapon`, `object.attach_to`, `object.copy_rotation_from`, `object.delete`, `object.detach`, `object.is_in_use`, `object.is_of_type`, `object.kill`, `object.place_at_me`, `object.push_upward`, `object.remove_weapon`, `object.set_invincibility`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_range`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.add_weapon`, `player.apply_traits`, `player.get_armor_ability`, `player.get_weapon`, `player.killer_type_is`, `player.set_biped`, `player.set_objective_text`, `rand`, `send_incident`, `set_scenario_interpolator_state`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_meter_params`, `widget.set_text`, `widget.set_value_text`, `widget.set_visibility`

## Freeze Tag
File: [examples/gametypes/freeze_tag.txt](gametypes/freeze_tag.txt) · 1051 lines · 3 HUD widgets · 7 trait sets

Script option aliases: `opt_thaw_time`, `opt_sweater_time`, `opt_ctf_enabled`, `opt_flag_delay`, `opt_flag_reset`
Events: `on init`, `on pregame`
Functions used: `game.end_round`, `game.show_message_to`, `object.add_weapon`, `object.attach_to`, `object.delete`, `object.enable_spawn_zone`, `object.get_carrier`, `object.get_distance_to`, `object.has_forge_label`, `object.is_in_use`, `object.is_of_type`, `object.is_out_of_bounds`, `object.place_at_me`, `object.remove_weapon`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.add_weapon`, `player.apply_traits`, `player.get_armor_ability`, `player.get_weapon`, `player.is_elite`, `player.is_not_respawning`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `rand`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Headhunter
File: [examples/gametypes/headhunter.txt](gametypes/headhunter.txt) · 484 lines · 1 HUD widgets · 2 trait sets

Script option aliases: `opt_drop_points`, `opt_drop_movement`, `opt_instant_win`, `opt_headshots_only`
Events: `on host migration`, `on init`, `on pregame`
Functions used: `game.end_round`, `game.play_sound_for`, `game.show_message_to`, `get_random_object`, `object.delete`, `object.has_forge_label`, `object.is_in_use`, `object.is_out_of_bounds`, `object.place_at_me`, `object.push_upward`, `object.set_pickup_permissions`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.get_vehicle`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `send_incident`, `team.has_alliance_status`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`

## Invasion
File: [examples/gametypes/invasion.txt](gametypes/invasion.txt) · 1461 lines · 1 HUD widgets · 2 trait sets

Script option aliases: `opt_attacking_team`, `opt_p1_objective`, `opt_p1_duration`, `opt_p1_offense_time`, `opt_p1_defense_time`, `opt_p2_objective`, `opt_p2_duration`, `opt_p2_offense_time`, `opt_p2_defense_time`, `opt_p3_objective`, `opt_p3_duration`, `opt_p3_offense_time`, `opt_p3_defense_time`, `opt_animate_cinematic_objects`, `opt_core_return_time`
Events: `on init`, `on local`, `on pregame`
Functions used: `game.end_round`, `game.play_sound_for`, `object.attach_to`, `object.delete`, `object.detach`, `object.get_carrier`, `object.get_distance_to`, `object.is_in_use`, `object.is_of_type`, `object.is_out_of_bounds`, `object.kill`, `object.place_at_me`, `object.set_device_position`, `object.set_device_power`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_spawn_location_fireteams`, `object.set_spawn_location_permissions`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.get_fireteam`, `player.get_vehicle`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_loadout_palette`, `player.set_objective_allegiance_icon`, `player.set_objective_allegiance_name`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_killer`, `send_incident`, `set_scenario_interpolator_state`, `team.has_any_players`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Invasion Breakpoint
File: [examples/gametypes/invasion_breakpoint.txt](gametypes/invasion_breakpoint.txt) · 1478 lines · 1 HUD widgets · 2 trait sets

Script option aliases: `opt_attacking_team`, `opt_p1_objective`, `opt_p1_duration`, `opt_p1_offense_time`, `opt_p1_defense_time`, `opt_p2_objective`, `opt_p2_duration`, `opt_p2_offense_time`, `opt_p2_defense_time`, `opt_p3_objective`, `opt_p3_duration`, `opt_p3_offense_time`, `opt_p3_defense_time`, `opt_animate_cinematic_objects`, `opt_core_return_time`
Events: `on host migration`, `on init`, `on local`, `on pregame`
Functions used: `game.end_round`, `game.play_sound_for`, `object.attach_to`, `object.delete`, `object.detach`, `object.get_carrier`, `object.get_distance_to`, `object.is_in_use`, `object.is_of_type`, `object.is_out_of_bounds`, `object.kill`, `object.place_at_me`, `object.set_device_actual_position`, `object.set_device_position`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_spawn_location_fireteams`, `object.set_spawn_location_permissions`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.get_fireteam`, `player.get_vehicle`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_loadout_palette`, `player.set_objective_allegiance_icon`, `player.set_objective_allegiance_name`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_killer`, `send_incident`, `set_scenario_interpolator_state`, `team.has_any_players`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Invasion Slayer
File: [examples/gametypes/invasion_slayer.txt](gametypes/invasion_slayer.txt) · 570 lines · 0 HUD widgets · 0 trait sets

Script option aliases: `opt_capture_time`, `opt_reinforce_time`, `opt_deadline_t2`, `opt_deadline_t3`, `opt_score_limit_t2`, `opt_score_limit_t3`, `opt_vehicle_limit`, `opt_kill_points`, `opt_suicide_points`, `opt_betrayal_points`, `opt_headshot_bonus`, `opt_pummel_bonus`, `opt_splatter_bonus`, `opt_sticky_bonus`, `opt_spree_bonus`
Events: `on init`, `on pregame`
Functions used: `game.end_round`, `game.play_sound_for`, `game.show_message_to`, `get_random_object`, `object.delete`, `object.place_at_me`, `object.set_device_position`, `object.set_invincibility`, `object.set_progress_bar`, `object.set_shape_visibility`, `object.set_spawn_location_permissions`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.get_fireteam`, `player.get_spree_count`, `player.get_vehicle`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_loadout_palette`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `rand`, `send_incident`, `team.has_any_players`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.reset`, `timer.set_rate`

## Juggernaut
File: [examples/gametypes/juggernaut.txt](gametypes/juggernaut.txt) · 262 lines · 0 HUD widgets · 2 trait sets

Script option aliases: `opt_kill_points`, `opt_jug_kill_points`, `opt_safe_time`
Events: `on host migration`
Functions used: `game.end_round`, `object.add_weapon`, `object.attach_to`, `object.delete`, `object.get_carrier`, `object.is_of_type`, `object.is_out_of_bounds`, `object.place_at_me`, `object.remove_weapon`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `player.add_weapon`, `player.apply_traits`, `player.get_weapon`, `player.is_elite`, `player.is_not_respawning`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_killer`, `send_incident`, `timer.is_zero`, `timer.reset`, `timer.set_rate`

## KOTH TU
File: [examples/gametypes/koth_tu.txt](gametypes/koth_tu.txt) · 749 lines · 0 HUD widgets · 1 trait sets

Script option aliases: `opt_hill_move_time`, `opt_game_style`, `opt_multi_scoring`, `opt_super_shields`
Events: `on host migration`, `on init`, `on object death`
Functions used: `game.end_round`, `get_random_object`, `object.apply_shape_color_from_player_member`, `object.delete`, `object.has_forge_label`, `object.is_in_use`, `object.place_at_me`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.get_vehicle`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `rand`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`

## Oddball
File: [examples/gametypes/oddball.txt](gametypes/oddball.txt) · 532 lines · 0 HUD widgets · 1 trait sets

Script option aliases: `opt_ball_count`, `opt_auto_pickup`, `opt_hot_potato`, `opt_bomb_fuse_time`, `opt_bomb_random_time`
Events: `on host migration`, `on init`
Functions used: `game.end_round`, `get_random_object`, `object.attach_to`, `object.delete`, `object.get_carrier`, `object.is_of_type`, `object.is_out_of_bounds`, `object.kill`, `object.place_at_me`, `object.set_shape`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.apply_traits`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `rand`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`

## Pictionary
File: [examples/gametypes/pictionary.txt](gametypes/pictionary.txt) · 882 lines · 4 HUD widgets · 1 trait sets · by Sofasleeper5

Events: `on local`
Functions used: `game.play_sound_for`, `game.show_message_to`, `get_random_object`, `object.attach_to`, `object.copy_rotation_from`, `object.detach`, `object.get_distance_to`, `object.kill`, `object.set_shape_visibility`, `object.set_waypoint_range`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.killer_type_is`, `player.set_objective_text`, `rand`, `send_incident`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_value_text`, `widget.set_visibility`

## Power Slayer
File: [examples/gametypes/power_slayer.txt](gametypes/power_slayer.txt) · 318 lines · 1 HUD widgets · 4 trait sets

Script option aliases: `opt_hidden_gametype`, `opt_kill_points`, `opt_death_points`, `opt_suicide_points`, `opt_betrayal_points`, `opt_headshot_bonus`, `opt_pummel_bonus`, `opt_assassin_bonus`, `opt_splatter_bonus`, `opt_sticky_bonus`, `opt_spree_bonus`, `opt_powerup_time`
Events: `on init`
Functions used: `game.end_round`, `game.show_message_to`, `object.delete`, `object.get_distance_to`, `object.place_at_me`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_spawn_location_fireteams`, `object.set_spawn_location_permissions`, `player.apply_traits`, `player.get_spree_count`, `player.is_elite`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_loadout_palette`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_death_damage_mod`, `player.try_get_death_damage_type`, `player.try_get_killer`, `rand`, `send_incident`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Prop Hunt Revamped
File: [examples/gametypes/prop_hunt_revamped.txt](gametypes/prop_hunt_revamped.txt) · 239 lines · 2 HUD widgets · 1 trait sets · by Sofasleeper5

Script option aliases: `prop_min_point_distance`, `kill_points`, `killed_points`
Events: `on local`
Functions used: `game.end_round`, `game.show_message_to`, `object.add_weapon`, `object.attach_to`, `object.copy_rotation_from`, `object.delete`, `object.detach`, `object.get_distance_to`, `object.is_in_use`, `object.is_of_type`, `object.kill`, `object.place_at_me`, `object.set_scale`, `player.add_weapon`, `player.apply_traits`, `player.get_armor_ability`, `player.get_weapon`, `player.killer_type_is`, `player.set_objective_text`, `player.try_get_killer`, `send_incident`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_value_text`, `widget.set_visibility`

## Quarantine
File: [examples/gametypes/quarantine.txt](gametypes/quarantine.txt) · 2430 lines · 4 HUD widgets · 4 trait sets · by Gamergotten

Events: `on local`, `on object death`
Functions used: `game.end_round`, `game.play_sound_for`, `game.show_message_to`, `object.add_weapon`, `object.apply_shape_color_from_player_member`, `object.attach_to`, `object.copy_rotation_from`, `object.delete`, `object.detach`, `object.face_toward`, `object.get_carrier`, `object.get_distance_to`, `object.get_speed`, `object.has_forge_label`, `object.is_of_type`, `object.kill`, `object.place_at_me`, `object.place_between_me_and`, `object.push_upward`, `object.remove_weapon`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_spawn_location_permissions`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_range`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.add_weapon`, `player.apply_traits`, `player.get_weapon`, `player.killer_type_is`, `player.set_biped`, `player.set_co_op_spawning`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_killer`, `rand`, `send_incident`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_meter_params`, `widget.set_text`, `widget.set_value_text`, `widget.set_visibility`

## Race
File: [examples/gametypes/race.txt](gametypes/race.txt) · 703 lines · 3 HUD widgets · 0 trait sets

Script option aliases: `opt_lap_count`, `opt_vehicle`, `opt_landmines`
Events: `on double host migration`, `on init`, `on local`
Functions used: `game.end_round`, `game.show_message_to`, `object.delete`, `object.get_distance_to`, `object.get_speed`, `object.kill`, `object.place_at_me`, `object.set_invincibility`, `object.set_shape`, `object.set_shape_visibility`, `object.set_spawn_location_permissions`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_range`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.force_into_vehicle`, `player.get_scoreboard_pos`, `player.get_vehicle`, `player.is_elite`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_loadout_palette`, `player.set_objective_text`, `player.set_primary_respawn_object`, `send_incident`, `team.get_scoreboard_pos`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Rally
File: [examples/gametypes/rally.txt](gametypes/rally.txt) · 290 lines · 1 HUD widgets · 0 trait sets

Script option aliases: `opt_landmines`
Events: `on init`, `on local`
Functions used: `game.end_round`, `game.show_message_to`, `get_random_object`, `object.delete`, `object.get_distance_to`, `object.get_speed`, `object.kill`, `object.place_at_me`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_range`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.force_into_vehicle`, `player.get_vehicle`, `player.killer_type_is`, `player.set_objective_text`, `send_incident`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Rocket Hog Race
File: [examples/gametypes/rocket_hog_race.txt](gametypes/rocket_hog_race.txt) · 623 lines · 4 HUD widgets · 3 trait sets

Script option aliases: `opt_landmines`, `opt_teleport_time`, `opt_hill_order`, `opt_vehicle`
Events: `on init`, `on local`
Functions used: `game.end_round`, `game.play_sound_for`, `game.show_message_to`, `get_random_object`, `object.delete`, `object.get_distance_to`, `object.get_orientation`, `object.get_speed`, `object.kill`, `object.place_at_me`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_range`, `object.set_waypoint_text`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.force_into_vehicle`, `player.get_vehicle`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_killer`, `send_incident`, `team.has_any_players`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Run From Joe
File: [examples/gametypes/run_from_joe.txt](gametypes/run_from_joe.txt) · 272 lines · 1 HUD widgets · 2 trait sets · by EliteCuddlefish

Functions used: `game.end_round`, `game.show_message_to`, `object.copy_rotation_from`, `object.delete`, `object.is_of_type`, `object.kill`, `object.place_at_me`, `object.set_scale`, `object.set_shape`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.killer_type_is`, `player.set_biped`, `player.set_objective_text`, `player.try_get_killer`, `send_incident`, `timer.is_zero`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`

## Scarab
File: [examples/gametypes/scarab.txt](gametypes/scarab.txt) · 2445 lines · 2 HUD widgets · 0 trait sets

Script option aliases: `core_health`, `leg_health`, `building_health`, `maximum_recover_time`
Events: `on local`, `on object death`
Functions used: `game.play_sound_for`, `game.show_message_to`, `get_random_object`, `object.attach_to`, `object.copy_rotation_from`, `object.delete`, `object.detach`, `object.face_toward`, `object.get_distance_to`, `object.get_speed`, `object.has_forge_label`, `object.is_out_of_bounds`, `object.kill`, `object.place_at_me`, `object.place_between_me_and`, `object.push_upward`, `object.remove_weapon`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_text`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.force_into_vehicle`, `player.get_vehicle`, `player.set_biped`, `rand`, `set_scenario_interpolator_state`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_value_text`, `widget.set_visibility`

## Skeeball
File: [examples/gametypes/skeeball.txt](gametypes/skeeball.txt) · 229 lines · 0 HUD widgets · 0 trait sets

Script option aliases: `opt_ball_location_visible`
Functions used: `game.end_round`, `game.show_message_to`, `get_random_object`, `object.delete`, `object.get_speed`, `object.is_out_of_bounds`, `object.place_at_me`, `object.push_upward`, `object.set_pickup_permissions`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.is_elite`, `player.set_loadout_palette`, `player.set_objective_text`, `rand`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`

## Slayer
File: [examples/gametypes/slayer.txt](gametypes/slayer.txt) · 209 lines · 0 HUD widgets · 1 trait sets

Script option aliases: `opt_hidden_gametype`, `opt_kill_points`, `opt_death_points`, `opt_suicide_points`, `opt_betrayal_points`, `opt_leader_kill_bonus`, `opt_headshot_bonus`, `opt_pummel_bonus`, `opt_assassin_bonus`, `opt_splatter_bonus`, `opt_sticky_bonus`, `opt_spree_bonus`
Events: `on init`
Functions used: `game.end_round`, `object.delete`, `object.get_distance_to`, `player.apply_traits`, `player.get_scoreboard_pos`, `player.get_spree_count`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_death_damage_type`, `player.try_get_killer`, `send_incident`, `team.get_scoreboard_pos`, `timer.is_zero`, `timer.set_rate`

## Slayer TU
File: [examples/gametypes/slayer_tu.txt](gametypes/slayer_tu.txt) · 394 lines · 0 HUD widgets · 1 trait sets

Script option aliases: `opt_hidden_gametype`, `opt_kill_points`, `opt_death_points`, `opt_suicide_points`, `opt_betrayal_points`, `opt_leader_kill_bonus`, `opt_headshot_bonus`, `opt_pummel_bonus`, `opt_assassin_bonus`, `opt_splatter_bonus`, `opt_sticky_bonus`, `opt_spree_bonus`, `opt_super_shields`
Events: `on init`
Functions used: `game.end_round`, `object.delete`, `object.get_distance_to`, `object.has_forge_label`, `object.is_in_use`, `object.place_at_me`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_spawn_location_fireteams`, `object.set_spawn_location_permissions`, `player.apply_traits`, `player.get_armor_ability`, `player.get_scoreboard_pos`, `player.get_spree_count`, `player.get_vehicle`, `player.is_elite`, `player.killer_type_is`, `player.set_co_op_spawning`, `player.set_loadout_palette`, `player.set_objective_text`, `player.set_primary_respawn_object`, `player.try_get_death_damage_mod`, `player.try_get_death_damage_type`, `player.try_get_killer`, `rand`, `send_incident`, `team.get_scoreboard_pos`, `team.set_co_op_spawning`, `team.set_primary_respawn_object`, `timer.is_zero`, `timer.set_rate`

## Speedflag
File: [examples/gametypes/speedflag.txt](gametypes/speedflag.txt) · 554 lines · 2 HUD widgets · 1 trait sets

Script option aliases: `opt_flag_return_time`, `opt_flag_reset_time`, `opt_sides`, `opt_flag_at_home`
Events: `on pregame`
Functions used: `game.end_round`, `get_random_object`, `object.attach_to`, `object.copy_rotation_from`, `object.delete`, `object.detach`, `object.enable_spawn_zone`, `object.get_distance_to`, `object.is_of_type`, `object.is_out_of_bounds`, `object.place_at_me`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_allegiance_icon`, `player.set_objective_allegiance_name`, `player.set_objective_text`, `player.try_get_killer`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_icon`, `widget.set_text`, `widget.set_visibility`

## Speedpile
File: [examples/gametypes/speedpile.txt](gametypes/speedpile.txt) · 266 lines · 1 HUD widgets · 1 trait sets

Events: `on object death`
Functions used: `game.end_round`, `get_random_object`, `object.attach_to`, `object.copy_rotation_from`, `object.delete`, `object.detach`, `object.is_out_of_bounds`, `object.place_at_me`, `object.set_pickup_permissions`, `object.set_scale`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_text`, `send_incident`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_icon`, `widget.set_text`, `widget.set_visibility`

## Stockpile
File: [examples/gametypes/stockpile.txt](gametypes/stockpile.txt) · 423 lines · 0 HUD widgets · 2 trait sets

Script option aliases: `opt_collect_time`, `opt_flag_count`, `opt_flag_placement`, `opt_synchronize`, `opt_lock_flags`, `opt_carry_cooldown`
Events: `on host migration`, `on init`
Functions used: `game.end_round`, `get_random_object`, `object.attach_to`, `object.delete`, `object.get_carrier`, `object.get_distance_to`, `object.is_of_type`, `object.is_out_of_bounds`, `object.place_at_me`, `object.set_invincibility`, `object.set_pickup_permissions`, `object.set_shape`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_timer`, `object.set_waypoint_visibility`, `object.set_weapon_pickup_priority`, `object.shape_contains`, `player.apply_traits`, `player.get_scoreboard_pos`, `player.get_weapon`, `player.is_elite`, `player.set_loadout_palette`, `player.set_objective_text`, `send_incident`, `team.get_scoreboard_pos`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`

## Territories
File: [examples/gametypes/territories.txt](gametypes/territories.txt) · 680 lines · 1 HUD widgets · 1 trait sets

Script option aliases: `opt_symmetry`, `opt_terr_count`, `opt_capture_time`, `opt_contested_scoring`, `opt_capture_lock`
Events: `on host migration`, `on pregame`
Functions used: `game.end_round`, `game.show_message_to`, `object.attach_to`, `object.delete`, `object.has_forge_label`, `object.is_in_use`, `object.is_of_type`, `object.place_at_me`, `object.set_pickup_permissions`, `object.set_progress_bar`, `object.set_shape_visibility`, `object.set_waypoint_icon`, `object.set_waypoint_priority`, `object.set_waypoint_visibility`, `object.shape_contains`, `player.apply_traits`, `player.get_armor_ability`, `player.get_vehicle`, `player.is_elite`, `player.killer_type_is`, `player.set_loadout_palette`, `player.set_objective_allegiance_icon`, `player.set_objective_allegiance_name`, `player.set_objective_text`, `player.try_get_death_damage_mod`, `player.try_get_killer`, `send_incident`, `team.has_any_players`, `timer.is_zero`, `timer.reset`, `timer.set_rate`, `widget.set_text`, `widget.set_visibility`
