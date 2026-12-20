---
title: "object.detach"
section: "Script API reference"
path: "docs/script/api/object/actions/detach.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/detach.html"
api_kind: "action"
owner: "object"
signature: "<object>.detach()"
used_in_gametypes: ["assault", "forge_race", "invasion", "invasion_breakpoint", "pictionary", "prop_hunt_revamped", "quarantine", "scarab", "speedflag", "speedpile"]
---

# object.detach

**Signature:** `<object>.detach()`  
**Kind:** action on `object`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt)

This function detaches an object from anything it has been attached to — even if that attachment wasn't set up by script.

## Example

``` megalo
current_object.detach()
```

## Notes

- Detaching a player's carried weapons will cause those weapons to drop into the game world. Of course, it would probably be better to use [object.remove_weapon](remove_weapon.md) to achieve this effect more directly.

- If a player is occupying a vehicle, calling this function on their biped will instantly force them out of the vehicle.

- Detaching a player's equipped Armor Ability will not cause them to drop it; however, the Armor Ability's 3D model (ordinarily visible on the player's back) will detach and stop moving in synch with the player. At this point, a script can move the ability independently of the player without the player losing it (though the effects of moving an equipped Armor Ability out of bounds have not been tested). Armor Abilities in this state do not have physics and collision, and will remain wherever a script places them until such time as the player carrying them is killed: the ability will teleport back to the player's body at that moment.

  A jetpack moved in this manner will show thruster animations without moving whenever its carrier uses it. Other abilities have glowing lights whose brightness indicates the player's ability energy (i.e. cooldown).

  The most interesting side-effect of detaching an Armor Ability occurs when Active Camo is used: the radar-jamming effect comes from the Armor Ability's 3D model and remains centered on that, not on the carrier. No other Armor Abilities have gameplay side-effects from being detached, even when their visuals would imply it; Armor Lock, for example, shows EMP surge graphics on the ability while it's held, but the EMP itself still comes from the player.

## See also

- [object.attach_to](attach_to.md)
