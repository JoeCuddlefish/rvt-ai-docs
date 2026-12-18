---
title: "object.team"
section: "Script API reference"
path: "docs/script/api/object/properties/team.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/object/properties/team.html"
api_kind: "property"
owner: "object"
signature: "<object>.team : team"
---

# object.team

**Signature:** `<object>.team : team`  
**Kind:** property on `object`

Type: [Team](../../team.md)

The object's owner team.

## Example

``` megalo
for each team do
   for each object with label "ctf_res_zone" do
      if current_object.team == current_team then
         --
         -- do something
         --
      end
   end
end
```

## See also

- [player.team](../../player/properties/team.md)
