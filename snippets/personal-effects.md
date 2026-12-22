---
title: "Screen effects and lights for one player"
summary: "Show an FX filter or coloured light only to players standing in a zone, by creating the object on their own machine."
author: "EliteCuddlefish"
source: "Parkour Infinite, CGB script v1.0.3 (FX/Lights)"
permission: "own work"
---

# Screen effects and lights for one player

Forge's FX objects change the screen for everyone on the map. An object created in `on local` only exists on that machine, so if it's created only when that machine's player is in a zone, nobody else sees the effect. Use it to give each area of a map its own mood, or to warn a single player of danger.

**How it works**

1. When your player enters a zone, your machine creates the effect and attaches it to you, so lights move with you.
2. When you leave, die or enter another zone, it's deleted.

**How to use it**

1. Create a Forge label called `fx_zone`, and give it to objects with a shape.
2. Set each zone's spawn sequence to the number of an effect in `create_effect()`.
3. Paste the script from [Local player execution](find-local-player.md), which provides `client`, and put the last part of the code below inside its `on local` trigger. A script can only have one.

**Effects you can use**

- Filters: `fx_colorblind`, `fx_gloomy`, `fx_juicy`, `fx_nova`, `fx_olde_timey`, `fx_pen_and_ink`, `fx_purple`, `fx_orange`, `fx_green`
- Lights: `light_red`, `light_blue`, `light_orange`, `light_green`, `light_purple`, `light_yellow`, `light_white`

**Notes**

- Adapted from Parkour Infinite, where this is in use. This cleaned-up version was compile-checked and compared with the original in a simulator, but hasn't been tested in game.
- `client` is never set on the host. On a dedicated server, as in MCC's custom game browser, no player is the host. In a game hosted by a player, that player sees no effects.
- The effect is shrunk to 1% so its model doesn't get in the way. This is done before attaching it, because `set_scale` can fail on an object that was created and attached in the same tick.
- Zones that overlap show several effects at once.
- For effects that everyone sees, and for combining them gradually, see [Day and night cycle](day-night-cycle.md).

## Code

```megalo
alias effect = allocate object.object -- on a zone: the effect this machine is showing for it
declare object.effect with network priority local

function create_effect()
   if current_object.spawn_sequence == 1 then
      current_object.effect = current_object.place_at_me(fx_gloomy, none, never_garbage_collect, 0, 0, 0, none)
   end
   if current_object.spawn_sequence == 2 then
      current_object.effect = current_object.place_at_me(fx_olde_timey, none, never_garbage_collect, 0, 0, 0, none)
   end
   if current_object.spawn_sequence == 3 then
      current_object.effect = current_object.place_at_me(light_red, none, never_garbage_collect, 0, 0, 0, none)
   end
end

on local: do
   -- The code that finds client goes here (see Local player execution)

   if client != no_player then
      for each object with label "fx_zone" do
         if not current_object.shape_contains(client.biped) then
            current_object.effect.delete()
         end
         if current_object.shape_contains(client.biped) and current_object.effect == no_object then
            create_effect()
            current_object.effect.set_scale(1)
            current_object.effect.attach_to(client.biped, 0, 0, 0, relative)
         end
      end
   end
end
```
