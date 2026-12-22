---
title: "Local player execution (find the client)"
summary: "Run code differently on each player's machine, by finding out inside 'on local' which player owns that machine."
author: "EliteCuddlefish and Sopitive"
source: "Discord, Local Player Execution thread, 2024-01-16"
permission: "own work"
---

# Local player execution (find the client)

`on local` code runs separately on every machine, but nothing in the API says whose machine it is. This script works it out and stores that player in `client`. After that, you can change what a single player sees or collides with.

**What it's useful for**

- Widgets or objects that look different for each player.
- Spawning an object on one machine only. For example, a block under one player for a few ticks lets them double jump without getting in anyone else's way. This works because the host accepts each client's own player position.

**How it works**

- Normal triggers run only on the host. `host` has `local` network priority, so setting it to 1 in a normal trigger changes it on the host and leaves it at 0 on every client.
- `get_crosshair_target()` isn't networked. On a client, it only gives a result for the player who owns that machine.
- To give it something to see, the script places a monitor in front of each player. The player whose call returns an object is the client.

**How to use it**

1. Create a Forge label called `target`, and don't use it for anything else. On clients, the script deletes every object with that label each tick.
2. Paste the script near the top of the gametype.
3. Put your own code inside the same `on local` trigger, after the part that finds the client, because a script can only have one. Compare players with `client`:

```megalo
on local: do
   -- (the code that finds client)
   for each player do
      if current_player == client then
         -- runs only for the player who owns this machine
      end
   end
end
```

**Notes**

- This is for custom games. `on local` doesn't run in Forge: see [Running scripts in Forge](forge-scripting.md).
- `client` is `no_player` until it has been found, and it is never set on the host. On a dedicated server, as in MCC's custom game browser, no player is the host, so this doesn't matter. In a game hosted by a player, that player has no `client`.
- The player must be holding a weapon, because `get_crosshair_target()` doesn't work without one. If players can spawn unarmed, give them a weapon until `client` is found.
- The monitor is placed relative to the weapon, not the biped, so it is more likely to be where the player is aiming.
- Some local effects, such as shadow objects, may need a short global timer so they start just after players spawn.
- `on local` code without a `client` check does the same thing on every machine, so the result looks the same to everyone.
- The official page for [`get_crosshair_target`](../docs/script/api/player/actions/get_crosshair_target.md) says it only appears to work on host. This script relies on it working on clients, and has been used that way since 2024.

**Credits**

The original method was devised by Gamergotten, with later versions by Rabid MagicMan and Sofasleeper5. This version is faster and less noticeable, because it uses a monitor instead of a spartan. Explanations are from Weesee, Sofasleeper5 and EliteCuddlefish in the same thread.

## Code

```megalo
alias host = allocate global.number
declare host with network priority local 
alias client = allocate global.player
declare client with network priority local


do
    host = 1
end

on local: do
    if host == 0 then
        for each object with label "target" do
            current_object.delete()
        end 
        for each player do
            if client == no_player  then
                current_player.biped.detach()
                alias weapon = allocate temporary object
                weapon = current_player.try_get_weapon(primary)
                alias target = allocate temporary object
                target = weapon.place_at_me(monitor, "target", suppress_effect, 3, 1, 1, none)
                target.attach_to(weapon, 3, 1, 1, relative)
                target.detach()
                alias get = allocate temporary object
                get = current_player.get_crosshair_target()
                if get != no_object then
                   client = current_player
                end
            end
        end
    end
end
```
