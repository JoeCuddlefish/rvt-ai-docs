---
title: "Team-specific soft kill zones in FFA"
summary: "Soft kill boundaries that only affect one team, in gametypes where the script assigns teams and the normal setting doesn't work."
author: "Rabid MagicMan and Sofasleeper5"
source: "Discord, Team Specific Soft Kills in FFA thread, 2024-01-13 and 2024-01-17"
permission: "technique only"
---

# Team-specific soft kill zones in FFA

A soft kill boundary placed in Forge can be limited to one team, but that doesn't work in free-for-all gametypes, including ones where the script assigns teams itself. This recreates the effect.

**How it works**

1. Place an ordinary object with a shape in Forge, instead of a soft kill boundary. Its team is the team it should affect.
2. When a player on that team is inside the shape, attach a tiny soft kill boundary to them. It's small enough to affect only that player.
3. When they leave every zone, delete it.

**Getting it right**

- The attached boundary must be on the neutral team, or it does nothing.
- A sphere with a radius of 0.3 Forge units, attached 0.4 above the player's origin, works well.
- With more than one zone, check them all before deleting anything. Otherwise being outside one zone removes the boundary while the player is still inside another.

**Notes**

- The code below was written for this page and hasn't been tested in game. It only creates or deletes the boundary when something changes, rather than replacing it every tick, so the countdown shouldn't keep restarting.
- It needs a Forge label called `team_kill_zone`.

## Code

```megalo
alias my_kill_zone = allocate player.object
alias in_zone = allocate global.number
alias new_zone = allocate global.object

for each player do
   in_zone = 0
   if current_player.biped != no_object then
      for each object with label "team_kill_zone" do
         if current_object.team == current_player.team and current_object.shape_contains(current_player.biped) then
            in_zone = 1
         end
      end
   end
   if in_zone == 0 then
      current_player.my_kill_zone.delete()
   end
   if in_zone == 1 and current_player.my_kill_zone == no_object then
      new_zone = current_player.biped.place_between_me_and(current_player.biped, soft_kill_boundary, 0)
      new_zone.team = neutral_team
      new_zone.set_shape(sphere, 3)
      new_zone.attach_to(current_player.biped, 0, 0, 4, relative)
      current_player.my_kill_zone = new_zone
   end
end
```
