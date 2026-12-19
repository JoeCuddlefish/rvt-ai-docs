---
title: "player.set_objective_allegiance_icon"
section: "Script API reference"
path: "docs/script/api/player/actions/set_objective_allegiance_icon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/actions/set_objective_allegiance_icon.html"
api_kind: "action"
owner: "player"
signature: "<player>.set_objective_allegiance_icon(icon: engine-icon)"
aliases: ["set_round_card_icon"]
used_in_gametypes: ["assault", "ctf_tu", "invasion", "invasion_breakpoint", "speedflag", "territories"]
---

# player.set_objective_allegiance_icon

**Signature:** `<player>.set_objective_allegiance_icon(icon: engine-icon)`  
**Kind:** action on `player`

**Arguments (structured):**
- `icon` (engine-icon)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.set_round_card_icon

Typically, at the start of a round in most game modes, the player sees a small informational popup with a brief blurb describing their objective; this is unofficially called the "round card." The round card can also display an icon and name, usually used if the player is allied with some in-game faction; this function changes that icon.

The default icon is the game variant file's icon.

## Arguments

[icon](../../engine-icon.md)  
An icon name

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

- [player.set_objective_allegiance_name](set_objective_allegiance_name.md)
- [player.set_objective_text](set_objective_text.md)
