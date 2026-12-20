---
title: "widget.set_meter_params"
section: "Script API reference"
path: "docs/script/api/widget/actions/set_meter_params.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/widget/actions/set_meter_params.html"
api_kind: "action"
owner: "widget"
signature: "<widget>.set_meter_params(type)"
used_in_gametypes: ["forge_race", "quarantine"]
---

# widget.set_meter_params

**Signature:** `<widget>.set_meter_params(type)`  
**Kind:** action on `widget`

**Arguments (structured):**
- `type`

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt)

This function sets whether a HUD widget displays as a meter (with its text serving as a label) and if so, the displayed value of the meter.

## Arguments

type  
One of the following types:

none  
Does not display a meter.

timer  
Displays the value of a timer relative to its initial value.

number  
Displays a fraction..

If you specify `timer`, then you must pass a timer variable as an additional argument. If you specify `number`, then you must pass two number variables (a current value and a maximum) as additional arguments.

## Example

``` megalo
script_widget[0].set_meter_params(none)
script_widget[1].set_meter_params(timer, global.timer[0])
script_widget[2].set_meter_params(number, 50, 100)
```
