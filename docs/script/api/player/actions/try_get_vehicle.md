---
title: "player.try_get_vehicle"
section: "Script API reference"
path: "docs/script/api/player/actions/try_get_vehicle.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player/actions/try_get_vehicle.html"
api_kind: "action"
owner: "player"
signature: "<player>.get_vehicle() -> object"
returns: "object"
aliases: ["try_get_vehicle"]
used_in_gametypes: ["ctf_tu", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "koth_tu", "race", "rally", "rocket_hog_race", "scarab", "slayer_tu", "territories"]
---

# player.try_get_vehicle

**Signature:** `<player>.get_vehicle() -> object`  
**Kind:** action on `player`

**Used in commented gametypes:** [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Territories](../../../../../examples/gametypes/territories.txt)

a.k.a. player.get_vehicle

When called on a player, this function returns the vehicle that the player is occupying or boarding.

When Bungie and 343i use this function, they often manually clear the object variable they are assigning to before calling the function. That functionality is automated in this Megalo dialect: calling the function with the name `get_vehicle` will compile in an assignment to `no_object` before the call, while calling the function with the name `try_get_vehicle` will not.

This function returns [object](../../object.md). Calling this function without storing its return value in a variable is an error.

## Example

``` megalo
--
-- Award points for killing an enemy using a sniper rifle while riding in a revenant.
--
for each player do
   alias killer  = global.player[0]
   alias vehicle = global.object[0]
   if current_player.killer_type_is(kill) then
      --
      -- The player is dead.
      --
      global.number[0] = current_player.get_death_damage_type()
      if global.number[0] == enums.damage_reporting_type.sniper_rifle then
         killer  = current_player.get_killer()
         vehicle = killer.get_vehicle()
         if vehicle.is_of_type(revenant) then
            killer.score += 1
         end
      end
   end
end
```

## Notes

- As mentioned in the description, this function also works for checking if a player is hijacking or boarding a vehicle. Vehicles can have multiple seats defined for them in the game data, and boarding relies on special "seats" that are flagged as being exclusively for boarding.

## See also

- [player.force_into_vehicle](force_into_vehicle.md)
