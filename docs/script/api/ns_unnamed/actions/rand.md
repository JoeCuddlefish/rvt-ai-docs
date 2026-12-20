---
title: "rand"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/rand.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/rand.html"
api_kind: "action"
owner: "unnamed"
signature: "rand(cap: number) -> number"
returns: "number"
used_in_gametypes: ["ctf_tu", "escalation_slayer", "forge_race", "freeze_tag", "invasion_slayer", "koth_tu", "oddball", "pictionary", "power_slayer", "quarantine", "scarab", "skeeball", "slayer_tu"]
---

# rand

**Signature:** `rand(cap: number) -> number`  
**Kind:** action on `unnamed`

**Arguments (structured):**
- `cap` (number)

**Used in commented gametypes:** [CTF TU](../../../../../examples/gametypes/ctf_tu.txt), [Escalation Slayer](../../../../../examples/gametypes/escalation_slayer.txt), [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Freeze Tag](../../../../../examples/gametypes/freeze_tag.txt), [Invasion Slayer](../../../../../examples/gametypes/invasion_slayer.txt), [KOTH TU](../../../../../examples/gametypes/koth_tu.txt), [Oddball](../../../../../examples/gametypes/oddball.txt), [Pictionary](../../../../../examples/gametypes/pictionary.txt), [Power Slayer](../../../../../examples/gametypes/power_slayer.txt), [Quarantine](../../../../../examples/gametypes/quarantine.txt), [Scarab](../../../../../examples/gametypes/scarab.txt), [Skeeball](../../../../../examples/gametypes/skeeball.txt), [Slayer TU](../../../../../examples/gametypes/slayer_tu.txt)

This function generates a random integer, which is greater than or equal to zero, and less than the `cap` value.

This function returns [number](../../number.md). Calling this function without storing its return value in a variable is an error.

## Arguments

[cap](../../number.md)  
The generated number will not be equal to or greater than this value.

## Example

``` megalo
global.number[0] = rand(7)
```
