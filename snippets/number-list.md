---
title: "Store a long list in a few numbers"
summary: "Keep a list of small values, such as the order of rooms, waves or songs, by packing eight of them into each number. One networked number then gives every player the same random version of it."
author: "EliteCuddlefish"
source: "Endless parkour script (in development), 2026-12-23"
permission: "own work"
---

# Store a long list in a few numbers

Megalo has no lists. The obvious way to look up one of 32 values is an `if` for each. But a number has 16 bits, and a value from 0 to 3 only needs 2 of them, so eight values fit in one number.

| A list of 32 values, compiled | Actions | Conditions | Triggers |
|---|---|---|---|
| One `if` for each value | 65 | 32 | 33 |
| This script | 26 | 4 | 7 |

**What it's useful for**

- An order of rooms, waves, weapons or songs that you worked out beforehand, with rules a random pick can't follow: nothing twice in a row, everything equally often, or a path that ends where it began.
- An order that has to be the same on every machine in [`on local`](find-local-player.md). Picking with `rand` there would give each player something else.

**How it works**

1. `place` divided by 8 says which number to look in, and the remainder says which of its eight values to take.
2. `>>=` moves that value to the lowest bits, and `&= 3` clears everything else.
3. `seed` picks where in the list to start (32 ways) and swaps the values around with `^=` (4 ways). That makes 128 versions of one list, and each still follows the same rules, as long as they also hold from the last entry to the first.

**How to use it**

1. Make your list and turn it into numbers with this Python script:

```python
items = [0, 2, 3, 1, 2, 3, 2, 3, 1, 3, 0, 3, 0, 1, 0, 2, 3, 2, 1, 2, 3, 1, 0, 1, 2, 0, 3, 2, 0, 1, 0, 1]
for i in range(0, len(items), 8):
    n = sum(value << 2 * j for j, value in enumerate(items[i:i + 8]))
    print(n - 65536 if n > 32767 else n)
```

2. Put the numbers in `get_item()`, one `if` for each. For a list of another length, change `32`, and `128` to the new length times 4.
3. Set `place`, call `get_item()`, and read `item`. Places after the end start over from the beginning.
4. In `on local`, wait until `seed` isn't 0. It's 0 until the host's number has arrived.

**Other sizes**

| Values | Bits | `8` becomes | `*= 2` becomes | `&= 3` becomes | `4` becomes |
|---|---|---|---|---|---|
| 0 or 1 | 1 | `16` | nothing: leave the line out | `&= 1` | `2` |
| 0 to 3 | 2 | `8` | `*= 2` | `&= 3` | `4` |
| 0 to 15 | 4 | `4` | `*= 4` | `&= 15` | `16` |

The third column is how many values fit in one number, and the last one is how many ways there are to swap them. `rand` needs the length of the list times that last column. In the Python script, change both `8`s the same way, and the `2` to the number of bits.

**Notes**

- The code below is a more general version of the original. It was compile-checked and compared with the original in a simulator, but neither has been tested in game yet.
- For a fixed order, leave out `on init` and set `seed` to 1.
- To use more than four different things, let groups take turns. The original has 12 rooms in three groups of four: the remainder of the place divided by 3 picks the group, and the list picks the room in it. A room then can't come back within three places.
- For separate on/off values that change during the game, see [Store several on/off flags in one number](pack-flags.md).

## Code

```megalo
alias place = allocate global.number -- in: which entry, from 0 up
alias item = allocate global.number  -- out: the value there, 0 to 3
alias word = allocate global.number
alias shift = allocate global.number
alias seed = allocate global.number  -- which version of the list this game uses, 1 to 128
declare place with network priority local
declare item with network priority local
declare word with network priority local
declare shift with network priority local
declare seed with network priority high

on init: do
   seed = rand(128)
   seed += 1
end

function get_item()
   -- where to start
   word = seed
   word -= 1
   word /= 4
   word += place
   word %= 32
   -- which number, and which part of it
   shift = word
   shift %= 8
   shift *= 2
   word /= 8
   if word == 0 then
      item = -4488
   end
   if word == 1 then
      item = -31539
   end
   if word == 2 then
      item = 18331
   end
   if word == 3 then
      item = 17586
   end
   item >>= shift
   item &= 3
   -- swap the values around
   word = seed
   word %= 4
   item ^= word
end
```
