# Community snippets

Reusable Megalo code and techniques from the community, not part of the official documentation. Each page explains what it does, what it needs and its known limits.

- [Aim line that stays exact on clients](aim-line.md): Draw a visible line out of a player's gun, such as a laser sight, that only they can see. Shows how to keep attached objects lined up for players who aren't the host. By EliteCuddlefish, with rotation blocks by Gamergotten.
- [Apply velocity to an object](apply-velocity.md): Launch or push any object or player in a chosen direction. push_upward only works upwards. By Sopitive.
- [Track objects collected in any order](collected-bits.md): Remember which of up to 31 checkpoints, skulls or other objects each player has reached, in one number. Count them, and find the next one after a given number. By EliteCuddlefish.
- [Coordinate getter and setter combined](coord-get-set-combined.md): Read an object's coordinates and place another object relative to them, sharing one set of reference points. By EliteCuddlefish.
- [Coordinate getter](coord-getter.md): Read the x, y, z map position of any object. Megalo has no built-in way to do this. By EliteCuddlefish.
- [Coordinate setter](coord-setter.md): Move any object to exact x, y, z map coordinates held in variables. By EliteCuddlefish.
- [Day and night cycle](day-night-cycle.md): Show a clock on screen and make the map darken at night, using a timer, a huge shadow and screen effect objects. Technique from sierra s238.
- [Check if an object is attached to something](detect-attached.md): Tell free objects apart from attached ones, such as held weapons, armor abilities and vehicle turrets. Technique from Sopitive.
- [Digital number display](digital-numbers.md): Build a seven-segment digit out of Forge blocks that shows each team's score on the map. By EliteCuddlefish.
- [Face exactly towards](face-exactly-towards.md): Rotate an object to point straight at another one, including up and down. face_toward only turns left and right. Technique from Sopitive.
- [Local player execution (find the client)](find-local-player.md): Run code differently on each player's machine, by finding out inside 'on local' which player owns that machine. By EliteCuddlefish and Sopitive.
- [Running scripts in Forge: limits and tick engines](forge-scripting.md): Which events, widgets and variables work in Forge, why tick engines exist, and how they came to work on every map. Technique from EliteCuddlefish and Weesee.
- [Forge tick engine (60 tps)](forge-tick-engine-60.md): Run code 60 times per second in Forge on every map, by ramming two elites into each other at high speed. By EliteCuddlefish, with velocity script by Sopitive.
- [Forge tick engine (12-30 tps)](forge-tick-engine.md): Run code continuously in Forge, where normally only 'on init' and 'on object death' triggers run. By EliteCuddlefish.
- [Give players an armor ability](give-armor-ability.md): Give or switch a player's armor ability from script, by placing one on them for the game to pick up, and clean up the ones left lying around. By EliteCuddlefish.
- [Grapple hook](grapple-hook.md): How to build a grapple that pulls players towards a point smoothly, including for players who aren't the host. Technique from Gamergotten.
- [One-life spectators nobody can see or bump into](hidden-spectators.md): Put eliminated players and late joiners in a monitor they can fly around in, and use on local to hide those monitors from everyone still playing, so spectators can't get in the way. By EliteCuddlefish.
- [Stand in a zone for a few seconds](hold-zone.md): Make players stay in a zone before something happens, with a progress bar that each player sees only for themselves. By EliteCuddlefish.
- [Join rooms together, doorway to doorway](join-rooms.md): Move a whole room of Forge pieces so its entrance lines up with another room's exit, at any angle. For courses in a random order, or ones that never end. By EliteCuddlefish.
- [Invincible players that kill zones still kill](kill-zones-only.md): Make players immune to weapons, falls and explosions, but let kill boundaries and soft kill boundaries work as normal. By EliteCuddlefish.
- [Conditions, object death, health and networking notes](modding-notes.md): Behaviour the official docs don't spell out: 'or' binding tighter than 'and', killed_object being overwritten, explosions not syncing, health values, and hiding things per player. Technique from Cantaloupe0 and Rabid MagicMan.
- [Move objects at a set speed (conveyors and moving platforms)](move-objects.md): Zones that push objects along at a steady speed in the direction the zone faces, for conveyor belts, moving platforms and lifts players can ride. By EliteCuddlefish.
- [Let players walk through each other](no-player-collision.md): Turn off collision between players without hiding them, by attaching nearby players to a tiny flag stand on each player's own machine. By EliteCuddlefish.
- [Store a long list in a few numbers](number-list.md): Keep a list of small values, such as the order of rooms, waves or songs, by packing eight of them into each number. One networked number then gives every player the same random version of it. By EliteCuddlefish.
- [Offset attach (attach in place)](offset-attach.md): Attach an object to another one while keeping its current position, at any angle or variable distance. By EliteCuddlefish.
- [Optimized switch function](optimized-switch.md): Replace long lists of 'if spawn_sequence == n' checks with one reusable function, to save conditions and triggers. By EliteCuddlefish, based on a script by Sopitive.
- [Number objects in spawn-sequence order](ordered-numbering.md): Give labelled objects the numbers 0, 1, 2... in order of their spawn sequence, so map makers can leave gaps or reuse values. Also counts them. By EliteCuddlefish.
- [Store several on/off flags in one number](pack-flags.md): Save variables by using each bit of a number as its own true/false value. How to set, clear, toggle and check a bit. Technique from Sofasleeper5 and sierra s238.
- [Doors and blocks that change for one player only](personal-doors.md): Walk into a zone to open a door or make a block appear, without affecting anyone else. Each player has their own progress through the map. By EliteCuddlefish.
- [Screen effects and lights for one player](personal-effects.md): Show an FX filter or coloured light only to players standing in a zone, by creating the object on their own machine. By EliteCuddlefish.
- [Give each player their own vehicle](personal-vehicle.md): Spawn a vehicle around a player at the press of a button, limit everyone to one, and delete it safely when its owner dies or leaves. By EliteCuddlefish.
- [Use a weapon pickup as a button](pickup-prompt.md): Give players a 'hold to interact' action at a spot on the map, by placing a weapon there and checking who picks it up. Technique from Cantaloupe0.
- [Put players in pelican and phantom pilot seats](pilot-seats.md): How to get a player into a pilot or nose gun seat that force_into_vehicle won't fill, with the seat positions. Technique from Cantaloupe0.
- [Let players place temporary blocks](place-blocks.md): Press a button to create a block under your feet that disappears after a few seconds, with no lag, for bridges and double jumps. By EliteCuddlefish.
- [Raycast: find what a player is aiming at](raycast.md): Find the first wall, floor or ceiling in front of a player's weapon, using a test object that gets pushed out of solid geometry. Technique from Gamergotten.
- [Read an object's boundary shape](read-boundary-shape.md): Find the size of a shape set in Forge, which gives each object up to four extra numbers that map makers can set. Technique from Sopitive.
- [330x object scaling](scale-330x.md): Scale Forge objects from 1% to about 330x using their spawn sequence, in a way that updates for every player. Technique from Rabid MagicMan.
- [Script budget: saving actions, conditions and triggers](script-budget.md): What each part of a script costs against the gametype's size limits, and how to write code that costs less. Technique from Sopitive, Rabid MagicMan and EliteCuddlefish.
- [Spectator mode: switch to a monitor and back](spectator-mode.md): Let a player fly around as a monitor while their spartan waits where they left it, then put them back. Includes look-down and look-up shortcuts. By EliteCuddlefish.
- [Spin an object at a set speed](spin-object.md): Turn an object a small, fixed angle every tick, with the speed set by its spawn sequence from 1 (slowest) to 100 (fastest). By EliteCuddlefish.
- [Team-specific soft kill zones in FFA](team-soft-kill.md): Soft kill boundaries that only affect one team, in gametypes where the script assigns teams and the normal setting doesn't work. Technique from Rabid MagicMan and Sofasleeper5.
- [Teleport players or vehicles to a checkpoint](teleport-to-checkpoint.md): Send a player, or the vehicle they're driving, to an object such as their last checkpoint, facing the way it faces. Run it on local too so it happens without lag. By EliteCuddlefish.
- [Make objects appear at an exact time or phase](timed-spawning.md): Hide Forge objects away at the start of a round, then put them back exactly when a phase or timer says so. Technique from Rabid MagicMan.
- [Twinkling stars](twinkling-stars.md): Make lights in the sky grow and shrink out of step with each other, and scatter them at random positions. Technique from Sopitive.
- [Remove or disable vehicle weapons](vehicle-weapons.md): Make unarmed vehicles by deleting their weapons, or by attaching the weapons in a way that stops them firing. Technique from Rabid MagicMan and Weesee.
- [Carry more than two weapons](weapon-cycling.md): Let players cycle through a list of weapons with the normal swap button, by replacing the holstered weapon each time they swap. By EliteCuddlefish.

## Adding a snippet

Add one Markdown file here using the same front matter as the existing pages, then run `python tools/snippets.py`.
Set `permission` to `own work`, `granted by author` or `technique only`. Don't add someone else's code until they have agreed. `technique only` is for explaining their idea in your own words and code, with credit.
