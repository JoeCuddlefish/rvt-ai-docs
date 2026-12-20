---
title: "Script budget: saving actions, conditions and triggers"
summary: "What each part of a script costs against the gametype's size limits, and how to write code that costs less."
author: "Sopitive, Rabid MagicMan and EliteCuddlefish"
source: "Discord, Optimized Object Spawn Switch thread, 2025-12-02 to 2026-01-17"
permission: "technique only"
---

# Script budget: saving actions, conditions and triggers

A gametype can only hold a limited number of actions, conditions and triggers. Large scripts often run out of one while having plenty of another, so check which one is your limit first.

## When an `if` costs extra

A condition stops everything after it in the same block. So an `if` at the very end of its block is free: it only uses its conditions. If anything comes after it, RVT has to put it in a block of its own, which costs **one extra action and one trigger**.

```megalo
for each object do
   if current_object.health < 50 then -- something comes after it: 1 extra action
      current_object.delete()
   end
   if current_object.health > 90 then -- last in its block: no extra action
      current_object.set_invincibility(1)
   end
end
```

Nested `if`s that all end together cost nothing extra, however deep they go.

## Ways to save

- **Put one `if` last.** Order the code so that an `if` ends the block wherever the order doesn't matter.
- **Combine conditions.** Use `and` in one `if` instead of checking the same thing twice.
- **Move repeated code into a function.** You pay for the contents once, then one action for each call.
- **Turn repeated checks into a function.** A function can't return a condition, but it can set a number to 1 or 0 for you to check afterwards. This helps when the same group of conditions is used in many places.
- **Replace long lists of checks.** The [optimized switch function](optimized-switch.md) swaps many conditions and triggers for a few actions.

## Inline blocks

[`inline:`](../docs/script/inline.md) puts a block inside the action that runs it, so it doesn't use a trigger. It should also run slightly faster, because triggers carry extra data.

RVT's automatic inlining can use more actions than it needs to, because it also inlines an `if` at the end of a block, which didn't need its own block. If actions are your limit, turn that setting off and add `inline:` by hand where it helps.

**Notes**

- A function runs as a trigger, and so does each `for each` loop. Many of them running at once can slow the game down.
- RVT shows the totals for your script, so compare them before and after a change.
