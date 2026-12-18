---
title: "player.set_round_card_text"
section: "Script API reference"
path: "docs/script/api/player/actions/set_round_card_text.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/set_round_card_text.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_objective_allegiance_name(text: format-string)"
aliases: ["set_round_card_text"]
used_in_gametypes: ["assault", "ctf_tu", "invasion", "invasion_breakpoint", "speedflag", "territories"]
---

# player.set_round_card_text

**Signature:** `<player>.set_objective_allegiance_name(text: format-string)`  
**Kind:** action on `player`

**Arguments (structured):**
- `text` (format-string)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Territories](../../../../../examples/gametypes/territories.txt)

This function sets the text of the caption below the round card's icon. If the text passed in differs from that used in the previous frame, then this function will also trigger display of the round card.

## Arguments

[text](../../format-string.md)  
A string literal or an integer constant denoting a string index, optionally followed by up to two variables passed as additional arguments, which will be substituted into the string when it is displayed.

## Example

``` megalo
--
-- Relevant code from Invasion:
--
for each player do
   if current_player.team == team[1] then 
      current_player.set_round_card_icon(covenant)
      current_player.set_round_card_text("Elite")
   end
end
for each player do
   if current_player.team == team[0] then 
      current_player.set_round_card_icon(noble)
      current_player.set_round_card_text("Spartan")
   end
end
```

## See also

- [player.set_round_card_icon](set_round_card_icon.md)
- [player.set_round_card_title](set_round_card_title.md)
