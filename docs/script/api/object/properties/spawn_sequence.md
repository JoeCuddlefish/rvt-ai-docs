---
title: "object.spawn_sequence"
section: "Script API reference"
path: "docs/script/api/object/properties/spawn_sequence.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/properties/spawn_sequence.html"
api_kind: "property"
owner: "object"
signature: "<object>.spawn_sequence : number (read-only)"
---

# object.spawn_sequence

**Signature:** `<object>.spawn_sequence : number (read-only)`  
**Kind:** property on `object`

Type: [Number](../../number.md)

The object's Spawn Sequence value set in Forge.

This value is read-only.

## Example

``` megalo
for each object with label "koth_hill" do
   if current_object.spawn_sequence == 1 then
      --
      -- ... do something ...
      --
   end
end
```
