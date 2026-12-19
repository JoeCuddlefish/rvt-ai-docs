---
title: "player.set_objective_allegiance_name"
section: "Script API reference"
path: "docs/script/api/player/actions/set_objective_allegiance_name.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_objective_allegiance_name.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_objective_allegiance_name(text: format-string)"
aliases: ["set_round_card_text"]
used_in_gametypes: ["assault", "ctf_tu", "invasion", "invasion_breakpoint", "speedflag", "territories"]
---

# player.set_objective_allegiance_name

**Signature:** `<player>.set_objective_allegiance_name(text: format-string)`  
**Kind:** action on `player`

**Arguments (structured):**
- `text` (format-string)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.set_round_card_text

Typically, at the start of a round in most game modes, the player sees a small informational popup with a brief blurb describing their objective; this is unofficially called the "round card." The round card can also display an icon and name, usually used if the player is allied with some in-game faction; this function changes that name.

If the text passed in differs from that used in the previous frame, then this function will also trigger display of the round card.

## Arguments

[text](../../format-string.md)  
The icon caption text to display. This is a [persistent](../../format-string.md#persistent) format string.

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

## Notes

- The alternate name for this function, `set_round_card_text`, originates from the oldest versions of ReachVariantTool. It is unintuitive and considered deprecated.

## See also

- [player.set_objective_allegiance_icon](set_objective_allegiance_icon.md)
- [player.set_objective_text](set_objective_text.md)
