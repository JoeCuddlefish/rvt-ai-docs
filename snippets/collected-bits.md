---
title: "Track objects collected in any order"
summary: "Remember which of up to 31 checkpoints, skulls or other objects each player has reached, in one number. Count them, and find the next one after a given number."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.2 (Any Order Checkpoints and skulls)"
permission: "own work"
---

# Track objects collected in any order

When checkpoints can be taken in any order, a single "next checkpoint" number isn't enough. Parkour Infinite gives each player one number where bit `n` is on once they've reached object `n`. The same code tracks hidden skulls. Setting and checking a bit is covered in [Store several on/off flags in one number](pack-flags.md); this page adds counting the bits and finding the next one.

**How to use it**

1. Give the objects the numbers 0, 1, 2... (see [Number objects in spawn-sequence order](ordered-numbering.md)).
2. With an object as `current_object`, call `make_bit()`. `bit` now has only bit `cp_number` on.
3. To mark it reached: `current_player.collected |= bit`.
4. To check whether it was already reached, copy `collected`, `&=` the copy with `bit`, and compare it with 0.
5. To count them, set `bits_left` to `collected`, set `bit_count` to 0, and call `count_bits()`.
6. To find the next one reached after number `n`, see the last part of the code. Parkour Infinite uses this to let players teleport through the checkpoints they've unlocked, in order.

**How the counting works**

`count_bits()` adds the lowest bit of `bits_left` to the count, shifts `bits_left` right by one, and calls itself again until nothing is left. Functions in RVT can call themselves, so no loop is needed.

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- Use object numbers 0 to 30 only. Bit 31 is the sign bit: `>>=` keeps copying it, so `count_bits()` would never reach 0.
- This counts object 0 too. Parkour Infinite leaves it out, because it's the Start Zone: to do the same, add `bits_left >>= 1` before calling `count_bits()`.
- Each bit checked costs a function call, so counting 30 objects every tick for every player adds up. Count only when something changes, such as when a checkpoint is reached.
- Parkour Infinite warns that more than 25 checkpoints in this mode makes crashes more likely.

## Code

```megalo
alias cp_number = allocate object.number  -- object's number, 0 to 30
alias collected = allocate player.number  -- bit n is on once object n is reached
alias bit = allocate global.number
alias bits_left = allocate global.number
alias bit_count = allocate global.number
alias position = allocate global.number
alias low_bit = allocate global.number
alias next_found = allocate global.number

-- Sets bit to a number with only bit cp_number on, for current_object.
function make_bit()
   bit = 1
   bit <<= current_object.cp_number
end

-- Adds the number of bits that are on in bits_left to bit_count. Empties bits_left.
function count_bits()
   if bits_left != 0 then
      low_bit = bits_left
      low_bit &= 1
      bit_count += low_bit
      bits_left >>= 1
      count_bits()
   end
end

-- Finds the next bit that's on after position, and puts its number in next_found.
-- Set bits_left to collected shifted right by position first.
function find_next_bit()
   if bits_left != 0 then
      bits_left >>= 1
      position += 1
      low_bit = bits_left
      low_bit &= 1
      if low_bit == 1 then
         next_found = position
         bits_left = 0 -- stop
      end
      find_next_bit()
   end
end

for each player do
   for each object with label "race_flag" do
      if current_object.shape_contains(current_player.biped) then
         make_bit()
         low_bit = current_player.collected
         low_bit &= bit
         if low_bit == 0 then -- not reached before
            current_player.collected |= bit
            current_player.score += 1
            bits_left = current_player.collected
            bit_count = 0
            count_bits()
            game.show_message_to(current_player, none, "%n checkpoints reached", bit_count)
         end
      end
   end
end

-- Example: the next reached checkpoint after checkpoint 3, or 0 if there's none.
-- (Parkour Infinite uses 0 for the Start Zone, so wrapping round goes back to the start.)
function next_reached_after_3()
   position = 3
   bits_left = current_player.collected
   bits_left >>= position
   next_found = 0
   find_next_bit()
end
```
