---
title: "Use a weapon pickup as a button"
summary: "Give players a 'hold to interact' action at a spot on the map, by placing a weapon there and checking who picks it up."
author: "Cantaloupe0"
source: "Discord, flyable pelican and phantom mod v15 and v20"
permission: "technique only"
---

# Use a weapon pickup as a button

Megalo has no "press to use" action for arbitrary objects. A weapon already has a hold-to-pick-up prompt, so it can stand in for one. The flyable pelican mod puts a bomb at each pilot seat and treats picking it up as asking to get in.

**How it works**

1. Attach a bomb to the thing players should interact with.
2. Each tick, call `get_carrier()` on the bomb.
3. If it returns a player, that player pressed the button. Delete the bomb and run your action.
4. A new bomb is placed on the next tick, ready for the next player.

**Notes**

- The code below was written for this page and hasn't been tested in game.
- `set_weapon_pickup_priority(high)` makes the game prefer this weapon when others are nearby.
- The bomb is visible. The mod hides it by calling `set_hidden(true)` on it every tick from `on local`.
- To turn the button off, delete the bomb and stop placing new ones.

## Code

```megalo
alias button = allocate object.object

for each object with label "button" do
   if current_object.button == no_object then
      current_object.button = current_object.place_at_me(bomb, none, never_garbage_collect | suppress_effect, 0, 0, 0, none)
      current_object.button.set_weapon_pickup_priority(high)
      current_object.button.set_invincibility(1)
      current_object.button.attach_to(current_object, 0, 0, 5, relative)
   end
   alias presser = allocate temporary player
   presser = current_object.button.get_carrier()
   if presser != no_player then
      current_object.button.delete()
      game.show_message_to(presser, none, "Button pressed!")
   end
end
```
