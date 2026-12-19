---
title: "player.team"
section: "Script API reference"
path: "docs/script/api/player/properties/team.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/properties/team.html"
api_kind: "property"
owner: "player"
signature: "<player>.team : team"
---

# player.team

**Signature:** `<player>.team : team`  
**Kind:** property on `player`

Type: [Team](../../team.md)

The team that this player belongs to.

This property can be assigned to, but only in Free-For-All games; this is how gametypes like Infection are able to split players into separate factions. Assigning to this property during Team games has no effect; if teams are enabled within the gametype, then you cannot forcibly change a player's team using scripts.

## Example

``` megalo
for each player do
   if current_player.team == team[0] then
      --
      -- Player is on Team 1.
      --
   end
end
```

## See also

- [object.team](../../object/properties/team.md)
