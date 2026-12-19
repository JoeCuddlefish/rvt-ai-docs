---
title: "object.set_waypoint_timer"
section: "Script API reference"
path: "docs/script/api/object/actions/set_waypoint_timer.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_waypoint_timer.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_waypoint_timer(timer)"
used_in_gametypes: ["alpha_zombies", "assault", "invasion", "invasion_breakpoint", "invasion_slayer", "koth_tu", "scarab", "stockpile"]
---

# object.set_waypoint_timer

**Signature:** `<object>.set_waypoint_timer(timer)`  
**Kind:** action on `object`

**Arguments (structured):**
- `timer`

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

Change the timer that a waypoint displays.

## Arguments

timer  
The word `none`, or an integer constant indicating the index of an object.timer variable, or a relative alias of an object-timer variable prefixed with `object.` i.e. `object.alias_name`.

## Example

``` megalo
for each object with label "koth_hill" do
   current_object.set_waypoint_timer(3)
end

alias capture_timer = object.timer[0]
for each object with label "territory" do
   current_object.set_waypoint_timer(object.capture_timer)
end

for each object with label "ignore_me" do
   current_object.set_waypoint_timer(none)
end
```

## Notes

- If the context object doesn't exist, then this function does nothing. It's safe to call this function without checking whether the object variable you're using is `no_object`.

## See also

- [object.set_waypoint_icon](set_waypoint_icon.md)
- [object.set_waypoint_priority](set_waypoint_priority.md)
- [object.set_waypoint_range](set_waypoint_range.md)
- [object.set_waypoint_visibility](set_waypoint_visibility.md)
