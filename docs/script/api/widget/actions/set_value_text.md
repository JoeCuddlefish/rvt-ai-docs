---
title: "widget.set_value_text"
section: "Script API reference"
path: "docs/script/api/widget/actions/set_value_text.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/widget/actions/set_value_text.html"
api_kind: "action"
owner: "widget"
signature: "<widget>.set_value_text(text: format-string)"
used_in_gametypes: ["scarab"]
---

# widget.set_value_text

**Signature:** `<widget>.set_value_text(text: format-string)`  
**Kind:** action on `widget`

**Arguments (structured):**
- `text` (format-string)

**Used in commented gametypes:** [Scarab](../../../../../examples/gametypes/scarab.txt)

Set the HUD widget's value text, or the white text that sits below the text defined by [set_text](set_text.md).

## Arguments

[text](../../format-string.md)  
A string literal or an integer constant denoting a string index, optionally followed by up to two variables passed as additional arguments, which will be substituted into the string when it is displayed.

## Example

``` megalo
for each player do
   script_widget[0].set_visibility(current_player, false)
   if current_player.number[0] == 1 then
      script_widget[0].set_visibility(current_player, true)
      script_widget[0].set_value_text("You are a zombie!")
   end
end
```

## Notes

- Calling this action on an incompatible widget will prevent it from being displayed.
- Calling this function on a compatible widget where the object's [set_text](set_text.md) is not defined will result in the text color being blue and the text value will display as 0.
