---
title: "Team Settings"
section: "Editor: Firefight window"
path: "docs/editor/main_window_ff/options-team.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/editor/main_window_ff/options-team.html"
---

# Team Settings

The **team settings** page allows you to edit settings related to team scoring and configuration. To edit settings for individual teams, refer to [this page](options-team-specific.md).

The fields available to edit are as follows:

Team Scoring Method  
Control whether a team's score is the sum of its members' scores, or equal to the highest or lowest score among them.

Designator Switch Type  
This option controls how teams are remapped across rounds.

After each round in a match, teams will swap places; for example, in offense/defense game variants with two teams, each team will take turns playing the "defense" role. The game engine takes care of this behavior by remapping teams internally: the gametype script always treats "Red Team" (or `team[0]` internally) as Defense, and the game engine just lies about which team *is* "Red Team."

This option, then, determines whether and how that remapping actually occurs.
