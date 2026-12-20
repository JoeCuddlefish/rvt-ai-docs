---
title: "Day and night cycle"
summary: "Show a clock on screen and make the map darken at night, using a timer, a huge shadow and screen effect objects."
author: "sierra s238"
source: "Discord, day cycle script"
permission: "technique only"
---

# Day and night cycle

Three separate tricks that can also be used on their own.

## A clock from a timer

Timers display as minutes and seconds, so a timer counting up looks like a clock showing hours and minutes. 720 seconds shows as `12:00`.

- Count up with `set_rate(100%)`. Twelve in-game hours then take 12 real minutes. Use a lower rate for longer days.
- When the timer reaches 780 (`13:00`), set it back to 60 (`1:00`).
- Switch between AM and PM once each time the timer reaches 720. The timer stays above 720 for many ticks, so use a flag to make sure it only switches once.

## Darkening the map

- Place one object on the map as the anchor for everything below.
- At the anchor, spawn a `golf_ball` and scale it to 128000. Spawn a `heavy_barrier` at the same place and attach the ball to it. Together they cast a shadow over the map.
- Number constants can't go above 32767, so `set_scale(128000)` isn't possible. Put 32000 in a number variable, multiply it by 4, and pass the variable.
- Spawn everything with `never_garbage_collect`.
- To bring back daylight, delete the barrier.

## Fading between day and night

The script adds screen effect objects one at a time, so the change looks gradual:

| Time | Change |
|---|---|
| 6:00 PM | Add the shadow |
| 7:00 PM | Add `fx_purple` |
| 8:30 PM | Add `fx_juicy` |
| 10:00 PM | Add `fx_orange` |
| 4:00 AM | Remove `fx_orange` |
| 4:30 AM | Remove `fx_juicy` |
| 5:00 AM | Remove `fx_purple` |
| 6:00 AM | Remove the shadow |

Each step needs its own flag so it only happens once a night. [Store several on/off flags in one number](pack-flags.md) keeps them all in one variable.

**Notes**

- The code below covers the clock only. It was written for this page and hasn't been tested in game.
- It uses script widget 0, which must exist in the gametype.
- Give the spawned objects a different label from the anchor, so a search for the anchor can't return one of them.

## Code

```megalo
alias clock = allocate global.timer
alias is_pm = allocate global.number
alias can_switch = allocate global.number

on init: do
   clock = 600 -- 10:00 AM
   clock.set_rate(100%)
   is_pm = 0
   can_switch = 1
end

if clock >= 780 then -- 13:00 becomes 1:00
   clock = 60
   can_switch = 1
end

if clock >= 720 and can_switch == 1 then -- noon or midnight
   is_pm ^= 1
   can_switch = 0
end

for each player do
   script_widget[0].set_visibility(current_player, true)
   if is_pm == 1 then
      script_widget[0].set_text("%n PM", clock)
   end
   if is_pm == 0 then
      script_widget[0].set_text("%n AM", clock)
   end
end
```
