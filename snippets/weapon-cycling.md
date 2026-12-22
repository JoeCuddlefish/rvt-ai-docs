---
title: "Carry more than two weapons"
summary: "Let players cycle through a list of weapons with the normal swap button, by replacing the holstered weapon each time they swap."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (4-weapon system)"
permission: "own work"
---

# Carry more than two weapons

Players can only hold two weapons, but the script can change the one on their back at any time. Parkour Infinite uses this to give everyone four weapons, all reached with the normal swap button.

**How it works**

Each player has a `slot`: the place in the list of the weapon in their hands. The next weapon in the list is always on their back.

1. When the weapon in their hands is suddenly the next one in the list, they must have pressed swap. `slot` moves on by one.
2. The weapon on their back is now the old one, so it's deleted and replaced with the new next one.
3. After the last weapon, the list starts again.

If players are holding anything else, such as the weapons they spawned with, both are replaced.

**How to use it**

1. Put your weapons in both lists: `identify_item()` recognises a weapon, and `give_wanted()` creates it. Use the same numbers in both.
2. For a longer or shorter list, also change the `3` in `get_next_slot()` to the number of the last weapon. Use at least three weapons.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- Weapons are created again on every swap, so they always come back with full ammo.
- After giving a weapon, the script waits 15 ticks before checking again. Without the wait, it could act before the game has finished handing the weapon over.
- Any weapon that isn't in the list is deleted, including flags, skulls and bombs. Detached turrets are left alone. Add other exceptions in the same place.
- `add_weapon(..., secondary)` is used even for the weapon in their hands. When a player has no weapons, the first one goes to their hands.
- To give each weapon its own armor ability, use `slot` with [Give players an armor ability](give-armor-ability.md).

## Code

```megalo
alias slot = allocate player.number       -- list number of the weapon in their hands
alias swap_wait = allocate player.number  -- ticks until their weapons are checked again
alias item = allocate global.object
alias found = allocate global.number
alias wanted = allocate global.number
alias next_slot = allocate global.number

-- Sets found to the list number of item, or -1 if it isn't in the list.
function identify_item()
   found = -1
   if item.is_of_type(dmr) then
      found = 0
   end
   if item.is_of_type(magnum) then
      found = 1
   end
   if item.is_of_type(shotgun) then
      found = 2
   end
   if item.is_of_type(energy_sword) then
      found = 3
   end
end

-- Gives current_player the weapon with list number wanted.
function give_wanted()
   if wanted == 0 then
      current_player.biped.add_weapon(dmr, secondary)
   end
   if wanted == 1 then
      current_player.biped.add_weapon(magnum, secondary)
   end
   if wanted == 2 then
      current_player.biped.add_weapon(shotgun, secondary)
   end
   if wanted == 3 then
      current_player.biped.add_weapon(energy_sword, secondary)
   end
   current_player.swap_wait = 15
end

function get_next_slot()
   next_slot = current_player.slot
   next_slot += 1
   if next_slot > 3 then -- number of the last weapon
      next_slot = 0
   end
end

for each player do
   alias vehicle = allocate temporary object
   vehicle = current_player.get_vehicle()
   if current_player.swap_wait > 0 then
      current_player.swap_wait -= 1
   end
   item = current_player.get_weapon(primary)
   if  current_player.swap_wait == 0 and current_player.biped != no_object and vehicle == no_object
   and not item.is_of_type(detached_machine_gun_turret) and not item.is_of_type(detached_plasma_cannon)
   then
      -- Did they press swap?
      get_next_slot()
      identify_item()
      if found == next_slot then
         current_player.slot = found
         get_next_slot()
      end
      -- Wrong weapon in their hands: start over with the right one
      if found != current_player.slot then
         current_player.biped.remove_weapon(secondary, true)
         current_player.biped.remove_weapon(primary, true)
         wanted = current_player.slot
         give_wanted()
      end
      -- Put the next weapon on their back
      if current_player.swap_wait == 0 then
         item = current_player.get_weapon(secondary)
         identify_item()
         if found != next_slot then
            current_player.biped.remove_weapon(secondary, true)
            wanted = next_slot
            give_wanted()
         end
      end
   end
end
```
