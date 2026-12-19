---
title: "game.score_to_win"
section: "Script API reference"
path: "docs/script/api/ns_game/score_to_win.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/score_to_win.html"
api_kind: "member"
owner: "game"
signature: "game.score_to_win : number (read-only)"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "headhunter", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "rally", "rocket_hog_race", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# game.score_to_win

**Signature:** `game.score_to_win : number (read-only)`  
**Kind:** member on `game`

**Used in commented gametypes:** [Assault](../../../../examples/gametypes/assault.txt), [CTF TU](../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../examples/gametypes/headhunter.txt), [Invasion Slayer](../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../examples/gametypes/power_slayer.txt), [Rally](../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../examples/gametypes/rocket_hog_race.txt), [Skeeball](../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../examples/gametypes/stockpile.txt), [Territories](../../../../examples/gametypes/territories.txt)

Type: [Number](../number.md)

This value indicates the number of points that a player or team must be accumulate to win.

This value is read-only.

## Example

``` megalo
-- Code borrowed from Territories, with slight modifications: play announcer 
-- voiceovers when the player approaches the score to win.

alias announced_30s_win = player.number[0]
alias announced_60s_win = player.number[1]

for each player do
   alias threshold_30s = temp_int_00
   alias threshold_60s = temp_int_02
   --
   threshold_30s = game.score_to_win
   threshold_60s = game.score_to_win
   threshold_30s -= 30
   threshold_60s -= 60
   if current_player.score >= threshold_60s and current_player.announced_60s_win == 0 and game.score_to_win > 60 then 
      send_incident(one_minute_team_win, current_player, all_players)
      current_player.announced_60s_win = 1
   end
   if current_player.score >= threshold_30s and current_player.announced_30s_win == 0 and game.score_to_win > 30 then 
      send_incident(half_minute_team_win, current_player, all_players)
      current_player.announced_30s_win = 1
   end
end
```

## Notes

- The round will automatically end if a player or team reaches the score to win.
