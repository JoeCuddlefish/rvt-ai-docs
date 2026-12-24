---
title: "Join rooms together, doorway to doorway"
summary: "Move a whole room of Forge pieces so its entrance lines up with another room's exit, at any angle. For courses in a random order, or ones that never end."
author: "EliteCuddlefish"
source: "Endless parkour script (in development), 2026-12-23"
permission: "own work"
---

# Join rooms together, doorway to doorway

Build a few rooms anywhere on the map, and let the script put them one after another. Rooms can turn left, turn right or go up and down: each one is moved and rotated until its entrance is exactly where the previous room's exit is.

**How it works**

1. Every room has two markers: one in its entrance, facing into the room, and one in its exit, facing out.
2. The script puts an invisible "seat" where each piece is, and ties it to the entrance with an [offset attach](offset-attach.md). There's one for the exit too.
3. To move a room, it puts the entrance marker where the other room's exit is. The seats follow, and then each piece is put on its seat: attached, detached again, and turned the same way. A detached piece is a normal, solid object.

**How to use it**

1. Create the Forge labels `room`, `exit` and `piece`.
2. Build each room and give everything in it the same spawn sequence: 0 for the first room, then 1, 2 and so on.
3. Put a hill marker labelled `room` in the middle of the entrance, facing in. Put one labelled `exit` in the middle of the exit, facing out, at the same height above the floor.
4. Give all the room's pieces the label `piece`, and set their physics to fixed.
5. Paste the script. Room 0 stays where it is, and the others are joined on in order. To choose the order yourself, change the check on `built`. [Store a long list in a few numbers](number-list.md) can hold a long or random-looking one.

You can also call the functions yourself: set `room` to a room's entrance marker and `spot` to any object, then call `place_room()`. A room can be moved as often as you like.

**Notes**

- The code below is a shorter version of the original. It was compile-checked and compared with the original in a simulator, but neither has been tested in game yet.
- `get_distance_to` rounds up to a tenth of a unit, so a piece can end up to 0.1 units further from the entrance than you built it. The error doesn't grow when a room is moved again. Let pieces overlap a little, so no gaps show.
- Leave space for the finished course. The script doesn't check whether rooms overlap.
- Every piece uses script data, and the game only has room for 512 such objects. See [Scripted object count limit](../docs/script/scripted-object-count-limit.md). Each piece also gets two invisible helper objects.
- The seat is placed first, so the helper can point at the piece's origin. `place_between_me_and` aims at the middle of an object, and some pieces, such as ramps, have their origin somewhere else.
- It handles one room per tick, so a big map doesn't do everything at once.

## Making it endless

With enough rooms to choose from, you can use them again and again, and each player can walk through a course that never ends. These are the rules the original follows:

- **Only three rooms are in place for each player:** the one they're in, the one before and the one after. When they walk into the next room, the room furthest behind is moved to the front.
- **Every machine moves its own rooms.** Put the code in `on local`, and only follow the player who owns the machine (see [Local player execution](find-local-player.md)). The server accepts each player's own position, as with [personal doors](personal-doors.md). Wait about a second before learning the rooms, so the map has loaded.
- **The order is the same for everyone.** Only the part of it that's in place differs, so players who are in the same room see the same thing.
- **Nobody can see a room appear.** Put a panel in front of each exit, so that from inside a room you can never see through two doorways in a row. Check every combination of left, right and straight, because any room can follow another.
- **A room can't be needed twice at once.** It must not come back within three places. Leave more rooms in between, so players don't notice the repeats.
- **The course has to stay on the map.** Count the turns in one pass through the order. If they add up to a quarter turn, the course is back where it started after four passes, and after two for a half turn. If they add up to nothing, it usually drifts further away with every pass.

Other players can look as if they walk through walls or stand in the air, because their rooms aren't in place on your machine.

## Code

```megalo
alias room = allocate global.object    -- the entrance marker of the room to learn or place
alias spot = allocate global.object    -- where place_room() puts that entrance
alias thing = allocate global.object
alias new_seat = allocate global.object
alias helper = allocate global.object
alias distance = allocate global.number
alias built = allocate global.number   -- how many rooms are in place
alias busy = allocate global.number
declare room with network priority local
declare spot with network priority local
declare thing with network priority local
declare new_seat with network priority local
declare helper with network priority local
declare distance with network priority local
declare built with network priority local
declare busy with network priority local

alias seat = allocate object.object    -- on a piece: marks its place in the room, and moves along with the entrance
alias way_out = allocate object.object -- on an entrance: the same, for the room's exit
alias learned = allocate object.number
declare object.seat with network priority local
declare object.way_out with network priority local
declare object.learned with network priority local

-- Makes new_seat: an invisible object exactly where thing is, that moves and turns along with room.
function make_seat()
   new_seat = thing.place_between_me_and(thing, sound_emitter_alarm_1, 0)
   new_seat.attach_to(thing, 0, 0, 0, relative) -- exactly on its origin
   new_seat.detach()
   new_seat.copy_rotation_from(thing, true)
   helper = room.place_between_me_and(new_seat, sound_emitter_alarm_1, 0) -- its top points at new_seat
   distance = room.get_distance_to(new_seat)
   new_seat.attach_to(helper, 0, 0, 100, relative) -- attach first, then scale: that moves it to the right distance
   helper.set_scale(distance)
   helper.copy_rotation_from(helper, true) -- updates the scale
   helper.attach_to(room, 0, 0, 0, relative)
end

-- Call once for each room, before it's moved.
function learn_room()
   room.learned = 1
   for each object with label "exit" do
      if current_object.spawn_sequence == room.spawn_sequence then
         thing = current_object
         make_seat()
         room.way_out = new_seat
      end
   end
   for each object with label "piece" do
      if current_object.spawn_sequence == room.spawn_sequence then
         thing = current_object
         make_seat()
         current_object.seat = new_seat
      end
   end
end

-- Moves room, with all its pieces, so its entrance is at spot and faces the same way.
function place_room()
   room.attach_to(spot, 0, 0, 0, relative)
   room.detach()
   room.copy_rotation_from(spot, true) -- the seats follow
   for each object with label "piece" do
      if current_object.spawn_sequence == room.spawn_sequence then
         current_object.attach_to(current_object.seat, 0, 0, 0, relative)
         current_object.detach()
         current_object.copy_rotation_from(current_object.seat, true)
      end
   end
end

-- Example: join all the rooms in the order of their spawn sequence.
do
   busy = 0
   for each object with label "room" do
      if busy == 0 and current_object.learned == 0 then
         busy = 1
         room = current_object
         learn_room()
      end
   end
   for each object with label "room" do
      if busy == 0 and current_object.spawn_sequence == built then
         busy = 1
         room = current_object
         if built > 0 then
            place_room()
         end
         spot = room.way_out -- the next room goes here
         built += 1
      end
   end
end
```
