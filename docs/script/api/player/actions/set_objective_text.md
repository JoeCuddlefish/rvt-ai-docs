---
title: "player.set_objective_text"
section: "Script API reference"
path: "docs/script/api/player/actions/set_objective_text.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_objective_text.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_objective_text(text: format-string)"
aliases: ["set_round_card_title"]
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# player.set_objective_text

**Signature:** `<player>.set_objective_text(text: format-string)`  
**Kind:** action on `player`

**Arguments (structured):**
- `text` (format-string)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.set_round_card_title

Typically, at the start of a round in most game modes, the player sees a small informational popup with a brief blurb describing their objective; this is unofficially called the "round card." This function sets the body text for the round card.

If the text passed in differs from that used in the previous frame, then this function will also trigger display of the round card.

## Arguments

[text](../../format-string.md)  
The description text to display. This is a [persistent](../../format-string.md#persistent) format string.

## Example

``` megalo
--
-- Slayer TU round card description code:
--
for each player do -- round card
   if game.score_to_win != 0 and game.teams_enabled == 1 then 
      current_player.set_round_card_title("Kill players on the enemy team.\r\n%n points to win.", game.score_to_win)
   end
   if game.score_to_win != 0 and game.teams_enabled == 0 then 
      current_player.set_round_card_title("Score points by killing other players.\r\n%n points to win.", game.score_to_win)
   end
   if game.score_to_win == 0 and game.teams_enabled == 1 then 
      current_player.set_round_card_title("Kill players on the enemy team.")
   end
   if game.score_to_win == 0 and game.teams_enabled == 0 then 
      current_player.set_round_card_title("Score points by killing other players.")
   end
end
```

## Notes

- The alternate name for this function, `set_round_card_title`, originates from the oldest versions of ReachVariantTool. It is unintuitive and considered deprecated.

- Only the first 116 characters of the specified string will be displayed; this limitation applies after all format string parameters are substituted in. It seems that the UI reserves room for 117 characters, including an invisible "end of text" marker.

- Text does not word wrap automatically; you must insert line breaks manually. The font used to display the text is "TV Nord;" there are font preview websites that you can use to compare line lengths and save yourself a bit of trial and error.

## See also

- [player.set_objective_allegiance_icon](set_objective_allegiance_icon.md)
- [player.set_objective_allegiance_name](set_objective_allegiance_name.md)
