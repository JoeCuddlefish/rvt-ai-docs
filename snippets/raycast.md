---
title: "Raycast: find what a player is aiming at"
summary: "Find the first wall, floor or ceiling in front of a player's weapon, using a test object that gets pushed out of solid geometry."
author: "Gamergotten"
source: "Discord, grapple gametype script"
permission: "technique only"
---

# Raycast: find what a player is aiming at

`get_crosshair_target()` only finds things that turn the reticle red or green. It can't find a point on a wall. This steps a marker forward from the weapon and tests for solid geometry at each step.

**How it works**

1. Place two markers at the player's weapon, and copy the weapon's full rotation. The weapon points where the player is aiming.
2. Move the first marker forward by attaching it to the second with an x offset, then detaching it. Bring the second one up to it, and repeat.
3. At each step, spawn a solid object such as a soccer ball. If the spot overlaps a wall, the game pushes the ball away. If the ball isn't where it was placed, the ray has hit something.

**Getting it right**

- Gamergotten's version takes 10 small steps of 0.3 Forge units, testing with a bomb. It then switches to steps of 0.8 Forge units, testing with a soccer ball. That's accurate up close and still reaches far away.
- It counts as a hit when the bomb moves more than 0.1 Forge units, or the soccer ball more than 0.3.
- To detect objects as well as the map, loop over every object at each step and check which are within about 1 Forge unit. This is much slower. Ignore the player, their weapon and your own markers.

**Notes**

- The code below was written for this page and hasn't been tested in game. It uses one step size, and only looks for solid geometry.
- Run it once when it's needed, such as when an ability is used, and not every tick. Each step spawns and deletes an object.
- `ray_steps` sets the range: 50 steps of 0.8 reaches 40 Forge units.
- The weapon must exist. `get_weapon` returns `no_object` for an unarmed player.

## Code

```megalo
alias ray = allocate global.object -- ends up at the hit point
alias ray_helper = allocate global.object
alias ray_probe = allocate global.object
alias ray_weapon = allocate global.object
alias ray_steps = allocate global.number
alias ray_hit = allocate global.number -- 1 if it hit something
alias ray_pushed = allocate global.number

function step_ray()
   if ray_steps > 0 and ray_hit == 0 then
      ray_steps -= 1
      ray.attach_to(ray_helper, 8, 0, 0, relative)
      ray.detach()
      ray_helper.attach_to(ray, 0, 0, 0, relative)
      ray_helper.detach()
      ray_probe = ray.place_at_me(soccer_ball, none, suppress_effect, 0, 0, 0, none)
      ray_pushed = ray_probe.get_distance_to(ray)
      ray_probe.delete()
      if ray_pushed > 3 then
         ray_hit = 1
      end
      step_ray()
   end
end

-- call inside a "for each player" loop
function cast_from_player()
   ray_hit = 0
   ray_weapon = current_player.get_weapon(primary)
   if ray_weapon != no_object then
      ray = ray_weapon.place_at_me(hill_marker, none, none, 5, 0, 0, none)
      ray.copy_rotation_from(ray_weapon, true)
      ray_helper = ray.place_at_me(hill_marker, none, none, 0, 0, 0, none)
      ray_helper.copy_rotation_from(ray, true)
      ray_steps = 50
      step_ray()
      ray_helper.delete()
   end
end
```
