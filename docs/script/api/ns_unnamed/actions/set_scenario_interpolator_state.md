---
title: "set_scenario_interpolator_state"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/set_scenario_interpolator_state.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/set_scenario_interpolator_state.html"
api_kind: "action"
owner: "unnamed"
signature: "set_scenario_interpolator_state(which: number, state: number)"
used_in_gametypes: ["forge_race", "invasion", "invasion_breakpoint", "scarab"]
---

# set_scenario_interpolator_state

**Signature:** `set_scenario_interpolator_state(which: number, state: number)`  
**Kind:** action on `unnamed`

**Arguments (structured):**
- `which` (number)
- `state` (number)

**Used in commented gametypes:** [Forge Race](../../../../../examples/gametypes/forge_race.txt), [Invasion](../../../../../examples/gametypes/invasion.txt), [Invasion Breakpoint](../../../../../examples/gametypes/invasion_breakpoint.txt), [Scarab](../../../../../examples/gametypes/scarab.txt)

Maps can define "scenario interpolators," and assets in a map can query the state values of these interpolators. Multiplayer maps have three scenario interpolators defined. The first two are used to control whether the "sound emitter" obejcts available on these maps emit sound. The function of the third is unknown.

## Arguments

[which](../../number.md)  
The index of the scenario interpolator to set.

[state](../../number.md)  
The state value to set.

## Example

``` megalo
-- Make all script-spawned sound emitters play sound.

set_scenario_interpolator_state(1, 1)
set_scenario_interpolator_state(2, 1)
```
