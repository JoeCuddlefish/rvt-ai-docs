---
title: "Player"
section: "Script API reference"
path: "docs/script/api/player.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player.html"
api_kind: "type"
name: "player"
---

# Player

Player variables refer to players that are participating in the match, or that have participated in the match and since quit. Note that a "player" is distinct from a "player model," or "biped:" if the game has just started and you're still selecting a loadout, then you (the player) still exist even though you're not physically present on the map (you have no biped).

There are eight global player variables, numbered from 0 to 7, which can be accessed as `global.player[n]`.

This type contains nested variables. There are 8 nested [numbers](number.md), 4 nested [objects](object.md), 4 nested [players](player.md), 4 nested [teams](team.md), and 4 nested [timers](timer.md) available.

## Properties

[biped](player/properties/biped.md)  
The player's current biped.

[rating](player/properties/rating.md)  
The player's Arena rating.

[score](player/properties/score.md)  
The player's current score.

[script_stat\[`n`\]](player/properties/script_stat.md)  
The value of a scripted Post-Game Carnage Report stat for this player.

[team](player/properties/team.md)  
The player's owner team.

[unknown_09](player/properties/unknown_09.md)  
Unknown. Possibly the player's requisition money.

## Accessors

[frag_grenades](player/accessors/frag_grenades.md)  
The player's current frag grenade count.

[plasma_grenades](player/accessors/plasma_grenades.md)  
The player's current plasma grenade count.

## Member conditions

[assisted_kill_of](player/conditions/assisted_kill_of.md)  
Checks whether one player assisted another in killing a third.

[is_elite](player/conditions/is_elite.md)  
Checks whether a player's current species is Elite.

[is_fireteam_leader](player/conditions/is_fireteam_leader.md)  
This function always returns false.

[is_monitor](player/conditions/is_monitor.md)  
Checks whether a player's current species is Monitor.

[is_not_respawning](player/conditions/is_not_respawning.md)  
Checks whether a player *is not* respawning.

[is_spartan](player/conditions/is_spartan.md)  
Checks whether a player's current species is Spartan.

[killer_type_is](player/conditions/killer_type_is.md)  
Check what killed a player.

## Member actions

[add_weapon](player/actions/add_weapon.md)  
Give a weapon to a player.

[apply_traits](player/actions/apply_traits.md)  
Apply a set of player traits to a player for the current tick.

[force_into_vehicle](player/actions/force_into_vehicle.md)  
Force a player into a vehicle if any seat is available.

[get_button_time a.k.a. get_button_press_duration](player/actions/get-button-time.md)  
Get the number of ticks a player has been pressing a button.

[get_crosshair_target](player/actions/get_crosshair_target.md)  
Identify the object that the player is aiming at, if that object is changing the player's reticle color.

[get_fireteam](player/actions/get_fireteam.md)  
Returns the index of the fireteam that a player is on.

[get_scoreboard_pos](player/actions/get_scoreboard_pos.md)  
Get a player's position on the scoreboard.

[get_spree_count](player/actions/get_spree_count.md)  
Get the number of players that someone has killed without dying.

[increment_req_money_by](player/actions/increment_req_money_by.md)  
A development leftover related to a scrapped Requisition system.

[record_griefer_penalty](player/actions/record_griefer_penalty.md)  
The specific function of this action is not known. Presumably it has something to do with keeping track of bad behavior in-game.

[set_biped](player/actions/set_biped.md)  
Revoke control of a player's current biped, and grant control of another one.

[set_co_op_spawning](player/actions/set_co_op_spawning.md)  
Control whether a player uses co-op spawning.

[set_fireteam](player/actions/set_fireteam.md)  
Sets a player's current fireteam index.

[set_loadout_palette](player/actions/set_loadout_palette.md)  
Sets which loadout palette a player can select loadouts from.

[set_primary_respawn_object](player/actions/set_primary_respawn_object.md)  
This function appears to set a player's default respawn object, when co-op spawning is enabled.

[set_req_purchase_modes](player/actions/set_req_purchase_modes.md)  
A development leftover related to a scrapped Requisition system.

[set_requisition_palette](player/actions/set_requisition_palette.md)  
A development leftover related to a scrapped Requisition system.

[set_round_card_icon](player/actions/set_round_card_icon.md)  
Change the round card's icon.

[set_round_card_text](player/actions/set_round_card_text.md)  
Change the round card's icon caption.

[set_round_card_title](player/actions/set_round_card_title.md)  
Change the round card's description text.

[set_vehicle_spawning_enabled](player/actions/set-vehicle-spawning-enabled.md)  
Whether to enable/disable vehicle spawning for a player.

[try_get_armor_ability a.k.a. get_armor_ability](player/actions/try_get_armor_ability.md)  
Identify the player's current Armor Ability.

[try_get_death_damage_mod a.k.a. get_death_damage_mod](player/actions/try_get_death_damage_mod.md)  
Identify the modifier for the damage that killed this player.

[try_get_death_damage_type a.k.a. get_death_damage_type](player/actions/try_get_death_damage_type.md)  
Identify the type of damage that killed this player.

[try_get_killer a.k.a. get_killer](player/actions/try_get_killer.md)  
Identify the player who killed this player.

[try_get_vehicle a.k.a. get_vehicle](player/actions/try_get_vehicle.md)  
Identify the vehicle that a player is in.

[try_get_weapon a.k.a. get_weapon](player/actions/try_get_weapon.md)  
Identify the player's current weapon.
