---
title: "game.play_sound_for"
section: "Script API reference"
path: "docs/script/api/ns_game/actions/play_sound_for.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_game/actions/play_sound_for.html"
api_kind: "action"
owner: "game"
signature: "game.play_sound_for(who, sound: sound, immediate: bool)"
used_in_gametypes: ["forge_race", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "pictionary", "quarantine", "rocket_hog_race", "scarab"]
---

# game.play_sound_for

**Signature:** `game.play_sound_for(who, sound: sound, immediate: bool)`  
**Kind:** action on `game`

**Arguments (structured):**
- `who`
- `sound` (sound)
- `immediate` (bool)

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt)

Play a sound.

## Arguments

who  
The [player](../../player.md) or [team](../../team.md) to play the sound for, or the value `all_players`.

[sound](../../sound.md)  
The sound to play.

[immediate](../../bool.md)  
Whether to allow the sound to overlap with other scripted sounds, or queue up to play after them.

## Example

``` megalo
game.play_sound_for(all_players, timer_beep, true)
```
