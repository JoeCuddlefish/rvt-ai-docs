---
title: "object.place_at_me"
section: "Script API reference"
path: "docs/script/api/object/actions/place_at_me.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/place_at_me.html"
api_kind: "action"
owner: "object"
signature: "<object>.place_at_me(type: object-type, label: forge-label, flags, x: vector3:x, y: vector3:y, z: vector3:z, None: variant-string-id) -> object"
returns: "object"
aliases: ["create_object"]
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "skeeball", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# object.place_at_me

**Signature:** `<object>.place_at_me(type: object-type, label: forge-label, flags, x: vector3:x, y: vector3:y, z: vector3:z, None: variant-string-id) -> object`  
**Kind:** action on `object`

**Arguments (structured):**
- `type` (object-type)
- `label` (forge-label)
- `flags`
- `x` (vector3:x)
- `y` (vector3:y)
- `z` (vector3:z)
- `None` (variant-string-id)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. object.create_object

This function spawns a new object as close to the context object (the one you call the function on) as possible. The new object will face in the same general direction as the context object. (It will have the same yaw rotation by default; if you pass the `absolute_orientation` flag, then the new object will also copy the context object's roll and pitch rotations.)

You can optionally create the new object at a position offset from the context object's location. The offset you specify is applied relative to the general direction that the context object is facing in. By default, the offset only takes the context object's yaw rotation into account; if you pass the `absolute_orientation` flag, then the full rotation is accounted for. In this system, the X-offset represents "forward" and th Z-offset represents "upward."

This function returns [object](../../object.md).

## Arguments

[type](../../object-type.md)  
The type of object to create. If this is not a valid object type, then the return value is `no_object`.

[label](../../forge-label.md)  
A string literal containing the name of a Forge label, or an integer constant denoting the index of a Forge label in the game variant's label list.

flags  
The word `none`, or one or more of the following flags separated with the `|` symbol:

never_garbage_collect  
Prevents the created object from being garbage-collected.

suppress_effect  
Unknown.

absolute_orientation  
By default, new objects are created with the same yaw rotation as the context object, and the offset is applied relative to the context object's yaw rotation. This flag forces the context object's roll and pitch rotations to be taken into account as well.

x  
The X-coordinate of a position offset. Allowed values are integer constants between -128 and 127, inclusive, where 10 is equal to one Forge unit.

y  
The Y-coordinate of a position offset. Allowed values are integer constants between -128 and 127, inclusive, where 10 is equal to one Forge unit.

z  
The Z-coordinate of a position offset. Allowed values are integer constants between -128 and 127, inclusive, where 10 is equal to one Forge unit.

[variant-string-id](../../variant-string-id.md)  
A variation to apply to the created object, if the object type supports it.

## Example

``` megalo
--
-- Spawn a Spartan with Kat's armor:
--
global.object[0] = global.object[1].place_at_me(spartan, none, never_garbage_collect, 0, 0, 0, kat)
```

## Notes

- If the context object is facing almost exactly nose-up or nose-down, and you don't use the `absolute_orientation` flag, then the game engine will position and rotate the new object as though the context object were completely un-rotated: the new object's local forward vector will exactly match the world X-axis, and the position offsets you specify will act as world-relative X-, Y-, and Z-coordinates.

- The new object will be created as close to the context object as possible. It may not be created exactly at the context object, even if one or both of the objects are non-solid. To create one object exactly at another object, [attach](attach_to.md) the created object to the basis object and then [detach](detach.md) it.

- If the context object doesn't exist (i.e. is `no_object`), then no object will be created, and the return value will be `no_object`.

## See also

- [object.delete](delete.md)
- [object.kill](kill.md)
- [object.place_between_me_and](place_between_me_and.md)
- [object.set_garbage_collection_disabled](set_garbage_collection_disabled.md)
