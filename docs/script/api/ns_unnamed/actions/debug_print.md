---
title: "debug_print"
section: "Script API reference"
path: "docs/script/api/ns_unnamed/actions/debug_print.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/ns_unnamed/actions/debug_print.html"
api_kind: "action"
owner: "unnamed"
signature: "debug_print(text: format-string)"
---

# debug_print

**Signature:** `debug_print(text: format-string)`  
**Kind:** action on `unnamed`

**Arguments (structured):**
- `text` (format-string)

A non-functional debugging tool. In Halo: Reach's debug builds, this probably writes a message to some log file.

## Arguments

[text](../../format-string.md)  
The text to print. This is a [non-persistent](../../format-string.md#persistent) format string.

## Example

``` megalo
debug_print("This function doesn't do anything! :D")
```

## See also

- [debug_break](debug_break.md)
- [debug_force_player_view_count](debug_force_player_view_count.md)
- [debug_set_tracing_enabled](debug_set_tracing_enabled.md)
