---
title: "Let players place temporary blocks"
summary: "Press a button to create a block under your feet that disappears after a few seconds, with no lag, for bridges and double jumps."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (block placing)"
permission: "own work"
---

# Let players place temporary blocks

Parkour Infinite gives players a limited number of blocks. Using active camo in mid-air places one just ahead of and below them, so they can land on it and jump again.

**How it works**

1. **The host** notices the ability being used, deletes it, takes one block away, and sets the player's `placing` to 15, which counts down to 0. `placing` has `high` network priority, so every client gets to know about it.
2. **Each client** creates its own copy of the block in `on local`, at the player's position on that machine. `placed` makes sure that happens once per press.
3. **Each client** deletes its blocks when they're 5 seconds old.

Creating the block locally matters here. A block made by the host would appear where the host thinks the player is, which is behind where they really are by the time it shows up. The block has to be under their feet on their own screen.

**How to use it**

1. Create a Forge label called `placed_block`.
2. Set `blocks_left` to give players blocks. The example gives 3 on every spawn.
3. Players need an active camo to press. See [Give players an armor ability](give-armor-ability.md) to hand them out again after each use.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- The host doesn't have the blocks. On a dedicated server, as in MCC's custom game browser, no player is the host. In a game hosted by a player, that player can't see or stand on them. Checks in normal triggers don't find them either.
- Every client creates blocks for every player, so others can see and use them too. To make them private, add a check for `current_player == client` from [Local player execution](find-local-player.md).
- A script can only have one `on local` trigger. If you already have one, put this code inside it.

## Code

```megalo
alias host = allocate global.number          -- 1 on the host, 0 on every client
declare host with network priority local
alias blocks_left = allocate player.number
alias placing = allocate player.number       -- above 0 for a moment after pressing the button
declare player.placing with network priority high
alias placed = allocate player.number        -- 1 once this machine has made the block
declare player.placed with network priority local
alias age = allocate object.number           -- ticks since this machine made the block
declare object.age with network priority local
alias block = allocate global.object
declare block with network priority local

do
   host = 1
end

-- Host: the button
for each player do
   alias ability = allocate temporary object
   ability = current_player.get_armor_ability()
   if current_player.biped == no_object then
      current_player.blocks_left = 3
   end
   if current_player.placing > 0 then
      current_player.placing -= 1
   end
   if  ability.is_of_type(active_camo_aa) and ability.is_in_use()
   and current_player.placing == 0 and current_player.blocks_left > 0
   then
      ability.delete()
      current_player.placing = 15
      current_player.blocks_left -= 1
      game.show_message_to(current_player, none, "%n blocks left.", current_player.blocks_left)
   end
end

on local: do
   if host == 0 then
      for each player do
         if current_player.placing > 0 and current_player.placed == 0 then
            block = current_player.biped.place_at_me(block_1x1_flat, "placed_block", never_garbage_collect, 5, 0, -3, none)
            block.attach_to(current_player.biped, 5, 0, -2, relative) -- exact position
            block.detach()
            current_player.placed = 1
         end
         if current_player.placing == 0 then
            current_player.placed = 0
         end
      end
      for each object with label "placed_block" do
         current_object.age += 1
         if current_object.age > 300 then
            current_object.delete()
         end
      end
   end
end
```
