---
title: "Check if an object is attached to something"
summary: "Tell free objects apart from attached ones, such as held weapons, armor abilities and vehicle turrets."
author: "Sopitive"
source: "Discord, Detecting When An Object Is Either The Parent Or Child Of Another Object, 2024-08-22"
permission: "technique only"
---

# Check if an object is attached to something

Nothing in the API says whether an object is attached to another one. This finds out by trying to move it.

**Why it's useful**

Code that loops over every object also picks up held weapons, armor abilities, warthog turrets, scorpion cannons and similar parts. Moving or detaching those causes problems. For example, [Apply velocity](apply-velocity.md) detaches whatever it's used on, so a zone that pushes every object inside it would pull vehicles and players' equipment apart. Check first, and only push the free objects.

**How it works**

1. Mark the object's position with one helper, and put a second helper 100 units away from it.
2. Attach the object to the second helper, without detaching it first. If the object is already attached to something, this does nothing.
3. Measure how far the object is from where it started. If it moved, it was free. If it didn't, it's attached to something.
4. If it moved, put it back.

**Notes**

- The code below was written for this page and hasn't been tested in game.
- It tells you whether the object is attached to something else (a child). It doesn't tell you whether other things are attached to it.
- Sopitive found that weapons can behave differently when they're attached without detaching first, so test weapons separately.
- A free object is moved away and back within the same tick. Check that this doesn't disturb objects that are already moving.
- It spawns three helpers for each object tested. Test only the objects you need, and store the result instead of checking every tick.

## Code

```megalo
alias subject = allocate global.object -- the object to test
alias is_attached = allocate global.number -- result: 1 if attached, 0 if free
alias start_spot = allocate global.object
alias far_spot = allocate global.object
alias now_spot = allocate global.object
alias moved_by = allocate global.number

function check_attached()
   start_spot = subject.place_between_me_and(subject, sound_emitter_alarm_2, 0)
   far_spot = subject.place_between_me_and(subject, sound_emitter_alarm_2, 0)
   far_spot.attach_to(start_spot, 0, 0, 100, relative)
   subject.attach_to(far_spot, 0, 0, 0, relative)
   now_spot = subject.place_between_me_and(subject, sound_emitter_alarm_2, 0)
   moved_by = now_spot.get_distance_to(start_spot)
   is_attached = 1
   if moved_by > 0 then -- it was free, so put it back
      is_attached = 0
      subject.detach()
      subject.attach_to(start_spot, 0, 0, 0, relative)
      subject.detach()
   end
   now_spot.delete()
   far_spot.delete()
   start_spot.delete()
end
```
