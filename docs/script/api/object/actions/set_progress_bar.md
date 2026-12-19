---
title: "object.set_progress_bar"
section: "Script API reference"
path: "docs/script/api/object/actions/set_progress_bar.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/object/actions/set_progress_bar.html"
api_kind: "action"
owner: "object"
signature: "<object>.set_progress_bar(timer, who: player-set)"
used_in_gametypes: ["assault", "ctf_tu", "freeze_tag", "invasion", "invasion_breakpoint", "invasion_slayer", "scarab", "speedflag", "territories"]
---

# object.set_progress_bar

**Signature:** `<object>.set_progress_bar(timer, who: player-set)`  
**Kind:** action on `object`

**Arguments (structured):**
- `timer`
- `who` (player-set)

**Used in commented gametypes:** [Assault](../../../../../examples/gametypes/assault.txt), [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Territories](../../../../../examples/gametypes/territories.txt)

Objects can be made to display a progress bar whenever players stand inside of their [shape](set_shape.md). This function turns this behavior on or off, and also controls which players are allowed to see the progress bar.

## Arguments

timer  
The word `none`, or an integer constant indicating the index of an object.timer variable, or a relative alias of an object-timer variable prefixed with `object.` i.e. `object.alias_name`.

[who](../../player-set.md)  
A group of players.

## Example

``` megalo
for each object with label "koth_hill" do
   current_object.set_progress_bar(3, everyone)
end

alias capture_timer = object.timer[0]
for each object with label "territory" do
   for each player do
      current_object.set_progress_bar(object.capture_timer, mod_player, current_player, 1)
   end
end

for each object with label "ignore_me" do
   current_object.set_progress_bar(none, everyone)
end
```

## See also

- [object.set_shape_visibility](set_shape_visibility.md)
