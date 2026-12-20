---
title: "widget.set_text"
section: "Script API reference"
path: "docs/script/api/widget/actions/set_text.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/widget/actions/set_text.html"
api_kind: "action"
owner: "widget"
signature: "<widget>.set_text(text: format-string)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "speedflag", "speedpile", "territories"]
---

# widget.set_text

**Signature:** `<widget>.set_text(text: format-string)`  
**Kind:** action on `widget`

**Arguments (structured):**
- `text` (format-string)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Set the HUD widget's text.

## Arguments

[text](../../format-string.md)  
The text to display. This is a [persistent](../../format-string.md#persistent) format string.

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

## Notes

- A HUD widget must display the same format string to all players. If you may need to display completely different text to different players at the same time, you will need to define multiple widgets and manage their visibility and text appropriately.

  Some format string parameters make it possible to display different values within a single string, for each player viewing the widget. The [hud_player](../../ns_unnamed/local_player.md) variable is one such parameter.

- Only the first 116 characters of the specified string will be displayed; this limitation applies after all format string parameters are substituted in. It seems that the UI reserves room for 117 characters, including an invisible "end of text" marker.
