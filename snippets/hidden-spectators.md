---
title: "One-life spectators nobody can see or bump into"
summary: "Put eliminated players and late joiners in a monitor they can fly around in, and use on local to hide those monitors from everyone still playing, so spectators can't get in the way."
author: "EliteCuddlefish"
source: "Modded Musical Chairs"
permission: "own work"
---

# One-life spectators nobody can see or bump into

In modes where players have one life, eliminated players need something to do until the round ends. Modded Musical Chairs turns them into monitors that can fly around and watch. On its own, that causes a new problem: monitors are solid and visible, so they can block, push and distract the players who are still in. This script hides the monitors, but only on the machines of players who are still playing.

**How it works**

1. **Who's playing:** everyone present before `join_timer` runs out gets `is_playing = 1`. Dying sets it to 0. Late joiners never get it, so they spectate too.
2. **Becoming a monitor:** when a player with `is_playing` at 0 has a spartan or elite body, the host replaces it with an unarmed, invincible monitor using `set_biped`.
3. **Hiding the monitors:** attaching an object to a `hill_marker` makes it disappear and removes its collision. Each living player's machine does this to every monitor, inside `on local`.

Step 3 is what makes it work. `on local` runs separately on each machine, and the marker is stored in a variable with `local` network priority, so the attachment is never sent to anyone else. The spectator's own machine doesn't attach anything, so they keep flying normally, and the host accepts each client's own position.

| Your machine, if you are | Other players' monitors |
|---|---|
| Still playing | Hidden, no collision |
| Spectating | Visible, flying normally |

**How to use it**

1. Create a Forge label called `target`, used only by the script that finds the local player.
2. Paste the code below. It includes the script from [Local player execution](find-local-player.md), so leave that part out if you already have it. A script can only have one `on local` trigger, so if yours has one, put the code inside it.
3. Use `is_playing` in the rest of your mode, for example to count who's left or to give points only to survivors.

**Notes**

- Adapted from Modded Musical Chairs, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- **In a game hosted by a player, that player still sees the monitors and can bump into them.** `client` is never set on the host, so the hiding code doesn't run there. On a dedicated server, as in MCC's custom game browser, no player is the host, so it works for everyone. Don't work around this by attaching monitors on the host: the host's version of the game is the real one, so that would affect the spectators themselves.
- `is_playing` has `high` network priority so that clients can use it too, for example to show different HUD text to spectators.
- The monitors are detached and attached again every tick, so a monitor that has just spawned is hidden too.
- In the original, the detach only runs while you're alive. Here it always runs, so other spectators should reappear once you're eliminated.
- Zones and other checks on the host can still detect a monitor. Skip them with `not current_player.biped.is_of_type(monitor)`.
- To let players leave spectator mode and get their spartan back, see [Spectator mode](spectator-mode.md).

## Code

```megalo
alias join_timer = allocate global.timer   -- players who join after this runs out only spectate
declare join_timer = 11

alias is_playing = allocate player.number  -- 1 = still in, 0 = spectating as a monitor
declare player.is_playing with network priority high

alias hide_marker = allocate player.object -- each machine makes its own, to hide that player's monitor
declare player.hide_marker with network priority local

alias host = allocate global.number        -- 1 on the host, 0 on every client
declare host with network priority local
alias client = allocate global.player      -- the player who owns this machine
declare client with network priority local

do
   host = 1
   join_timer.set_rate(-100%)
end

-- One life: anyone who dies is out
for each player do
   if not join_timer.is_zero() then
      current_player.is_playing = 1
   end
   if current_player.killer_type_is(guardians | suicide | kill | betrayal | quit) then
      current_player.is_playing = 0
   end
end

-- Host: put players who are out in a monitor
for each player do
   if current_player.is_playing == 0 then
      if current_player.biped.is_of_type(spartan) or current_player.biped.is_of_type(elite) then
         alias new_body = allocate temporary object
         new_body = current_player.biped.place_at_me(monitor, none, none, 0, 0, 0, none)
         current_player.biped.delete()
         current_player.set_biped(new_body)
         current_player.biped.remove_weapon(primary, true)
         current_player.biped.remove_weapon(secondary, true)
         current_player.biped.set_invincibility(1)
      end
   end
end

on local: do
   -- Find out which player owns this machine
   if host == 0 then
      for each object with label "target" do
         current_object.delete()
      end
      for each player do
         if client == no_player then
            alias weapon = allocate temporary object
            alias target = allocate temporary object
            alias seen = allocate temporary object
            current_player.biped.detach()
            weapon = current_player.try_get_weapon(primary)
            target = weapon.place_at_me(monitor, "target", suppress_effect, 3, 1, 1, none)
            target.attach_to(weapon, 3, 1, 1, relative)
            target.detach()
            seen = current_player.get_crosshair_target()
            if seen != no_object then
               client = current_player
            end
         end
      end
   end

   -- Hide other players' monitors while this player is still playing
   if client != no_player then
      for each player do
         if current_player != client and current_player.biped.is_of_type(monitor) then
            current_player.biped.detach()
            if client.biped.is_of_type(spartan) or client.biped.is_of_type(elite) then
               if current_player.hide_marker == no_object then
                  current_player.hide_marker = current_player.biped.place_at_me(hill_marker, none, none, 0, 0, 0, none)
               end
               current_player.biped.attach_to(current_player.hide_marker, 0, 0, 0, relative)
            end
         end
      end
   end
end
```
