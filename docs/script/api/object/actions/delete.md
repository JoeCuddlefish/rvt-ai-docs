---
title: "object.delete"
section: "Script API reference"
path: "docs/script/api/object/actions/delete.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/delete.html"
api_kind: "action"
owner: "object"
signature: "<object>.delete()"
used_in_gametypes: ["assault", "ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "headhunter", "invasion", "invasion_breakpoint", "invasion_slayer", "juggernaut", "koth_tu", "oddball", "power_slayer", "prop_hunt_revamped", "quarantine", "race", "rally", "rocket_hog_race", "run_from_joe", "scarab", "skeeball", "slayer", "slayer_tu", "speedflag", "speedpile", "stockpile", "territories"]
---

# object.delete

**Signature:** `<object>.delete()`  
**Kind:** action on `object`

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Juggernaut](../../../../../examples/gametypes/juggernaut.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Prop Hunt Revamped](../../../../../examples/gametypes/prop_hunt_revamped.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Race](../../../../../examples/gametypes/race.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Run From Joe](../../../../../examples/gametypes/run_from_joe.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer](../../../../../examples/gametypes/slayer.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Delete this object from the game world.

## Example

``` megalo
for each object with label "team_only" do
   if game.teams_enabled == 0 then
      current_object.delete()
   end
end
for each object with label "ffa_only" do
   if game.teams_enabled != 0 then
      current_object.delete()
   end
end
```

## Notes

- If the context object doesn't exist, then this function does nothing. It's safe to call this function without checking whether the object variable you're using is `no_object`.

- Deleting a player's current biped will cause them to instantaneously respawn, without deducting from their pool of lives in limited-life game variants. Continuously deleting their biped over a span of time will cause the screen to hard-cut to black for them, with no HUD widgets visible and no game sounds audible besides some announcer voiceovers.

- If one biped is assassinating another, deleting the victim will not interrupt the killer's assassination animation.

## See also

- [object.kill](kill.md)
- [object.place_at_me](place_at_me.md)
- [object.place_between_me_and](place_between_me_and.md)
- [object.set_garbage_collection_disabled](set_garbage_collection_disabled.md)
