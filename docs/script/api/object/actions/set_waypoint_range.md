---
title: "object.set_waypoint_range"
section: "Script API reference"
path: "docs/script/api/object/actions/set_waypoint_range.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/actions/set_waypoint_range.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_waypoint_range(min: number, max: number)"
used_in_gametypes: ["race", "rally", "rocket_hog_race"]
---

# object.set_waypoint_range

**Signature:** `<object>.set_waypoint_range(min: number, max: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `min` (number)
- `max` (number)

**Used in commented gametypes:** [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt)

Change the distances at which waypoints are visible.

## Arguments

[min](../../number.md)  
A number between -1 and 100, inclusive. A value of 1 represents one Forge unit. The player will not be able to see the waypoint unless they are further away than this distance.

[max](../../number.md)  
A number between -1 and 100, inclusive. A value of 1 represents one Forge unit. The player will not be able to see the waypoint unless they are closer than this distance.

## Example

``` megalo
for each object with label "koth_hill" do
   current_object.set_waypoint_range(0, 50)
end
```

## Notes

- Most Megalo functions that work with distances use a value of 1 to represent *one tenth* of a Forge unit. However, this function uses a value of 1 to represent *one entire* Forge unit. Be mindful of the difference when using this function together with the others.

## See also

- [object.set_waypoint_icon](set_waypoint_icon.md)
- [object.set_waypoint_priority](set_waypoint_priority.md)
- [object.set_waypoint_timer](set_waypoint_timer.md)
- [object.set_waypoint_visibility](set_waypoint_visibility.md)
