---
title: "Number objects in spawn-sequence order"
summary: "Give labelled objects the numbers 0, 1, 2... in order of their spawn sequence, so map makers can leave gaps or reuse values. Also counts them."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.2"
permission: "own work"
---

# Number objects in spawn-sequence order

Checkpoints need to be numbered 0, 1, 2 and so on, with no gaps, but map makers rarely place them that way. They might use spawn sequences 0, 3 and 7, or insert a new one between 5 and 6 by giving it 6 and moving the rest. This script renumbers them in order, so the rest of the code can count on consecutive numbers.

**How it works**

- `scan_seq` goes through every spawn sequence from -100 to 100, one per tick.
- Every object with that spawn sequence gets the next number. If none has it, the number isn't used up.
- `total_cps` ends up as the highest number, which is the last checkpoint.

Objects that share a spawn sequence get the same number. Parkour Infinite uses this for checkpoint paths, where each team has its own checkpoint 3.

**How to use it**

1. Paste the script, and change `race_flag` to your label.
2. Don't use `cp_number` until `scan_seq` is above 100, about 3.5 seconds into the round. Before then, some objects aren't numbered yet.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- Checking one spawn sequence per tick keeps the cost low: one loop over the labelled objects each tick, for about 3.5 seconds.
- The lowest spawn sequence becomes 0, which Parkour Infinite uses as the Start Zone.
- Objects placed after the scan has finished won't be numbered.

## Code

```megalo
alias cp_number = allocate object.number -- 0 for the first checkpoint, then 1, 2...
alias scan_seq = allocate global.number  -- spawn sequence being checked this tick
alias next_number = allocate global.number
alias total_cps = allocate global.number -- number of the last checkpoint

on init: do
   scan_seq = -100
   next_number = 0
end

if scan_seq <= 100 then
   alias found = allocate temporary number
   found = 0
   for each object with label "race_flag" do
      if current_object.spawn_sequence == scan_seq then
         current_object.cp_number = next_number
         total_cps = next_number
         found = 1
      end
   end
   scan_seq += 1
   if found == 1 then
      next_number += 1
   end
end
```
