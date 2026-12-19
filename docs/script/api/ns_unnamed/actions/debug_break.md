---
title: "debug_break"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/debug_break.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/debug_break.html"
api_kind: "action"
owner: "unnamed"
signature: "debug_break()"
aliases: ["break_into_debugger"]
---

# debug_break

**Signature:** `debug_break()`  
**Kind:** action on `unnamed`

a.k.a. break_into_debugger

A non-functional debugging tool. In Halo: Reach's debug builds, this probably broke into a debugger.

## Example

``` megalo
alias this_should_not_be_1 = global.number[0]
--
if this_should_not_be_1 == 1 then
   debug_break()
end
```

## See also

- [debug_force_player_view_count](debug_force_player_view_count.md)
- [debug_print](debug_print.md)
- [debug_set_tracing_enabled](debug_set_tracing_enabled.md)
