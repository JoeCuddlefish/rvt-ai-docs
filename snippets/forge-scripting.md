---
title: "Running scripts in Forge: limits and tick engines"
summary: "Which events, widgets and variables work in Forge, why tick engines exist, and how they came to work on every map."
author: "EliteCuddlefish and Weesee"
source: "Discord, Ultimate Forge Tick Engine thread, 2026-01-28 and 2026-02-12"
permission: "technique only"
---

# Running scripts in Forge: limits and tick engines

Scripts behave differently in Forge than in custom games. Check this page before writing a script meant to run in Forge.

## What works in Forge

| Feature | In Forge |
|---|---|
| `on init` | Works |
| `on object death` | Works |
| `on local init` | Works, for the first tick of the round |
| `on local` | Doesn't run |
| Normal triggers (code outside any event) | Don't run |
| HUD widgets | Don't work |
| Waypoints and `game.show_message_to` | Work, so use these to show information |

Network priority rarely matters in Forge, because `on local` doesn't run and most people forge alone. It still matters for values shown to other players in waypoints.

## Tick engines

To run code continuously, a script kills an object over and over. Each death runs `on object death`, which does the work and sets up the next death. This is called a tick engine. Two are ready to use:

- [60 tps](forge-tick-engine-60.md): the best choice for most scripts.
- [12-30 tps](forge-tick-engine.md): simpler, and uses fewer variables.

**Why 60 tps matters**

Custom games run scripts 60 times per second. At 30, invincibility is inconsistent, traits don't always apply properly, and code often needs changes when moved between Forge and custom games. At 60, the same code behaves the same way in both.

## How they developed

1. The first engines, by TrustySnooze and Weesee, kept spawning monitors and fusion coils.
2. Landmines and kill balls were added, because different maps allow different objects.
3. Some engines could start by themselves on certain maps. The skybox is always the first object in a `for each object` loop, so the engine was placed relative to it. But the skybox is in a different place on each map, so an engine that worked on one map could be stuck inside a wall on another.
4. Sopitive reached 60 tps by slamming two bipeds together with the `ApplyVelocity()` script.
5. EliteCuddlefish made it start by itself on every multiplayer map. Every map was imported into Blender using the Foundry tool, with RoyxZea's help, and their collision was overlaid. That showed two positions, (-55, 0, 55) and (-150, 0, 150), where at least one is clear on every map.

Rabid MagicMan is also credited for earlier work.
