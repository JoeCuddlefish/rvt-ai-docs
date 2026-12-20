---
title: "get_random_object"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/get_random_object.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/get_random_object.html"
api_kind: "action"
owner: "unnamed"
signature: "get_random_object(label: forge-label, exclude: object) -> object"
returns: "object"
used_in_gametypes: ["alpha_zombies", "forge_race", "headhunter", "invasion_slayer", "koth_tu", "oddball", "pictionary", "rally", "rocket_hog_race", "scarab", "skeeball", "speedflag", "speedpile", "stockpile"]
---

# get_random_object

**Signature:** `get_random_object(label: forge-label, exclude: object) -> object`  
**Kind:** action on `unnamed`

**Arguments (structured):**
- `label` (forge-label)
- `exclude` (object)

**Used in commented gametypes:** [Alpha Zombies](../../../../../examples/gametypes/alpha_zombies.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Headhunter](../../../../../examples/gametypes/headhunter.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Rally](../../../../../examples/gametypes/rally.txt), [Rocket Hog Race](../../../../../examples/gametypes/rocket_hog_race.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Speedflag](../../../../../examples/gametypes/speedflag.txt), [Speedpile](../../../../../examples/gametypes/speedpile.txt), [Stockpile](../../../../../examples/gametypes/stockpile.txt)

This function looks at every object on the map with a specified label (except the object passed in, if any) and returns one of them at random. If no objects are available (whether because there are none with the label, or because the only labeled object is the one passed in as an argument), then the function will return `no_object`.

This function returns [object](../../object.md). Calling this function without storing its return value in a variable is an error.

## Arguments

[label](../../forge-label.md)  
The name of a Forge label as a string literal, or the index of a Forge label as an integer constant.

[exclude](../../object.md)  
If this value is not `no_object`, then the function is not allowed to return this object.

## Example

``` megalo
alias current_hill = global.object[0]

current_hill = get_random_object("koth_hill", current_hill)
```
