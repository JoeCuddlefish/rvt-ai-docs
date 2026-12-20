---
title: "game.show_message_to"
section: "Script API reference"
path: "docs/script/api/ns_game/actions/show_message_to.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/actions/show_message_to.html"
api_kind: "action"
owner: "game"
signature: "game.show_message_to(who, sound: sound, text: format-string)"
aliases: ["hud_post_message"]
used_in_gametypes: ["escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion_slayer", "pictionary", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "skeeball", "territories"]
---

# game.show_message_to

**Signature:** `game.show_message_to(who, sound: sound, text: format-string)`  
**Kind:** action on `game`

**Arguments (structured):**
- `who`
- `sound` (sound)
- `text` (format-string)

**Used in commented gametypes:** [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. game.hud_post_message

Display a message in the kill feed.

## Arguments

who  
The [player](../../player.md) or [team](../../team.md) to display the message for, or the value `all_players`.

[sound](../../sound.md)  
An optional sound to play with the message.

[text](../../format-string.md)  
The text to display. This format string is non-persistent, so transient variables are allowed.

## Example

``` megalo
game.show_message_to(team[0], none, "Defend your VIP!")
game.show_message_to(team[1], none, "Kill the VIP!")
```
