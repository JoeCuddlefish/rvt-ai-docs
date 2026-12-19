---
title: "widget.set_visibility"
section: "Script API reference"
path: "docs/script/api/widget/actions/set_visibility.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/widget/actions/set_visibility.html"
api_kind: "action"
owner: "widget"
signature: "<widget>.set_visibility(who: player, visible: bool)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "freeze_tag", "invasion", "invasion_breakpoint", "power_slayer", "race", "rally", "rocket_hog_race", "scarab", "speedflag", "speedpile", "territories"]
---

# widget.set_visibility

**Signature:** `<widget>.set_visibility(who: player, visible: bool)`  
**Kind:** action on `widget`

**Arguments (structured):**
- `who` (player)
- `visible` (bool)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Control whether a player can see this HUD widget.

## Arguments

[who](../../player.md)  
A player that is or was present in the current match.

[visible](../../bool.md)  
The word `true` or the word `false`.

## Example

``` megalo
for each player do
   script_widget[0].set_visibility(current_player, false)
   if current_player.number[0] == 1 then
      script_widget[0].set_visibility(current_player, true)
      script_widget[0].set_text("You are a zombie!")
   end
end
```
