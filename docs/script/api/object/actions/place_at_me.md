---
title: "object.place_at_me"
section: "Script API reference"
path: "docs/script/api/object/actions/place_at_me.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/actions/place_at_me.html"
api_kind: "action"
owner: "object"
signature: "<object>.place_at_me(type: object-type, label: forge-label, flags, x: vector3:x, y: vector3:y, z: vector3:z, None: variant-string-id) -> object"
returns: "object"
aliases: ["create_object"]
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "race", "rally", "rocket_hog_race", "scarab", "skeeball", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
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

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Spawn a new object at this object.

This function returns [object](../../object.md).

## Arguments

[type](../../object-type.md)  
A type of object that can exist in the game world.

[label](../../forge-label.md)  
A string literal containing the name of a Forge label, or an integer constant denoting the index of a Forge label in the game variant's label list.

flags  
The word `none`, or one or more of the following flags separated with the `|` symbol:

never_garbage_collect  
Prevents the created object from being garbage-collected.

suppress_effect  
Supress the effect of spawning, which includes the blue spawn glow effect and the spawning sound.

absolute_orientation  
Unknown.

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

- The new object will be created as close to the context object as possible. It may not be created exactly at the context object, even if one or both of the objects are non-solid. To create one object exactly at another object, [attach](attach_to.md) the created object to the basis object and then [detach](detach.md) it. Alternatively, you could also use [place_between_me_and](place_between_me_and.md) to place an object exactly at another object, however most objects will be placed "looking" straight up if this method is used.

## See also

- [object.delete](delete.md)
- [object.kill](kill.md)
- [object.place_between_me_and](place_between_me_and.md)
- [object.set_garbage_collection_disabled](set_garbage_collection_disabled.md)
