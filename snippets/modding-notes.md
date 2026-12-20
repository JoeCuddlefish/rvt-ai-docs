---
title: "Object death, health and networking notes"
summary: "Behaviour the official docs don't mention: killed_object being overwritten, explosions not syncing, health values, and hiding things per player."
author: "Cantaloupe0"
source: "Discord, flyable pelican and phantom mod v15 and v20"
permission: "technique only"
---

# Object death, health and networking notes

Behaviour that Cantaloupe0's mod works around, taken from its code and comments. These haven't been tested separately.

**Object death**

- Calling `kill` inside `on object death` overwrites `killed_object`. Do everything that needs `killed_object` first, and kill other objects last.

**Explosions**

- A bomb that is spawned and killed in the same tick doesn't explode for clients. Start a timer on the bomb when you spawn it, and kill it from a normal trigger once the timer has moved.

**Health values**

- The mod treats a `health` of 0 as dead.
- It treats 1 as "this object has no health", and uses that to tell map markers from vehicles that share a label.
- Phantoms show broken damage states at low health. The mod sets `max_health` to 6000 and `health` to 100, then kills the phantom at 63 or below. Its author says the phantom takes the same damage to destroy as before.
- Pelicans are killed when their health reaches 1. Their nose gun is made invincible to avoid the same kind of broken state.

**Hiding things for each player**

- `on local` doesn't run in Forge, so this only works in custom games. See [Running scripts in Forge](forge-scripting.md).
- The mod calls `set_hidden` and `set_scale` from `on local`, so each machine decides what it shows. The official page for [`set_hidden`](../docs/script/api/object/actions/set_hidden.md) says it only works on host as of July 2023, so test this before relying on it.
- To hide the nose gun only from its gunner, the mod sets the turret's scale to 1 on that player's machine and 100 everywhere else. See [Local player execution](find-local-player.md).

**Labels**

- `for each object with label 1 do` refers to a label by its position in the gametype's label list. The number changes between gametypes, so check it when copying code.
