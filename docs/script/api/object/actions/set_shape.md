---
title: "object.set_shape"
section: "Script API reference"
path: "docs/script/api/object/actions/set_shape.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_shape.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_shape(type, dimensions...: number)"
aliases: ["set_boundary"]
used_in_gametypes: ["assault", "ctf_tu", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "oddball", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "speedflag", "speedpile", "stockpile"]
---

# object.set_shape

**Signature:** `<object>.set_shape(type, dimensions...: number)`  
**Kind:** action on `object`

**Arguments (structured):**
- `type`
- `dimensions...` (number)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

a.k.a. object.set_boundary

This function allows you to change an object's shape boundary. Shape boundaries can be set in Forge and changed at run-time by a gametype script. Scripts can make boundaries visible to some or all players, and test whether objects or players are inside of the boundaries.

## Arguments

type  
Any of the following values:

none  
The object will have no shape.

sphere  
The object will have a shape with one dimension: a radius.

cylinder  
The object will have a shape with three dimensions: a radius, top, and bottom.

box  
The object will have a shape with four dimensions: a width, length, top, and bottom.

[dimensions...](../../number.md)  
Zero or more dimensions for the shape, as appropriate for the given type. A value of 10 represents one Forge unit. All dimensions are validated by the game engine: negative numbers are forced to zero, and values are capped to a maximum of 2000 (or 200 Forge units).

## Example

``` megalo
for each object with label "use_none" do
   current_object.set_shape(none)
end
for each object with label "use_sphere" do
   current_object.set_shape(sphere, 10)
end
for each object with label "use_cylinder" do
   current_object.set_shape(cylinder, 10, 10, 10)
end
for each object with label "use_box" do
   current_object.set_shape(box, 10, 10, 10, 10)
end
```

## Notes

- If the context object doesn't exist, then this function does nothing. It's safe to call this function without checking whether the object variable you're using is `no_object`.

## See also

- [object.apply_shape_color_from_player_member](apply_shape_color_from_player_member.md)
- [object.set_shape_visibility](set_shape_visibility.md)
- [object.shape_contains](../conditions/shape_contains.md)
