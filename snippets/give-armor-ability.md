---
title: "Give players an armor ability"
summary: "Give or switch a player's armor ability from script, by placing one on them for the game to pick up, and clean up the ones left lying around."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3"
permission: "own work"
---

# Give players an armor ability

`add_weapon` doesn't have an equivalent for armor abilities. But a player without an ability picks one up just by touching it, so the script can delete their current one and place another on top of them.

**How it works**

1. If the player's ability isn't the one in `wanted_ability`, it's deleted.
2. The new one is placed at the player, who picks it up straight away.
3. Abilities that nobody has carried for 20 ticks are deleted. This covers ones that were missed, and ones dropped by players who died.

**How to use it**

1. Create a Forge label called `given_ability`.
2. Set `wanted_ability` for each player. The example changes it with the weapon in their hands, as Parkour Infinite does: swapping weapons also swaps abilities.
3. To add abilities, copy one of the blocks in `give_wanted_ability()`. The names are `sprint`, `jetpack`, `active_camo_aa`, `drop_shield`, `armor_lock`, `evade` and `hologram`.

**Abilities as buttons**

An ability is also the easiest way to give players an extra button. Check `is_in_use()`, delete the ability so it doesn't do its normal job, and run your own code. The script gives it back afterwards. Parkour Infinite uses drop shield to [enter spectator mode](spectator-mode.md) and active camo to [place a block](place-blocks.md).

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- Don't replace an ability while `is_in_use()` is true or while the player is in a vehicle. The code checks for both.
- The new ability appears a moment later, so `give_wait` stops the script from placing another every tick until then. That's an addition: Parkour Infinite places several and relies on the clean-up.
- Every new ability starts fully charged.

## Code

```megalo
alias wanted_ability = allocate player.number -- 0 = leave alone, 1 = sprint, 2 = jetpack, 3 = active camo
alias give_wait = allocate player.number      -- ticks until another one can be placed
alias idle_ticks = allocate object.number     -- how long this ability has been lying around
alias ability = allocate global.object        -- what the player has now

function give_wanted_ability()
   if current_player.wanted_ability == 1 and not ability.is_of_type(sprint) then
      ability.delete()
      current_player.biped.place_at_me(sprint, "given_ability", none, 0, 0, 2, none)
      current_player.give_wait = 10
   end
   if current_player.wanted_ability == 2 and not ability.is_of_type(jetpack) then
      ability.delete()
      current_player.biped.place_at_me(jetpack, "given_ability", none, 0, 0, 2, none)
      current_player.give_wait = 10
   end
   if current_player.wanted_ability == 3 and not ability.is_of_type(active_camo_aa) then
      ability.delete()
      current_player.biped.place_at_me(active_camo_aa, "given_ability", none, 0, 0, 2, none)
      current_player.give_wait = 10
   end
end

for each player do
   alias weapon = allocate temporary object
   alias vehicle = allocate temporary object

   -- Example: the ability depends on the weapon in their hands
   weapon = current_player.get_weapon(primary)
   current_player.wanted_ability = 1
   if weapon.is_of_type(shotgun) then
      current_player.wanted_ability = 2
   end
   if weapon.is_of_type(dmr) then
      current_player.wanted_ability = 3
   end

   if current_player.give_wait > 0 then
      current_player.give_wait -= 1
   end
   ability = current_player.get_armor_ability()
   vehicle = current_player.get_vehicle()
   if current_player.give_wait == 0 and vehicle == no_object and not ability.is_in_use() then
      give_wanted_ability()
   end
end

-- Delete abilities nobody is carrying
for each object with label "given_ability" do
   current_object.idle_ticks += 1
   for each player do
      ability = current_player.get_armor_ability()
      if ability == current_object then
         current_object.idle_ticks = 0
      end
   end
   if current_object.idle_ticks > 20 then
      current_object.delete()
   end
end
```
