---
title: "player.is_fireteam_leader"
section: "Script API reference"
path: "docs/script/api/player/conditions/is_fireteam_leader.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/player/conditions/is_fireteam_leader.html"
api_kind: "condition"
owner: "player"
signature: "<player>.is_fireteam_leader() [condition: use in `if`]"
---

# player.is_fireteam_leader

**Signature:** `<player>.is_fireteam_leader() [condition: use in `if`]`  
**Kind:** condition on `player`

According to kornman00's findings, this function was meant to check if a player is the "leader" of their fireteam. However, reverse-engineering confirms that it always returns false.

## See also

- [player.get_fireteam](../actions/get_fireteam.md)
- [player.set_fireteam](../actions/set_fireteam.md)
