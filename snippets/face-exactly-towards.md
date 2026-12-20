---
title: "Face exactly towards"
summary: "Rotate an object to point straight at another one, including up and down. face_toward only turns left and right."
author: "Sopitive"
source: "Discord, Cheaper Face Exactly Towards thread, 2025-01-05"
permission: "technique only"
---

# Face exactly towards

The built-in [`face_toward`](../docs/script/api/object/actions/face_toward.md) only changes yaw. This also sets pitch, so one object can point straight at another at any height.

**How it works**

1. `a.place_between_me_and(b, ...)` creates an object whose **top** points exactly at `b`. Place one between the two objects.
2. To turn that top into a front, attach a second helper behind the first one, at a negative x offset.
3. Place a third helper between the second and the first. Its top points at the first helper, which leaves its front or back pointing exactly at the target.
4. Call `face_toward` on the third helper, so it's always the front and never the back.
5. Copy its full rotation to your object.

**Shortcuts and side effects**

- If you only need something offset towards the target, stop after step 1 and use the helper's z axis. [Offset attach](offset-attach.md) does this.
- Without step 4, the result flips 180 degrees depending on which side of the target the object is on. Sopitive suggests this as a way to tell which side of a map an object is on.

**Notes**

- The code below was written for this page and hasn't been tested in game.
- It uses five global objects. They are only needed during the call, so you can reuse them elsewhere.

## Code

```megalo
alias turner = allocate global.object -- the object to rotate
alias target = allocate global.object -- what it should point at
alias helper1 = allocate global.object
alias helper2 = allocate global.object
alias helper3 = allocate global.object

function point_at_target()
   helper1 = turner.place_between_me_and(target, sound_emitter_alarm_2, 0) -- top points at target
   helper2 = helper1.place_between_me_and(helper1, sound_emitter_alarm_2, 0)
   helper2.attach_to(helper1, -50, 0, 0, relative)
   helper3 = helper2.place_between_me_and(helper1, sound_emitter_alarm_2, 0) -- front or back points at target
   helper3.face_toward(target, 0, 0, 0) -- make sure it's the front
   turner.copy_rotation_from(helper3, true)
   helper3.delete()
   helper2.delete()
   helper1.delete()
end
```
