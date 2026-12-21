# Reading Bungie's own scripts

The Halo: Reach Editing Kit (*Halo: Reach Mod Tools* on Steam, free with MCC) comes with the source of Bungie's gametypes, with their comments. It's
written in **another language** than the one in these docs, although both become the same thing in the game. This page is for reading a script there
and writing it in ReachVariantTool's (RVT's) language. The scripts are Microsoft's, so they aren't in this package: read them on your own PC, and
don't share them.

## Look here first

1. **[Community snippets](../snippets/README.md) and community gametypes** for anything the game doesn't already do. They solve much harder problems than
   Bungie's scripts do: reading coordinates, raycasts, velocity, running code in Forge, spectators.
2. **[Commented gametypes](../examples/README.md)** for how a built-in mode works. Most of Bungie's modes are there, already in RVT's language, with
   comments by the RVT community.
3. **Bungie's source** for what's left: modes that aren't in these docs (VIP, Grifball, Gun Game…), why Bungie did something, and their short tutorials.

## Where they are

`HREK\data\multiplayer\megalo` in your Steam library, after extracting `HREK.7z`. [Reach Workshop](https://github.com/JoeCuddlefish/reach-workshop) can search
them (`rvt_bungie_scripts`). Some files are UTF-16, which many search tools can't read.

- `simple\slayer`, `simple\koth`, `simple\ctf`: tutorials that add one thing at a time.
- `koth.txt`, `ctf.txt`, `assault.txt`…: the real modes. A `tu1_` file changes one of them for the title update.
- `includes`, `object_lists`, `strings`: what the others include. An `include` puts that file's text in its place.

## Three things that turn around

| | Bungie | RVT |
|---|---|---|
| **Timers** | `timer_set_rate x 1` counts **down** | `x.set_rate(-100%)`. So `1` is `-100%`, `-1` is `100%`, `0` is `0%`. |
| **Areas** | `object_in_area player hill`: is the first **in** the second | `hill.shape_contains(player.biped)` |
| **Cylinders** | `set_boundary x cylinder radius bottom top` | `x.set_shape(cylinder, radius, top, bottom)` |

## How a script is built

| Bungie | RVT |
|---|---|
| `; comment` | `-- comment` |
| `trigger general` … `end` | `do` … `end` |
| `trigger player`, `trigger team`, `trigger random_player` | `for each player do`, `for each team do`, `for each player randomly do` |
| `map_object hill` with `label "koth_hill"`, then `trigger hill` | `for each object with label "koth_hill" do` |
| `trigger initialization`, `pregame`, `local`, `host_migration`, `double_migration`, `object_death` | `on init: do`, `on pregame: do`, `on local: do`, `on host migration: do`, `on double host migration: do`, `on object death: do` |
| `action for_each player` inside a trigger | a `for each player do` inside |
| `action for_each general` | a block of its own: usually just an `if` … `end` |
| `condition …` | `if … then`. **It has no `end`: everything after it in the same block depends on it.** |
| two `condition` lines | `and`. With `or` at the end of the first line: `or` |
| `condition not …` | `not …` |
| `temporary number n 0` | `alias n = allocate temporary number`, then `n = 0` |
| `variables player` with `networked number n 0`, or `local number n 0` | `alias n = player.number[0]` and `declare player.n with network priority low = 0`, or `local` |
| an option, `player_traits`, stat or widget, used by its name | set it up in the gametype, then `script_option[0]`, `script_traits[0]`, `script_stat[0]`, `script_widget[0]` with an alias |
| `override score_to_win_round 150` and other overrides | gametype settings, not script |
| a name from `strings` | the text itself, in quotes |

`set x set_to 1` and `set x = 1` are `x = 1`. `add`, `subtract`, `multiply`, `divide` and `modulo` are `+=`, `-=`, `*=`, `/=` and `%=`. In conditions, `equal_to`,
`not_equal_to`, `greater_than` and `less_than` are `==`, `!=`, `>` and `<`.

## Names

`none` is `no_object`, `no_player` or `no_team`. `everyone` in a sound or message is `all_players`. An object's `user_data` is its `spawn_sequence`.

| Bungie | RVT |
|---|---|
| **Conditions** | |
| `timer_expired t` | `t.is_zero()` |
| `player_died p enemy`; also `suicide`, `betrayal` | `p.killer_type_is(kill)`; also `suicide`, `betrayal` |
| `player_died p any` | `p.killer_type_is(guardians \| suicide \| kill \| betrayal \| quit)` |
| `object_is_type o "flag"` | `o.is_of_type(flag)` |
| `object_matches_filter o label` | `o.has_forge_label("label")` |
| `object_out_of_bounds`, `equipment_is_active`, `team_is_active` | `is_out_of_bounds`, `is_in_use`, `has_any_players` |
| `player_is_active`, `player_is_elite`, `team_disposition` | `is_not_respawning`, `is_elite`, `has_alliance_status` |
| **Score and rounds** | |
| `set_score add 1 player p` | `p.score += 1` |
| `end_round` | `game.end_round()` |
| `player_get_place`, `team_get_place` | `get_scoreboard_pos` |
| **Players** | |
| `player_death_get_killing_player p k` | `k = p.try_get_killer()` |
| `player_death_get_special_type`, `player_death_get_damage_type` | `try_get_death_damage_mod`, `try_get_death_damage_type` |
| `apply_player_traits p t` | `p.apply_traits(t)` |
| `player_set_objective` | `set_objective_text` |
| `player_set_objective_allegiance`, `player_set_objective_allegiance_icon` | `set_objective_allegiance_name`, `set_objective_allegiance_icon` |
| `player_get_equipment`, `player_get_vehicle`, `player_get_weapon` | `get_armor_ability`, `get_vehicle`, `get_weapon` |
| `player_set_vehicle`, `biped_give_weapon`, `biped_drop_weapon` | `force_into_vehicle`, `add_weapon`, `remove_weapon` |
| `adjust_grenades p frag add 1` | `p.frag_grenades += 1` (also `plasma_grenades`) |
| `player_get_killing_spree_count`, `player_get_fireteam_index` | `get_spree_count`, `get_fireteam` |
| `set_loadout_palette` | `set_loadout_palette` |
| **Objects** | |
| `create_object "bomb" set b at o never_garbage offset 0 0 2` | `b = o.place_at_me(bomb, none, never_garbage_collect, 0, 0, 2, none)` |
| `delete_object`, `object_destroy` | `delete`, `kill` |
| `object_attach`, `object_detach` | `attach_to`, `detach` |
| `get_player_holding_object o p` | `p = o.get_carrier()` |
| `object_get_distance`, `object_get_velocity` | `get_distance_to`, `get_speed` |
| `object_get_shield`, `object_adjust_shield` | the `shields` number of the object |
| `object_set_orientation`, `object_set_scale`, `object_bounce` | `copy_rotation_from`, `set_scale`, `push_upward` |
| `object_set_invincibility`, `set_pickup_filter`, `weapon_set_pickup_priority` | `set_invincibility`, `set_pickup_permissions`, `set_weapon_pickup_priority` |
| `set_boundary`, `boundary_set_visible`, `boundary_set_player_color` | `set_shape`, `set_shape_visibility`, `apply_shape_color_from_player_member` |
| `get_random_object label exclude result` | `result = get_random_object("label", exclude)` |
| **Spawning** | |
| `respawn_zone_enable`, `set_respawn_filter`, `set_fireteam_respawn_filter` | `enable_spawn_zone`, `set_spawn_location_permissions`, `set_spawn_location_fireteams` |
| `player_set_primary_respawn_object`, `player_set_coop_spawning` | `set_primary_respawn_object`, `set_co_op_spawning` |
| **Waypoints and screen** | |
| `navpoint_set_visible`, `_icon`, `_priority`, `_timer`, `_text`, `_visible_range` | `set_waypoint_visibility`, `_icon`, `_priority`, `_timer`, `_text`, `_range` |
| `hud_widget_set_text`, `_icon`, `_visibility` | `set_text`, `set_icon`, `set_visibility` on the widget |
| `set_progress_bar` | `set_progress_bar` |
| `hud_post_message` | `game.show_message_to` |
| `submit_incident`, `submit_incident_with_custom_value` | `send_incident` (the value is an extra argument) |
| `play_sound` | `game.play_sound_for` |
| **Other** | |
| `timer_reset` | `reset` |
| `random max result` | `result = rand(max)` |
| `device_set_position`, `device_set_power` | `set_device_position`, `set_device_power` |

The arguments are often in another order. Look up the RVT function in the [quick reference](../api/quick-reference.md) before you use it.

## An example

Written for this page. A kill gives five points, in Bungie's language:

```text
trigger player
	condition player_died current_player enemy
	temporary player killer none
	action player_death_get_killing_player current_player killer
	condition if killer != none
	action set_score add 5 player killer
end
```

and in RVT's:

```megalo
for each player do
   alias killer = allocate temporary player
   if current_player.killer_type_is(kill) then
      killer = current_player.try_get_killer()
      if killer != no_player then
         killer.score += 5
      end
   end
end
```

## How this was checked

Sixteen of Bungie's scripts were compiled with the kit's MegaloEdit and opened in RVT 2.3.4 (December 2026). Each pair of functions in the tables appears equally
often in both. If you want to write Bungie's language instead of translating it, use [MegaloEvolved](https://github.com/craftycodie/MegaloEvolved).
