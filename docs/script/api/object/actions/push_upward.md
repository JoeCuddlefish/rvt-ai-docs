---
title: "object.push_upward"
section: "Script API reference"
path: "docs/script/api/object/actions/push_upward.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/push_upward.html"
api_kind: "action"
owner: "object"
signature: "<object>.push_upward()"
aliases: ["apply_upward_impulse"]
used_in_gametypes: ["forge_race", "headhunter", "quarantine", "scarab", "skeeball"]
---

# object.push_upward

**Signature:** `<object>.push_upward()`  
**Kind:** action on `object`

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt)

a.k.a. object.apply_upward_impulse

This function pushes the context object upward with a random amount of force, and a random offset to the force vector. Headhunter uses it to push dropped skulls upward from a dying player in a somewhat random manner.

## Example

``` megalo
current_object.push_upward()
```

## See also

- [object.get_orientation](get_orientation.md)
- [object.get_speed](get_speed.md)
