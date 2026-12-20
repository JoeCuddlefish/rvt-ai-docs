---
title: "Apply velocity to an object"
summary: "Launch or push any object or player in a chosen direction. push_upward only works upwards."
author: "Sopitive"
source: "Discord, Apply Velocity thread, 2024-06-06 and 2024-12-11"
permission: "granted by author"
---

# Apply velocity to an object

The API can only push objects upwards, with [`push_upward`](../docs/script/api/object/actions/push_upward.md). This pushes an object in any direction, and repeating it makes the push stronger.

**Which version to use**

| | Quick version | Accurate version |
|---|---|---|
| Best for | A single launch | Pushing the same object again and again |
| Direction | Very slightly off, which is hard to notice in one use | Correct |
| Script cost | Lower | Higher (3 more actions) |

**Inputs**

- `moveObj`: the object to push. For a player, use their biped.
- `copyMe`: an object facing the direction to push. It shares a variable with `tempGlobalObj`.
- `recursive`: how many times to push. More pushes give more speed.

**How to use it**

1. Set `moveObj`, `tempGlobalObj` and `recursive`.
2. Call `ApplyVelocity()`.
3. Set `recursive` again before every call, because the function counts it down to 0.

**Adding speed or setting it**

- **To add to the object's current movement,** push the object directly. Sopitive's sabre map does this near its edges, pushing sabres towards the center, so the edge acts like an elastic barrier and other movement is kept.
- **To give it a fixed speed every tick,** spawn a temporary object, push that instead, then attach the real object to it and detach it, so it takes on that speed. The old movement is thrown away, so a flying player turns straight away instead of drifting.

**Why it works**

When an object is detached from another one, the game pushes it out through the nearest face. Attaching it 1 unit off-center makes the face you want the nearest one. This works with a sound emitter even though it has no visible geometry, which is an obscure bug first documented by Gamergotten and refined by Sopitive. Turrets can't be used as the pusher for players, because their hitbox doesn't cover the point where a biped attaches.

**Notes**

- The function detaches whatever it's used on. Before pushing every object in an area, [check whether each one is attached to something](detect-attached.md), or it will pull turrets off vehicles and equipment off players.
- The variable declarations at the top of each version were added for this page. The functions are Sopitive's.
- Use only one version in a script, because both have the same name.
- The [60 tps Forge tick engine](forge-tick-engine-60.md) uses a variation of the accurate version.

## Code

Quick version:

```megalo
alias tempGlobalObj = allocate global.object
alias moveObj = allocate global.object
alias pusher = allocate global.object
alias recursive = allocate global.number

function ApplyVelocity()
    alias copyMe = tempGlobalObj
    recursive -= 1
    if pusher == no_object then
        pusher = moveObj.place_at_me(sound_emitter_alarm_2, none, suppress_effect, 0, 0, 0, none)
    end
    pusher.copy_rotation_from(copyMe, true)
    pusher.attach_to(moveObj, -1, 0, 0, relative)
    pusher.detach()
    moveObj.attach_to(pusher, 1, 0, 0, relative)
    moveObj.detach()
    if recursive > 0 then
        ApplyVelocity()
    end
    pusher.delete()
end
```

Accurate version:

```megalo
alias tempGlobalObj = allocate global.object
alias moveObj = allocate global.object
alias pusher = allocate global.object
alias recursive = allocate global.number

function ApplyVelocity()
    alias copyMe = tempGlobalObj
    recursive -= 1
    if pusher == no_object then
        pusher = moveObj.place_at_me(sound_emitter_alarm_2, none, suppress_effect, 0, 0, 0, none)
    end
    pusher.copy_rotation_from(copyMe, true)
    pusher.attach_to(moveObj, 0, 0, 0, relative)
    pusher.detach()
    copyMe.attach_to(pusher, -1, 0, 0, relative)
    pusher.attach_to(copyMe, 0, 0, 0, relative)
    copyMe.detach()
    moveObj.attach_to(pusher, 1, 0, 0, relative)
    moveObj.detach()
    if recursive > 0 then
        ApplyVelocity()
    end
    pusher.delete()
end
```
