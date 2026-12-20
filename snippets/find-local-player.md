---
title: "Detect the host and find the local player"
summary: "Work out, inside 'on local', whether this machine is the host and which player is sitting at it."
author: "Cantaloupe0"
source: "Discord, flyable pelican and phantom mod v15 and v20"
permission: "technique only"
---

# Detect the host and find the local player

`on local` code runs separately on every machine, but nothing in the API says which machine that is. `local_player` doesn't help, because it only works in widgets and waypoints. Knowing the answer lets you change what one player sees, such as hiding a turret only from its gunner.

**Detecting the host**

Normal triggers run only on the host. Set a variable with `local` network priority in a normal trigger and it changes on the host alone, so every client still sees the starting value.

**Finding the player on a client**

On a client, `get_crosshair_target` appears to give a result only for the player at that machine. To make sure there is something to aim at, put a probe biped in front of every player, then check who is aiming at one on the next tick.

**Notes**

- The code below was written for this page and hasn't been tested in game. Cantaloupe0's mod uses the same method.
- The official page for [`get_crosshair_target`](../docs/script/api/player/actions/get_crosshair_target.md) says it only appears to work on host. This mod relies on it working on clients.
- Keep the normal trigger above the `on local` block, so the host is marked before its local code runs.
- Probing only happens while `probe_time` runs, for about a second after a player first spawns. If the player isn't found in that time, `me` stays `no_player`, so always check for that.
- `me` is never set on the host, because the search is for clients only.

## Code

```megalo
alias on_host = allocate global.number
declare on_host with network priority local = 0
alias me = allocate global.player -- the player at this machine, clients only
declare me with network priority local
alias probe = allocate player.object
declare player.probe with network priority local
alias probe_time = allocate player.timer
declare player.probe_time = 1

-- normal triggers only run on the host
do
   on_host = 1
end

for each player do
   if current_player.biped != no_object then
      current_player.probe_time.set_rate(-100%)
   end
end

on local: do
   if on_host == 0 and me == no_player then
      -- check the probes placed last tick
      for each player do
         alias aimed_at = allocate temporary object
         aimed_at = current_player.get_crosshair_target()
         if aimed_at != no_object then
            me = current_player
         end
      end
      -- remove them, and place new ones if we still don't know
      for each player do
         current_player.probe.delete()
         if me == no_player and current_player.biped != no_object and not current_player.probe_time.is_zero() then
            current_player.probe = current_player.biped.place_at_me(spartan, none, suppress_effect, 0, 0, 0, none)
            current_player.probe.remove_weapon(primary, true)
            current_player.probe.set_invincibility(1)
            current_player.probe.attach_to(current_player.biped, 3, 0, 0, relative)
            current_player.probe.detach()
         end
      end
   end
end
```
