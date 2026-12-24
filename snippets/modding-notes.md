---
title: "Conditions, object death, health and networking notes"
summary: "Behaviour the official docs don't spell out: 'or' binding tighter than 'and', killed_object being overwritten, explosions not syncing, health values, and hiding things per player."
author: "Cantaloupe0 and Rabid MagicMan"
source: "Discord, flyable pelican and phantom mod, and precise timing inv-vehicle script"
permission: "technique only"
---

# Conditions, object death, health and networking notes

Behaviour that these scripts rely on or work around, taken from their code and comments. These haven't been tested separately. "The mod" below means Cantaloupe0's flyable pelican and phantom mod.

**Combining `and` and `or`**

- `or` groups more tightly than `and`, which is the opposite of most languages. `a and b or c and d` means `a and (b or c) and d`. There are no brackets to change this.
- This makes type lists easy: `if current_object.team == team[6] and current_object.is_of_type(soccer_ball) or current_object.is_of_type(golf_ball) then` checks the team, and then either type.
- For `(a and b) or (c and d)`, see [If-statements](../docs/script/if.md).

**Object death**

- Calling `kill` inside `on object death` overwrites `killed_object`. Do everything that needs `killed_object` first, and kill other objects last.

**Explosions**

- A bomb that is spawned and killed in the same tick doesn't explode for clients. Start a timer on the bomb when you spawn it, and kill it from a normal trigger once the timer has moved. Rabid MagicMan's script does the same with an object number: it marks the bomb, then kills marked objects on the next tick.

**Keeping clients in step** (from EliteCuddlefish's Grapple Race, not the scripts above)

- Attached objects can look right for the host and turned slightly wrong for clients, who get a rounded copy of the rotation. If it has to line up, rebuild it every tick in `on local` from exact rotations: see [Aim line](aim-line.md).
- If normal triggers and `on local` both change a variable, such as a countdown, give it `local` network priority. Otherwise the host's value keeps replacing the one the client worked out.
- Don't move the same object from both the host and a client. Give each its own copy, and hide the host's copy on clients.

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
