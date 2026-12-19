---
title: "team.has_any_players"
section: "Script API reference"
path: "docs/script/api/team/conditions/has_any_players.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/conditions/has_any_players.html"
api_kind: "condition"
owner: "team"
signature: "<team>.has_any_players() [condition: use in `if`]"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "invasion_slayer", "koth_tu", "oddball", "rocket_hog_race", "skeeball", "speedflag", "stockpile", "territories"]
---

# team.has_any_players

**Signature:** `<team>.has_any_players() [condition: use in `if`]`  
**Kind:** condition on `team`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function checks whether a team has any players on it. Players that have left the match will not count.

## Example

``` megalo
-- From CTF: delete a team's flag if all of their players quit and their flag is 
-- at home.

alias state = object.number[0]
alias flag  = team.object[1]

for each team do
   alias current_flag = global.object[0]
   if current_team != neutral_team and not current_team.has_any_players() and current_team.flag != no_object then 
      current_flag = current_team.flag
      if current_flag.state == 0 then 
         current_team.flag.delete()
         current_team.flag = no_object
      end
   end
end
```
