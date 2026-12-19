---
title: "debug_set_tracing_enabled"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/debug_set_tracing_enabled.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/debug_set_tracing_enabled.html"
api_kind: "action"
owner: "unnamed"
signature: "debug_set_tracing_enabled(enable: bool)"
aliases: ["debugging_enable_tracing"]
---

# debug_set_tracing_enabled

**Signature:** `debug_set_tracing_enabled(enable: bool)`  
**Kind:** action on `unnamed`

**Arguments (structured):**
- `enable` (bool)

a.k.a. debugging_enable_tracing

A non-functional debugging tool. In Halo: Reach's debug builds, this probably set whether tracing was enabled.

## Arguments

[enable](../../bool.md)  
A `true` or `false` value indicating whether to enable or disable tracing.

## Example

``` megalo
debug_set_tracing_enabled(true)
```

## See also

- [debug_break](debug_break.md)
- [debug_force_player_view_count](debug_force_player_view_count.md)
- [debug_print](debug_print.md)
