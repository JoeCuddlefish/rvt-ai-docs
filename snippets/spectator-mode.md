---
title: "Spectator mode: switch to a monitor and back"
summary: "Let a player fly around as a monitor while their spartan waits where they left it, then put them back. Includes look-down and look-up shortcuts."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.2"
permission: "own work"
---

# Spectator mode: switch to a monitor and back

`set_biped` can give a player a different body. Parkour Infinite uses it to let players fly around the map as a monitor to scout the course, then return to their spartan exactly where they left it.

**How it works**

- **Entering:** a monitor is placed above the player, its weapon removed, and the player is moved into it with `set_biped`. Their spartan is kept in `spartan` and attached to a hill marker, which freezes it in place: attached objects don't fall or get pushed.
- **Leaving:** the monitor is deleted, the player gets their spartan back with `set_biped`, and the spartan is detached so it can move again.

**How to use it**

The example uses armor abilities as the buttons: drop shield to enter, and active camo to leave. A monitor can pick up an armor ability, so the camo is placed on top of it.

**Shortcuts by looking up or down**

A monitor's body tilts with its aim, so `get_orientation()` tells you whether the player is looking straight up or down. In Parkour Infinite, leaving within a second of entering triggers a shortcut:

| Looking | `get_orientation()` | Shortcut |
|---|---|---|
| Straight down | 3 (`nose_down`) | Teleport to the current checkpoint |
| Straight up | 4 (`nose_up`) | Reset to the Start Zone, losing progress |

The one-second limit stops this happening by accident. See [the orientation values](../docs/script/api/ns_enums/orientation.md).

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- Make players invincible, or someone could destroy the spartan left behind.
- Parkour Infinite also sends spectators back to their spartan if they fly into another player, or into a zone where spectating isn't allowed. Otherwise a monitor could block or push other players.
- For one-life modes, where nobody returns to their spartan, see [One-life spectators](hidden-spectators.md). It also hides monitors from the players still in.
- If players are timed, pause their timer while they spectate (`set_rate(0%)`). Parkour Infinite does this so scouting doesn't count against a run.
- The orientation checks use plain numbers (3 and 4). The enum names may also work there.

## Code

```megalo
alias spartan = allocate player.object     -- the player's spartan while they're a monitor
alias anchor = allocate player.object      -- marker the spartan is frozen to
alias entered_at = player.timer[0]         -- counts down 1 second after entering
declare player.timer[0] = 1

function enter_spectator()
   alias monitor_body = allocate temporary object
   current_player.spartan = current_player.biped
   current_player.entered_at.reset()
   current_player.entered_at.set_rate(-100%)
   current_player.anchor = current_player.biped.place_at_me(hill_marker, none, none, 0, 0, 0, none)
   current_player.anchor.attach_to(current_player.spartan, 0, 0, 0, relative) -- place_at_me isn't always exact
   current_player.anchor.detach()
   current_player.spartan.attach_to(current_player.anchor, 0, 0, 0, relative) -- freeze it where it stands
   monitor_body = current_player.biped.place_at_me(monitor, none, none, 0, 0, 5, none)
   monitor_body.remove_weapon(primary, true)
   current_player.set_biped(monitor_body)
   current_player.biped.place_at_me(active_camo_aa, none, none, 0, 0, 0, none) -- picked up as the "leave" button
end

function leave_spectator()
   alias orientation = allocate temporary number
   orientation = current_player.biped.get_orientation()
   current_player.biped.delete() -- the monitor
   current_player.set_biped(current_player.spartan)
   current_player.spartan.detach()
   current_player.anchor.delete()
   if not current_player.entered_at.is_zero() then -- left within a second
      if orientation == 3 then
         -- looked straight down: teleport to the current checkpoint here
      end
      if orientation == 4 then
         -- looked straight up: reset to the start here
      end
   end
end

for each player do
   alias ability = allocate temporary object
   ability = current_player.try_get_armor_ability()
   if ability.is_in_use() then
      if ability.is_of_type(drop_shield) and not current_player.biped.is_of_type(monitor) then
         ability.delete()
         enter_spectator()
      end
      if ability.is_of_type(active_camo_aa) and current_player.biped.is_of_type(monitor) then
         ability.delete()
         leave_spectator()
      end
   end
end
```
