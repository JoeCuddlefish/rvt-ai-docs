---
title: "game"
section: "Script API reference"
path: "docs/script/api/ns_game.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/ns_game.html"
api_kind: "namespace"
name: "game"
---

# game

Contains game state values and functions for managing game state.

## Members

[betrayal_booting](ns_game/betrayal_booting.md)  
Whether Betrayal Booting is enabled.

[betrayal_penalty](ns_game/betrayal_penalty.md)  
The betrayal penalty time for respawning players, in seconds.

[current_round](ns_game/current_round.md)  
The current round number.

[dead_players_can_talk](ns_game/dead_players_can_talk.md)  
Whether dead players can talk.

[dont_team_restrict_chat](ns_game/dont_team_restrict_chat.md)  
Whether chat is team-restricted.

[fireteams_enabled](ns_game/fireteams_enabled.md)  
Whether fireteams are enabled.

[friendly_fire](ns_game/friendly_fire.md)  
Whether Friendly Fire is enabled.

[grace_period_time](ns_game/grace_period_time.md)  
The amount of Grace Period time.

[grace_period_timer](ns_game/grace_period_timer.md)  
The current round's remaining Grace Period time.

[grenades_enabled](ns_game/grenades_enabled.md)  
Whether Grenades on Map is enabled or not.

[indestructible_vehicles](ns_game/indestructible_vehicles.md)  
Whether Indestructible Vehicles are enabled or not.

[lives_per_round](ns_game/lives_per_round.md)  
The number of lives each player has per round, as set in the Custom Game options.

[loadout_cam_time](ns_game/loadout_cam_time.md)  
The Initial Loadout Camera duration.

[perfection_enabled](ns_game/perfection_enabled.md)  
Indicates whether it is possible to earn a Perfection Medal in this game variant.

[powerup_duration_blue](ns_game/powerup_duration_blue.md)  
The duration of the Blue Powerup (active camo), in seconds.

[powerup_duration_red](ns_game/powerup_duration_red.md)  
The duration of the Red Powerup (overshields), in seconds.

[powerup_duration_yellow](ns_game/powerup_duration_yellow.md)  
The duration of the Yellow Powerup (custom), in seconds.

[proximity_voice](ns_game/proximity_voice.md)  
Whether Proximity Voice is enabled.

[respawn_growth](ns_game/respawn_growth.md)  
The base respawn growth time for all players, in seconds.

[respawn_time](ns_game/respawn_time.md)  
The base respawn time for all players, in seconds.

[respawn_traits_time](ns_game/respawn_traits_time.md)  
The number of seconds a player has Respawn Traits for.

[round_limit](ns_game/round_limit.md)  
The number of rounds.

[round_time_limit](ns_game/round_time_limit.md)  
The round time limit.

[round_timer](ns_game/round_timer.md)  
The current round's remaining time.

[rounds_to_win](ns_game/rounds_to_win.md)  
The number of rounds that a player or team must win in order to win the match.

[score_to_win](ns_game/score_to_win.md)  
The score to win.

[sudden_death_time](ns_game/sudden_death_time.md)  
The amount of Sudden Death time.

[sudden_death_timer](ns_game/sudden_death_timer.md)  
The current round's remaining Sudden Death time.

[suicide_penalty](ns_game/suicide_penalty.md)  
The suicide penalty time for respawning players, in seconds.

[symmetry](ns_game/symmetry.md)  
Whether this match is symmetric.

[symmetry_get](ns_game/symmetry_get.md)  
Whether this match is symmetric.

[team_lives_per_round](ns_game/team_lives_per_round.md)  
The number of lives each team has per round, as set in the Custom Game options.

[teams_enabled](ns_game/teams_enabled.md)  
Whether teams are enabled.

## Member actions

[end_round](ns_game/actions/end_round.md)  
Ends the round.

[hs_function_call](ns_game/actions/hs_function_call.md)  
MCC-exclusive: Call HaloScript functions made available by the current map; intended for mods that rely on map-and-Megalo pairs.

[play_sound_for](ns_game/actions/play_sound_for.md)  
Play a sound.

[show_message_to a.k.a. hud_post_message](ns_game/actions/show_message_to.md)  
Display a message in the kill feed.
