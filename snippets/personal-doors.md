---
title: "Doors and blocks that change for one player only"
summary: "Walk into a zone to open a door or make a block appear, without affecting anyone else. Each player has their own progress through the map."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (Local Despawn)"
permission: "own work"
---

# Doors and blocks that change for one player only

In a course that everyone runs at their own pace, a door opened by one player shouldn't open for the rest. This script keeps the state of every door on each player's own machine, so each player has to find the switch themselves.

**How it works**

- A switch is a zone. Walking into it sets `pressed` to 1 on your machine only, because the variable has `local` network priority.
- A door is hidden by attaching it to a `hill_marker`, which makes it invisible and non-solid. Detaching it brings it back.
- This all happens in `on local`, so on other players' machines the door is still closed.

It works because the host accepts each client's own position: if you can walk through the door on your machine, you're through.

**How to use it**

1. Create the Forge labels `door` and `door_switch`.
2. Give a door and its switch the same spawn sequence, from 1 up.
3. Set the team of the door:

| Door's team | Before the switch | After the switch |
|---|---|---|
| Any other team | Solid | Gone |
| Blue | Gone | Solid |

4. Optional: a `door_switch` with spawn sequence -100 resets every switch for the player who enters it. Put one at the start of the course.
5. Paste the script from [Local player execution](find-local-player.md), which provides `client`, and put the code below inside its `on local` trigger. A script can only have one.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- `client` is never set on the host. On a dedicated server, as in MCC's custom game browser, no player is the host. In a game hosted by a player, the doors never change for that player.
- The host still has every door in its original state. Test anything the host decides, such as grenades and projectiles.
- Every door checks every switch each tick. With many of them, store each door's switch in an object variable the first time you find it, as Parkour Infinite does.
- The marker is moved onto the door's origin before the door is attached to it. `place_between_me_and` would put it at the door's center, so an object whose origin is somewhere else would come back in a different place.
- For a door that opens for everyone, use a normal trigger and leave out `client`. Parkour Infinite has a version where the "switch" is an object, such as a landmine, and the door opens when it's destroyed.

## Code

```megalo
alias pressed = allocate object.number  -- on a switch: 1 once this machine's player has used it
declare object.pressed with network priority local
alias home = allocate object.object     -- on a door: marker it's hidden in
declare object.home with network priority local
alias door = allocate global.object
declare door with network priority local
alias is_hidden = allocate global.number
declare is_hidden with network priority local

on local: do
   -- The code that finds client goes here (see Local player execution)

   if client != no_player then
      for each object with label "door_switch" do
         if current_object.shape_contains(client.biped) and not client.biped.is_of_type(monitor) then
            current_object.pressed = 1
            if current_object.spawn_sequence == -100 then -- reset them all
               for each object with label "door_switch" do
                  current_object.pressed = 0
               end
            end
         end
      end

      for each object with label "door" do
         door = current_object
         is_hidden = 0
         for each object with label "door_switch" do
            if current_object.spawn_sequence == door.spawn_sequence and current_object.pressed == 1 then
               is_hidden = 1
            end
         end
         if door.team == team[1] then -- blue doors work the other way round
            is_hidden ^= 1
         end
         if door.home == no_object then
            door.home = door.place_at_me(hill_marker, none, none, 0, 0, 0, none)
            door.home.attach_to(door, 0, 0, 0, relative) -- exact position
            door.home.detach()
         end
         if is_hidden == 1 then
            door.attach_to(door.home, 0, 0, 0, relative)
         end
         if is_hidden == 0 then
            door.detach()
         end
      end
   end
end
```
