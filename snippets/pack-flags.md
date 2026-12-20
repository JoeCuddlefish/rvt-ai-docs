---
title: "Store several on/off flags in one number"
summary: "Save variables by using each bit of a number as its own true/false value. How to set, clear, toggle and check a bit."
author: "Sofasleeper5 and sierra s238"
source: "Discord, day cycle script"
permission: "technique only"
---

# Store several on/off flags in one number

Variables are limited, and an on/off value wastes most of a number. Each bit of a number can hold its own flag instead. sierra s238's day cycle script keeps six flags in one global number this way, and credits Sofasleeper5 for the check.

| To do this | Use |
|---|---|
| Turn a flag on | `flags \|= flag_name` |
| Turn a flag off | `flags ~= flag_name` |
| Switch a flag | `flags ^= flag_name` |
| Check a flag | copy `flags`, then `&=` the copy with `flag_name` |

**Notes**

- The code below was written for this page and hasn't been tested in game.
- Check a copy, never `flags` itself, because `&=` would erase the other flags.
- Compare the result with 0, or with the flag's own value. A flag that is on gives its own value (such as 4), not 1.
- Give each flag a power of two: `0b0001`, `0b0010`, `0b0100` and so on.
- This also works on object, player and team numbers.
- See [Operators](../docs/script/operators.md) for the full list of bit operations.

## Code

```megalo
alias flags = allocate global.number
alias flag_door_open  = 0b0001
alias flag_boss_dead  = 0b0010
alias flag_night_time = 0b0100

on init: do
   flags = 0
   flags |= flag_door_open -- on
   flags ~= flag_door_open -- off
   flags ^= flag_night_time -- switch
end

do
   alias check = allocate temporary number
   check = flags
   check &= flag_night_time
   if check != 0 then
      -- it is night
   end
end
```
