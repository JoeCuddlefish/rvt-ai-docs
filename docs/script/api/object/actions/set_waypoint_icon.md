---
title: "object.set_waypoint_icon"
section: "Script API reference"
path: "docs/script/api/object/actions/set_waypoint_icon.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_waypoint_icon.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_waypoint_icon(icon: waypoint-icon)"
used_in_gametypes: ["alpha_zombies", "assault", "ctf_tu", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "skeeball", "speedflag", "speedpile", "stockpile", "territories"]
---

# object.set_waypoint_icon

**Signature:** `<object>.set_waypoint_icon(icon: waypoint-icon)`  
**Kind:** action on `object`

**Arguments (structured):**
- `icon` (waypoint-icon)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Change the icon that this waypoint displays.

## Arguments

[icon](../../waypoint-icon.md)  
An icon name suitable for use with an object waypoint, along with additional data as appropriate.

## Example

``` megalo
for each object with label "koth_hill" do
   current_object.set_waypoint_icon(defend)
end
```

## Notes

- If the context object doesn't exist, then this function does nothing. It's safe to call this function without checking whether the object variable you're using is `no_object`.

## See also

- [object.set_waypoint_priority](set_waypoint_priority.md)
- [object.set_waypoint_range](set_waypoint_range.md)
- [object.set_waypoint_timer](set_waypoint_timer.md)
- [object.set_waypoint_visibility](set_waypoint_visibility.md)
