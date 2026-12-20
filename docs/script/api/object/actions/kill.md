---
title: "object.kill"
section: "Script API reference"
path: "docs/script/api/object/actions/kill.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/kill.html"
api_kind: "action"
owner: "object"
signature: "<object>.kill(silent: bool)"
used_in_gametypes: ["alpha_zombies", "assault", "forge_race", "invasion", "invasion_breakpoint", "oddball", "pictionary", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab"]
---

# object.kill

**Signature:** `<object>.kill(silent: bool)`  
**Kind:** action on `object`

**Arguments (structured):**
- `silent` (bool)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt)

Kill an object.

## Arguments

[silent](../../bool.md)  
Controls whether the object's death counts toward any statistics.

## Example

``` megalo
for each object with label "avoid_me" do
   for each player do
      if current_object.shape_contains(current_player.biped) then
         current_player.biped.kill(false)
      end
   end
end
```

## See also

- [object.delete](delete.md)
- [object.health](../accessors/health.md)
- [object.max_health](../accessors/max_health.md)
- [object.max_shields](../accessors/max_shields.md)
- [object.place_at_me](place_at_me.md)
- [object.place_between_me_and](place_between_me_and.md)
- [object.set_garbage_collection_disabled](set_garbage_collection_disabled.md)
- [object.set_invincibility](set_invincibility.md)
- [object.shields](../accessors/shields.md)
