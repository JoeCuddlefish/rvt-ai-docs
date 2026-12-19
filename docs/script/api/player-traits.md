---
title: "Player Traits"
section: "Script API reference"
path: "docs/script/api/player-traits.md"
source_url: "https://sopitive.github.io/ReachVariantEditor/script/api/player-traits.html"
supplement: "From the sopitive/ReachVariantEditor fork; not on the official site."
---

# Player Traits

Traits can be applied to each player using `script_traits[n]`, where `n` is equal to the index of the traits to be applied.

## Example

``` megalo
for each player do
    if current_player.biped.is_of_type(spartan) then
        current_player.apply_traits(script_traits[0])
    end
end
```

## Notes

- Traits are only effective for the tick in which you applied them. If you wish to keep the traits active for longer than that, you must apply the traits each game tick.

- Applying traits on top of other traits will cause the second traits to take precedance over the first.

## See also

- [script_traits](ns_unnamed/script_traits.md)
- [player.apply_traits](player/actions/apply_traits.md)
