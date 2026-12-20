---
title: "object.set_waypoint_range"
section: "Script API reference"
path: "docs/script/api/object/actions/set_waypoint_range.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_waypoint_range.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_waypoint_range(min: number, max: number)"
used_in_gametypes: ["forge_race", "pictionary", "quarantine", "race", "rally", "rocket_hog_race"]
---

# object.set_waypoint_range

**Signature:** `<object>.set_waypoint_range(min: number, max: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `min` (number)
- `max` (number)

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt)

Change the distances at which waypoints are visible.

## Arguments

[min](../../number.md)  
The minimum distance at which the player is able to see the waypoint: they cannot see it if they get any closer. Positive values are limited to 100. All values below zero are treated as a sentinel value.

[max](../../number.md)  
The maximum distance at which the player is able to see the waypoint: they cannot see it if they're any further away. Positive values are limited to 100. All values below zero are treated as a sentinel value.

## Example

``` megalo
for each object with label "koth_hill" do
   current_object.set_waypoint_range(0, 50)
end
```

## Notes

- If the context object doesn't exist, then this function does nothing. It's safe to call this function without checking whether the object variable you're using is `no_object`.

- Most Megalo functions that work with distances use a value of 1 to represent *one tenth* of a Forge unit. However, this function uses a value of 1 to represent *one entire* Forge unit. Be mindful of the difference when using this function together with the others.

## See also

- [object.set_waypoint_icon](set_waypoint_icon.md)
- [object.set_waypoint_priority](set_waypoint_priority.md)
- [object.set_waypoint_timer](set_waypoint_timer.md)
- [object.set_waypoint_visibility](set_waypoint_visibility.md)
