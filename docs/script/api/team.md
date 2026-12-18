---
title: "Team"
section: "Script API reference"
path: "docs/script/api/team.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/team.html"
api_kind: "type"
name: "team"
---

# Team

A team is a group which may contain zero or more players.

There are eight global team variables, numbered from 0 to 7, which can be accessed as `global.team[n]`.

This type contains nested variables. There are 8 nested [numbers](number.md), 6 nested [objects](object.md), 4 nested [players](player.md), 4 nested [teams](team.md), and 4 nested [timers](timer.md) available.

## Properties

[score](team/properties/score.md)  
The team's current score.

[script_stat\[`n`\]](team/properties/script_stat.md)  
The value of a scripted Post-Game Carnage Report stat for this player.

## Member conditions

[has_alliance_status](team/conditions/has_alliance_status.md)  
Check this team's relationship with another team.

[has_any_players](team/conditions/has_any_players.md)  
Check whether a team still has players on it.

## Member actions

[get_scoreboard_pos](team/actions/get_scoreboard_pos.md)  
Get a team's position on the scoreboard.

[set_co_op_spawning](team/actions/set_co_op_spawning.md)  
Control whether a team uses co-op spawning.

[set_primary_respawn_object](team/actions/set_primary_respawn_object.md)  
This function appears to set a team's default respawn object, when co-op spawning is enabled.
