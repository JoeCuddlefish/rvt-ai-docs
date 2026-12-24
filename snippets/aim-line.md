---
title: "Aim line that stays exact on clients"
summary: "Draw a visible line out of a player's gun, such as a laser sight, that only they can see. Shows how to keep attached objects lined up for players who aren't the host."
author: "EliteCuddlefish, with rotation blocks by Gamergotten"
source: "Grapple Race v0.5 (aim sight)"
permission: "own work"
---

# Aim line that stays exact on clients

Attaching a long, thin boundary to a player's gun looks perfect for the host and crooked for everyone else. Clients only get a late, rounded-off copy of an attached object's rotation, and on a long line a few degrees is a big miss. Here each machine draws the line itself, every tick, so nothing has to be sent. The same approach works for anything attached that has to line up on clients: ropes, beams, scopes.

**How it works**

1. The line is a cylinder boundary on an invisible marker (`line`). A cylinder grows along its marker's up axis, so the marker has to lie on its back for the line to point forward.
2. Two blocks placed in Forge hold exact rotations: one flat, one with its nose up. Copying them each tick starts the line from a clean rotation, so rounding never builds up.
3. A second marker (`mount`) turns the line. With `mount` flat and `line` nose up, the line points straight ahead of `mount`. When `mount` then copies the gun's rotation, the attached line comes along.
4. The host and the clients must not move the same objects, so each player gets two lines. The host can't tell which player is its own, so it draws one for everybody that only that player can see. Clients hide that one and draw their own.

**How to use it**

1. Place two small blocks in Forge with the label `aim_ref`: spawn sequence 0 flat at yaw 0, and spawn sequence 1 with its nose pointing straight up. Out of sight is fine.
2. Paste the script from [Local player execution](find-local-player.md), which provides `host` and `client`, and put the contents of the `on local` below inside its `on local` trigger. A script can only have one.
3. Set `line_length`. 10 is 1 Forge unit.

**Notes**

- This is a shorter version of the sight in a grapple gametype. It was compile-checked and tested in a simulator, but hasn't been tested in game.
- The "late, rounded-off copy" is based on a comment in Rabid MagicMan's [scale script](scale-330x.md) and on what this looked like in game. Nobody has measured how much is lost.
- The line belongs to the player and not the gun, so holstered and dropped guns don't keep one.
- A shot fired by the host uses the host's view of the gun. While a client is moving or turning fast, it can land slightly off the line.
- The line goes through walls. To stop it where it hits something, use a [raycast](raycast.md), but not every tick.

## Code

```megalo
alias line_length = 200 -- 10 = 1 Forge unit
alias line_radius = 1

alias ref_flat = allocate global.object
declare ref_flat with network priority high -- clients need the blocks too
alias ref_nose_up = allocate global.object
declare ref_nose_up with network priority high

alias host_mount = allocate player.object   -- moved by the host
declare player.host_mount with network priority high
alias client_mount = allocate player.object -- moved by clients
declare player.client_mount with network priority high
alias line = allocate object.object         -- on a mount: the marker with the visible boundary
declare object.line with network priority high

alias mount = allocate global.object        -- the mount draw_line() works on
declare mount with network priority local
alias held_gun = allocate global.object
declare held_gun with network priority local

function draw_line()
   held_gun = current_player.get_weapon(primary)
   if held_gun == no_object then
      mount.line.set_shape(cylinder, 0, 0, 0)
   end
   if held_gun != no_object then
      mount.attach_to(held_gun, 0, 0, 0, relative)
      mount.detach()
      -- take it apart, and start again from exact rotations
      mount.line.detach()
      mount.copy_rotation_from(ref_flat, true)
      mount.line.copy_rotation_from(ref_nose_up, true)
      mount.line.attach_to(mount, 0, 0, 0, relative)
      mount.copy_rotation_from(held_gun, true) -- the line turns with it
      mount.line.set_shape(cylinder, line_radius, 0, line_length)
   end
end

function make_mount()
   mount = current_player.biped.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
   mount.line = current_player.biped.place_at_me(hill_marker, none, never_garbage_collect, 0, 0, 0, none)
   mount.line.set_shape_visibility(no_one)
   mount.line.set_shape_visibility(mod_player, current_player, 1)
end

for each object with label "aim_ref" do
   if current_object.spawn_sequence == 0 then
      ref_flat = current_object
   end
   if current_object.spawn_sequence == 1 then
      ref_nose_up = current_object
   end
end

for each player do
   if current_player.biped != no_object then
      if current_player.host_mount == no_object then
         make_mount()
         current_player.host_mount = mount
      end
      if current_player.client_mount == no_object then
         make_mount()
         current_player.client_mount = mount
      end
   end
   mount = current_player.host_mount
   draw_line()
end

on local: do
   -- The code that finds client goes here (see Local player execution)

   if host == 0 then
      for each player do
         mount = current_player.host_mount -- the host's late version
         mount.line.set_shape_visibility(no_one)
         if current_player == client then
            mount = current_player.client_mount
            draw_line()
         end
      end
   end
end
```
