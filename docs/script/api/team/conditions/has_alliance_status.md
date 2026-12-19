---
title: "team.has_alliance_status"
section: "Script API reference"
path: "docs/script/api/team/conditions/has_alliance_status.md"
source_url: "https://davidjcobb.github.io/ReachVariantEditor/script/api/team/conditions/has_alliance_status.html"
api_kind: "condition"
owner: "team"
signature: "<team>.has_alliance_status(other: team, status) [condition: use in `if`]"
used_in_gametypes: ["headhunter"]
---

# team.has_alliance_status

**Signature:** `<team>.has_alliance_status(other: team, status) [condition: use in `if`]`  
**Kind:** condition on `team`

**Arguments (structured):**
- `other` (team)
- `status`

**Used in commented gametypes:** [Headhunter](../../../../../examples/gametypes/headhunter.txt)

This function checks a team's alliance status toward another team.

## Arguments

[other](../../team.md)  
A team.

status  
Any of the following words:

- friendly
- neutral
- enemy

## Notes

- During the *Halo: Reach* beta, Invasion apparently implemented fireteams as separate teams: instead of having two teams invisibly divided into three pairs of two players, the game had six teams, and the teams' alliance statuses were altered to ally them with each other.
