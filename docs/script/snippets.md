---
title: "Useful code snippets"
section: "Scripting language"
path: "docs/script/snippets.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/snippets.html"
---

# Useful code snippets

The following code snippets are likely to be useful when making new gametypes from scratch. Note that if a code snippet requires the use of a variable, you will probably have to ensure that your own script doesn't use the same variable for anything important.

These snippets include both "common" behaviors, which can be omitted from very specialized gametypes (e.g. chess does not need to award DLC achievements for kills), and "standard" behaviors, which the user would expect all gametypes to have (e.g. ending the round when the round timer runs out, which, yes, you have to do manually).

- [Announce game start](snippets.md#announce-game-start)
- [DLC Achievements](snippets.md#dlc-achievements)
- [Loadout palette code](snippets.md#loadout-palettes)
- [Identifying Red and Blue Teams across rounds](snippets.md#red-and-blue-teams)
- [Moving one object to another](snippets.md#moving-objects)
- [Round timer code (basic)](snippets.md#round-timer)
- [Round timer code (with Sudden Death)](snippets.md#round-timer-sd)
- [Super Shields](snippets.md#super-shields)
- [Pitch/Yaw Rotation](snippets.md#rotation)
- [Projectile Getter](snippets.md#projectiles)

## Announce game start

Most official gametypes announce their names at the start of each round. They do this by sending an incident: they use the [send_incident](api/ns_unnamed/actions/send_incident.md) function to tell the game that some event (such as the start of a round) has occurred. Each base gametype has its own incident.

``` megalo
alias announced_game_start = player.number[0]
alias announce_start_timer = player.timer[0]

declare player.announced_game_start with network priority low = 0
declare player.announce_start_timer = 5

for each player do
   if current_player.announced_game_start == 0 and current_player.announce_start_timer.is_zero() then
      send_incident(race_game_start, current_player, no_player)
      current_player.announced_game_start = 1
   end
end
```

In addition to announcing the game start, you may want to display explanatory text at the start of the round. You can do this by calling the [player.set_round_card_title](api/player/actions/set_round_card_title.md) function. Commonly, gametypes will display the score to win in the "round card," unless the player has turned off the score limit, and this can be accomplished using [format strings](api/format-string.md).

``` megalo
alias announced_game_start = player.number[0]
alias announce_start_timer = player.timer[0]

declare player.announced_game_start with network priority low = 0
declare player.announce_start_timer = 5

for each player do
   if game.score_to_win != 0 then
      current_player.set_round_card_title("Collect flags for your team.\r\n%n points to win.", game.score_to_win)
   end
   if game.score_to_win == 0 then
      current_player.set_round_card_title("Collect flags for your team.")
   end
   if current_player.announced_game_start == 0 and current_player.announce_start_timer.is_zero() then
      send_incident(stockpile_game_start, current_player, no_player)
      current_player.announced_game_start = 1
   end
end
```

## DLC Achievements

Several DLC achievements are awarded by Megalo script instead of being hardcoded into the game. These include:

Dive Bomber  
Assassinate an enemy player while using a Jetpack.

From Hell's Heart  
After being stuck with a plasma grenade, make sure that the player who stuck you dies in the blast with you.

Top Shot  
Score three headshot kills in a row without dying.

License to Kill  
Splatter five enemy players during a single match.

Paper Beats Rock  
Assassinate an enemy player no more than three seconds after they stop using Armor Lock.

This code was taken from official gametypes. In some cases, small adjustments were made in order to avoid dependencies that you can't easily copy and paste (e.g. using the [object.is_of_type](api/object/conditions/is_of_type.md) condition instead of using [object.has_forge_label](api/object/conditions/has_forge_label.md) with unnamed Forge labels, as 343i does).

``` megalo
alias ach_top_shot_count        = player.number[0]
alias ach_license_to_kill_count = player.number[1]
alias ach_paper_beats_rock_vuln_timer = player.timer[0]
declare player.ach_top_shot_count        with network priority low
declare player.ach_license_to_kill_count with network priority low

for each player do -- award Dive Bomber achievement as appropriate
   alias killer    = global.player[0]
   alias killer_aa = global.object[0]
   alias death_mod = global.number[0]
   if current_player.killer_type_is(kill) then 
      killer    = current_player.get_killer()
      death_mod = current_player.get_death_damage_mod()
      if death_mod == enums.damage_reporting_modifier.assassination then
         killer_aa = killer.get_armor_ability()
         if killer_aa.is_of_type(jetpack) and killer_aa.is_in_use() then 
            send_incident(dlc_achieve_2, killer, killer, 65)
         end
      end
   end
end

for each player do -- award From Hell's Heart achievement as appropriate
   alias death_mod = global.number[0]
   alias killer    = global.player[0]
   if current_player.killer_type_is(kill) then
      death_mod = current_player.get_death_damage_mod()
      if death_mod == enums.damage_reporting_modifier.sticky then
         killer = current_player.get_killer()
         if killer.killer_type_is(suicide) then 
            send_incident(dlc_achieve_2, current_player, current_player, 68)
         end
      end
   end
end

for each player do -- manage and award Top Shot achievement as appropriate
   alias killer    = global.player[0]
   alias death_mod = global.number[0]
   if current_player.killer_type_is(guardians | suicide | kill | betrayal | quit) then 
      current_player.ach_top_shot_count = 0
      if current_player.killer_type_is(kill) then 
         killer    = current_player.get_killer()
         death_mod = current_player.get_death_damage_mod()
         if death_mod != enums.damage_reporting_modifier.headshot then 
            killer.ach_top_shot_count = 0
         end
         if death_mod == enums.damage_reporting_modifier.headshot then 
            killer.ach_top_shot_count += 1
         end
         if killer.ach_top_shot_count > 2 then 
            send_incident(dlc_achieve_2, killer, killer, 62)
         end
      end
   end
end

for each player do -- manage and award License To Kill achievement as appropriate
   alias killer    = global.player[0]
   alias death_mod = global.number[0]
   if current_player.killer_type_is(kill) then 
      killer    = current_player.get_killer()
      death_mod = current_player.get_death_damage_mod()
      if death_mod == enums.damage_reporting_modifier.splatter then 
         killer.ach_license_to_kill_count += 1
         if killer.ach_license_to_kill_count > 4 then 
            send_incident(dlc_achieve_2, killer, killer, 66)
         end
      end
   end
end

for each player do -- manage timing for the Paper Beats Rock achievement
   alias current_ability = global.object[0]
   --
   current_ability = current_player.get_armor_ability()
   if current_ability.is_of_type(armor_lock) and current_ability.is_in_use() then 
      current_player.ach_paper_beats_rock_vuln_timer = 3
      current_player.ach_paper_beats_rock_vuln_timer.set_rate(-100%)
   end
end
for each player do -- award Paper Beats Rock achievement as appropriate
   alias killer    = global.player[0]
   alias death_mod = global.number[0]
   if current_player.killer_type_is(kill) and not current_player.ach_paper_beats_rock_vuln_timer.is_zero() then 
      death_mod = current_player.get_death_damage_mod()
      if death_mod == enums.damage_reporting_modifier.assassination then
         killer = current_player.get_killer()
         send_incident(dlc_achieve_2, killer, killer, 60)
      end
   end
end
```

## Loadout palette code

Players will not have access to any loadout palette unless you give them access to loadout palettes. Standard gametypes grant players access to the Spartan Tier 1 and Elite Tier 1 palettes depending on their species.

``` megalo
for each player do -- loadout palettes
   if current_player.is_elite() then 
      current_player.set_loadout_palette(elite_tier_1)
   end
   if not current_player.is_elite() then 
      current_player.set_loadout_palette(spartan_tier_1)
   end
end
```

## Identifying Red and Blue Teams across rounds

As explained [here](api/ns_unnamed/team.md), Megalo scripts commonly refer to teams by a number, and with each round, Red and Blue Team swap their numbers. This makes it easy to implement asymmetric gametypes: you can assume that `team[0]` is always Defense and `team[1]` is always Offense. The thing is, what if you actually need to know which team is Red Team and which is Blue Team?

343 Industries' "Freeze Tag" game mode lightens players' armor colors whenever they become "frozen." It does this by applying a set of player traits with a forced color, but this means that Red Team and Blue Team need different traits, to force their colors to pink and teal, respectively — and it means that the gametype needs to know a player's team color, so that it can apply the right set of traits.

``` megalo
alias red_team  = global.team[0]
alias blue_team = global.team[1]
declare red_team  with network priority high = team[0]
declare blue_team with network priority high = team[1]

on init: do
   --
   -- We need to know which team is red and which team is blue, so we can apply the 
   -- appropriate visuals to players that are frozen. However, that's trickier than 
   -- you might expect: teams alternate each round, but their indices are remapped. 
   -- On round 1, Red Team is team[0], but on round 2, it's team[1].
   --
   global.number[2] = game.current_round
   global.number[2] %= 2
   if global.number[2] == 0 then -- even-numbered round
      red_team  = team[0]
      blue_team = team[1]
   end
   if global.number[2] != 0 then -- odd-numbered round
      red_team  = team[1]
      blue_team = team[0]
   end
end
```

## Moving one object to another

Megalo doesn't have a "move to" function that can be used to move one object to another. Instead, you must take the object to be moved, attach it to the object you wish to move it to, and then detach it.

``` megalo
alias subject = global.object[0]
alias target  = global.object[1]

subject.attach_to(target, 0, 0, 0, relative)
subject.detach()
```

When attaching an object, you can optionally provide a position offset, and you can decide whether this should be relative to the target's rotation or not. This can be used to fine-tune object positions:

``` megalo
alias subject = global.object[0]
alias target  = global.object[1]

-- Move (subject) 10.0 Forge units above (target):
subject.attach_to(target, 0, 0, 100, relative)
subject.detach()
```

Each coordinate in the attachment offset is limited to the range \[-128, 127\], where one unit in Forge is ten in Megalo. If you need to move an object further than 12.7 Forge units away from some target, you can do so by creating a second object along the way.

``` megalo
alias subject   = global.object[0]
alias target    = global.object[1]
alias temp = global.object[2]

-- Move (subject) 20 Forge units (200 Megalo units) above (target), by creating
-- a Hill Marker 10 Forge units above (target) and moving (subject) 10 Forge
-- units above that marker:
temp = target.place_at_me(hill_marker, none, none, 0, 0, 100, none)
subject.attach_to(temp, 0, 0, 100, relative)
subject.detach()
temp.delete() -- make sure to delete the temporary Hill Marker afterward!
```

## Round timer code (basic)

*Halo: Reach* does not automatically end the round when the round timer expires. Instead, it's up to Megalo script. The round timer likely behaves this way so that Invasion can use it for individual phases.

``` megalo
if game.round_time_limit > 0 and game.round_timer.is_zero() then
   game.end_round()
end
```

## Round timer code (with Sudden Death)

The code for a round timer with Sudden Death is a bit more complicated.

Typically, Sudden Death will activate if, at the end of the round, a player is in a position where they can attempt to complete the objective. For example, during CTF, Sudden Death will activate if a player is standing very close to a flag that they can pick up and capture.

Typically, the Grace Period is used to complement Sudden Death. Sudden Death activates when a player is able to further an objective match; for example, it will enable if any player is standing close to a flag that they can pick up and score. In that scenario, if Sudden Death begins and then the conditions for it are no longer met (the player stops being near the flag), then the match will end after the Grace Period ends. Sudden Death never resets (if a player comes near the flag again, the timer will continue from where it left off), but the Grace Period does.

``` megalo
alias sudden_death_enabled   = global.number[0] -- set this to 1 when you want Sudden Death to be active, or 0 otherwise
alias announced_sudden_death = global.number[1] -- only announce the start of Sudden Death once

if not game.round_timer.is_zero() then 
   game.grace_period_timer = 0
end
if game.round_time_limit > 0 then 
   if not game.round_timer.is_zero() then 
      announced_sudden_death = 0
   end
   if game.round_timer.is_zero() then 
      if sudden_death_enabled == 1 then 
         game.sudden_death_timer.set_rate(-100%)
         game.grace_period_timer.reset()
         if announced_sudden_death == 0 then 
            send_incident(sudden_death, all_players, all_players)
            announced_sudden_death = 1
         end
         if game.sudden_death_time > 0 and game.grace_period_timer > game.sudden_death_timer then 
            game.grace_period_timer = game.sudden_death_timer
         end
      end
      if sudden_death_enabled == 0 then 
         game.grace_period_timer.set_rate(-100%)
         if game.grace_period_timer.is_zero() then 
            game.end_round()
         end
      end
      if game.sudden_death_timer.is_zero() then 
         game.end_round()
      end
   end
end
```

## Super Shields

Like the original *Halo: Combat Evolved*, *Halo: Reach* doesn't display any extra graphics on players that have overshields. The "TU" versions of many gametypes include a new option called "Super Shields" which works around this, by spawning fire particles on these players.

``` megalo
alias opt_super_shields = script_option[12]
alias lifespan = object.timer[0]

-- This should be the index of a nameless Forge label whose object type 
-- is the fire particle emitter:
alias all_fire_particles = 7

declare object.lifespan = 1

for each player do -- handle super shields VFX
   if opt_super_shields == 1 then 
      alias current_shields = global.number[0]
      alias outcome = global.number[1]
      --
      current_shields = 0
      current_shields = current_player.biped.shields
      if current_shields > 100 then 
         outcome = 0
         outcome = rand(10)
         if outcome <= 2 then -- 30% chance to spawn a particle emitter
            current_player.biped.place_at_me(particle_emitter_fire, none, never_garbage_collect, 0, 0, 0, none)
         end
      end
   end
end
for each object with label all_fire_particles do -- clean up super shields VFX
   current_object.lifespan.set_rate(-100%)
   if current_object.lifespan.is_zero() then 
      current_object.delete()
   end
end
```

## Pitch/Yaw Rotation

Normally in megalo, it is not possible to use `face_toward` or `copy_rotation_from ` to affect an object's pitch and yaw rotations consistently. This code works around that by first spawning an object, rotating it on one axis, then attaching a new object to this object before rotating the first object again.

``` megalo
--Each temporary object below corresponds to a player, object, or global object variable. 
--You will need to set up each beforehand with the appropriate alias.
alias lookat_obj = temp_obj3
alias basis = temp_obj5
alias offset_scale = temp_num0
alias yaw_obj = temp_obj0
alias pitch_obj = temp_obj1
alias offset_obj = temp_obj2
-- yaw_obj - create a new object at basis that looks at "lookat_obj" on both pitch and yaw
-- then take a variable number offset_scale and create offset_obj at that distance forward from yaw_obj
function pitchYawRotation()
   -- place pitch and yaw objects
   pitch_obj = basis.place_between_me_and(basis, hill_marker, 0) -- currently setup as ROLL, opposed to pitch, a correction we will make in a moment
   yaw_obj = pitch_obj.place_at_me(hill_marker, none, none, 0,0,0, none)
   -- make sure the yaw object is at the center of our object, pitch already is because we used place_between(on self) for it
   yaw_obj.attach_to(basis, 0,0,0, relative)
   yaw_obj.detach()
   -- convert roll rotation to pitch via 90 degrees yaw rotation on world axis
   pitch_obj.attach_to(yaw_obj, 0,0,0, relative)
   yaw_obj.face_toward(yaw_obj,0,1,0)
   pitch_obj.detach()
   -- reorient yaw axis to how its supposed to be (-90 degrees rotation)
   yaw_obj.face_toward(yaw_obj,0,-1,0)
   -- rotate the pitch to be relative to direction (as in so its pointing towards our lookat_obj)
   pitch_obj.attach_to(yaw_obj, 0,0,0, relative)
   yaw_obj.face_toward(lookat_obj,0,0,0)
   pitch_obj.detach()
   -- setup offset object & attach-offset it in the forward direction
   offset_obj = pitch_obj.place_at_me(hill_marker, none, none, 0,0,0, none)
   offset_obj.attach_to(yaw_obj, 1,0,0, relative)
   -- apply the relative pitch rotation to our yaw axis
   yaw_obj.attach_to(pitch_obj, 0,0,0, relative) 
   pitch_obj.face_toward(lookat_obj,0,0,0)
   pitch_obj.face_toward(pitch_obj,0,-1,0)
   yaw_obj.detach()
   -- now we just do the attaching forward
   -- convert our forge units to scale units
   offset_scale *= 100
   -- set scale of yaw obj, thus scaling the attachment offset of offset_obj
   yaw_obj.set_scale(offset_scale)
   yaw_obj.copy_rotation_from(yaw_obj, true) -- update yaw_obj's scale
end
-- you will have to cleanup (delete pitch, yaw & offset objects after you're done with them)
```

## Projectile Getter

It isn't possible to get projectiles with a normal `for each object` loop, however, it is possible to get projectiles using a for each object with label loop. If you create a forge label and do not give it a name, the gametype code will loop through all objects on the map, including projectiles. You can then filter out the projectiles from regular objects.

                
    alias temp_obj0 = global.object[0]
    alias checkNumber = global.number[0]
    alias projectileTargeted = current_object.number[0]
    for each object with label 0 do
       checkNumber = 100
       temp_obj0 = current_object
       if checkNumber == 100 then
          --Filter out all objects contained in a regular object loop. Nothing in this loop will contain projectiles.
          for each object do
             if current_object == temp_obj0 then
                checkNumber = -1
             end
          end
       end
       if checkNumber == 100 then 
          --Object is a projectile
          if projectileTargeted != 1 then
             projectileTargeted = 1
             --Do something with the projectile.
          end
       end
    end
