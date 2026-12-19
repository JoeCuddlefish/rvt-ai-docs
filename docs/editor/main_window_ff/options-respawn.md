---
title: "Respawn Settings"
section: "Editor: Firefight window"
path: "docs/editor/main_window_ff/options-respawn.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/editor/main_window_ff/options-respawn.html"
---

# Respawn Settings

The **respawn settings** page allows you to edit settings related to how players respawn. Spartan players and Elite players each have their own set of respawn settings.

The fields available to edit are as follows:

Respawn with Teammate (unverified)  
Unknown. Testing failed to identify any obvious effect.

Respawn at Location (unverified)  
Unknown. Testing failed to identify any obvious effect.

Respawn on Kills  
Testing is pending.

Team Lives per Round  
Presumably controls the maximum number of lives available to a team as a whole; testing is pending. The value "unlimited" exists in place of zero (i.e. to reach it, decrease the value to "1 life" and then decrease it again).

Respawn Time  
The baseline delay between dying and respawning, for all players. Unlike normal Multiplayer, Firefight enforces a minimum respawn time of 3 seconds.

Respawn Traits Duration  
Controls how long players have Respawn Traits after respawning.

## Fields hidden by default

Firefight files contain the same set of Custom Game options as normal Multiplayer game variants, but not all of these options are functional. By default, ReachVariantTool will hide Firefight settings that are known to be non-functional. Those settings include:

Synchronize with Team  
Controls whether player respawn timers run independently or synchronize with those of their teammates.

Lives per Round  
Controls the maximum number of times a player can die before they are unable to respawn again. The value "unlimited" exists in place of zero (i.e. to reach it, decrease the value to "1 life" and then decrease it again).

Suicide Penalty  
The number of seconds added to the delay on a player's next spawn, if they died by their own hand or were killed by a level boundary.

Betrayal Penalty  
The number of seconds added to the delay on a player's next spawn, if they have killed a teammate.

Respawn Time Growth  
Every time a player dies, their respawn time increases by this amount. If a player kills an enemy, their respawn time will decrease by this amount, though it will not fall below the base respawn time.

Loadout Camera Time  
A delay between the start of the match and the first time players spawn in. This delay encompasses the initial black screen with a scoreboard, the fade in, and the display of the Initial Loadout Camera view (during which time players can select a loadout).
