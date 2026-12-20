---
title: "object.set_waypoint_text"
section: "Script API reference"
path: "docs/script/api/object/actions/set_waypoint_text.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_waypoint_text.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_waypoint_text(text: format-string)"
used_in_gametypes: ["forge_race", "freeze_tag", "pictionary", "quarantine", "race", "rally", "rocket_hog_race", "scarab"]
---

# object.set_waypoint_text

**Signature:** `<object>.set_waypoint_text(text: format-string)`  
**Kind:** action on `object`

**Arguments (structured):**
- `text` (format-string)

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt)

This function modifies the text of the context object's waypoint.

## Arguments

[text](../../format-string.md)  
The text to use. This is a [persistent](../../format-string.md#persistent) format string.

## Example

``` megalo
current_object.set_waypoint_text("VIP #%n", current_object.number[0])
```

## Notes

- The text will be truncated to 15 characters.
