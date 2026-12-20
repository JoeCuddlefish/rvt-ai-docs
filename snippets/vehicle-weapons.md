---
title: "Remove or disable vehicle weapons"
summary: "Make unarmed vehicles by deleting their weapons, or by attaching the weapons in a way that stops them firing."
author: "Rabid MagicMan and Weesee"
source: "Discord, Removing or Disabling Vehicle Weapons thread, 2023-09-13 and 2024-01-30"
permission: "technique only"
---

# Remove or disable vehicle weapons

A vehicle's weapons are separate objects attached to it. To find them, loop over every object and look for ones whose distance to the vehicle is 0.

**Three options**

- **Delete them:** the vehicle has no weapons at all.
- **Disable them:** attach each weapon to the vehicle again at 0, 0, 0. It stays visible but can't be used.
- **Delete only the main cannon:** on a scorpion or wraith, delete the first weapon found and keep the rest, so the gunner still has a turret. This relies on the cannon being found first.

**Players who join late**

Most vehicle weapons aren't networked, so a change made by the host isn't sent to players who join afterwards. They may see themselves firing, but the shots do no damage and nobody else sees them. It only happens with a vehicle that spawned before they joined and hasn't respawned since, which is why it's easy to miss.

| Weapon | Late joiners |
|---|---|
| Turrets that can be detached | Fine |
| Scorpion, wraith and revenant cannons, falcon nose gun | Fine |
| Other built-in weapons, such as on the ghost and banshee | May still seem to fire |

**Choosing a vehicle**

- For an unarmed Covenant ground vehicle, Weesee suggests the revenant. Its cannon is one of the safe ones, and it has a passenger seat.
- If a turret or cannon isn't needed at all, delete it rather than disabling it.

**Notes**

- The code below was written for this page and hasn't been tested in game.
- It needs a Forge label called `unarmed`, and uses one object number on each vehicle so it only runs once.
- It skips spartans and elites, so that it can't delete someone sitting in the vehicle.
- Weesee advises against building custom vehicles this way, because it's very hard to get right.

## Code

```megalo
alias vehicle = allocate global.object
alias gap = allocate global.number
alias weapons_done = allocate object.number

for each object with label "unarmed" do
   if current_object.weapons_done == 0 then
      current_object.weapons_done = 1
      vehicle = current_object
      for each object do
         gap = current_object.get_distance_to(vehicle)
         if gap == 0 and current_object != vehicle and not current_object.is_of_type(spartan) and not current_object.is_of_type(elite) then
            current_object.delete()
            -- to disable instead of delete, use this line:
            -- current_object.attach_to(vehicle, 0, 0, 0, relative)
         end
      end
   end
end
```
