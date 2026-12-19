---
title: "Scripted Options"
section: "Editor: script window"
path: "docs/editor/script_window/script-options.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/editor/script_window/script-options.html"
---

# Scripted Options

The **scripted options** page allows you to define Custom Game options for the script, whose values can be changed in the in-game menus. Options can be added and reordered, and options that are not actively used by the gametype script can be deleted.

The fields available to edit for each option are as follows:

Option Name  
The [string](string-table.md) used for the option name.

Option Description  
The [string](string-table.md) used for the option description.

Option Type  
The option type. An "enum" is an option that has up to eight distinct values, each of which can be named. A "range" is an option that can be configured as a slider. Note that the game itself doesn't support displaying and customizing ranges in-game.

For range options, you can customize the minimum, maximum, and default values.

For enum options, you can select the default value, and the fields available to edit for each value are as follows:

Value Name  
The [string](string-table.md) used for the value name.

Value Description  
The [string](string-table.md) used for the value description. In Halo: The Master Chief Collection, this will be displayed instead of the option description when the user is mousing over this value.

Value  
The integer value associated with this, um, value. If the user chooses this value for the option, then this is the integer that the gametype script will "see."
