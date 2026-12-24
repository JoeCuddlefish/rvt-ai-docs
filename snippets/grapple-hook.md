---
title: "Grapple hook"
summary: "How to build a grapple that pulls players towards a point smoothly, including for players who aren't the host."
author: "Gamergotten"
source: "Discord, grapple gametype script and explanation"
permission: "technique only"
---

# Grapple hook

This explains how Gamergotten's grapple gametype works, for anyone building something similar. It has no code of its own, but the parts it's made from are on other pages.

## The parts

1. **Start:** check each tick whether the player's armor ability is in use, with `get_armor_ability()` and `is_in_use()`. A short timer stops one press from counting twice.
2. **Find the hook point:** use a [raycast](raycast.md) from the player's weapon. If it hits nothing within range, cancel.
3. **Aim:** keep a set of markers on the player that points at the hook. One turns left and right, and one attached to it tilts up and down.
4. **Pull:** every few ticks, place a shield wall against the player, facing along the line to the hook. Its collision shoves the player that way. Scale it to 1% so it isn't seen.
5. **Draw the rope:** give a marker a cylinder boundary with a radius of 0.1 Forge units and a height equal to the distance to the hook. Make the boundary visible and point it at the hook.
6. **Stop:** end when the ability is used again, when the player dies, or when they've been within 1.2 Forge units of the hook for about half a second.

To hook onto moving objects, store the object that was hit and move the hook to it every tick.

## Keeping it smooth for everyone

Player movement is decided on each player's own machine. If only the host moves the walls, other players feel the delay. So there are two walls for each player:

| | Moved by | Purpose |
|---|---|---|
| Client wall | Clients, in `on local` | The real pull, with no delay |
| Host wall | The host, in normal triggers | Fallback, and what the host sees |

- They must be separate objects. If the host and a client move the same object to different places, it behaves unpredictably.
- 16 players need at least 32 walls on the map. The walls can be garbage collected, so add spares and pick a new one whenever a player's wall disappears.
- If a timer decides when the walls move, its variable needs `local` network priority. Both the host and the clients count it down, and at any other priority the host keeps overwriting the clients' copies. One version of this grapple lost that line, and in a simulator its client walls then moved twice as often as they should.
- `on local` code can move every player's client wall. It only needs to know that it isn't running on the host, so finding the [local player](find-local-player.md) isn't needed.

## Simple pitch rotation

`face_toward` only turns left and right. Gamergotten's way around it is to place three flat blocks in Forge, already rotated to match the yaw, pitch and roll axes. The script copies a rotation from one of them, then uses `face_toward` on the copy. [Face exactly towards](face-exactly-towards.md) does it without placing anything in Forge.

## Showing where it will hit

To give players a sight, reuse the rope. While the grapple isn't out, lay it along the gun and make it as long as the grapple can reach. The raycast starts from the same gun with the same rotation, so the hook lands on the line. Don't attach a separate sight to the gun and leave it there: that looks right for the host and crooked for clients. [Aim line](aim-line.md) has code for this.

## Ideas for improving it

These are Gamergotten's suggestions and haven't been tried:

- **Start straight away for clients:** run the raycast in `on local` too, so the grapple fires without waiting for the host.
- **Then use the host's hook point:** switch to it once it arrives. Otherwise the host and client could pull the player towards different places.

**Notes**

- This is for custom games. `on local` doesn't run in Forge: see [Running scripts in Forge](forge-scripting.md).
- To move objects rather than players, [Apply velocity](apply-velocity.md) is simpler.
