---
title: "widget.set_icon"
section: "Script API reference"
path: "docs/script/api/widget/actions/set_icon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/widget/actions/set_icon.html"
api_kind: "action"
owner: "widget"
signature: "<widget>.set_icon(icon: widget-icon)"
used_in_gametypes: ["ctf_tu", "speedflag", "speedpile"]
---

# widget.set_icon

**Signature:** `<widget>.set_icon(icon: widget-icon)`  
**Kind:** action on `widget`

**Arguments (structured):**
- `icon` (widget-icon)

**Used in commented gametypes:** [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt)

This function sets what icon a HUD widget displays. Note that Halo: Reach will only actually display a widget's icon if the widget is in the "Lower Center" or "Meter Only" positions.

## Arguments

[icon](../../widget-icon.md)  
An icon name that can be displayed on a HUD widget

## Example

``` megalo
script_widget[0].set_icon(infection)
```
