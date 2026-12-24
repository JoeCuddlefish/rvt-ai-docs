# ReachVariantTool documentation — AI edition

This is the complete [ReachVariantTool documentation](https://davidjcobb.github.io/ReachVariantEditor/) (current with RVT v2.3.4), restructured so AI assistants and agents can look up actions, arguments, concepts and real examples reliably.

## What's inside

| Path | What it is |
|---|---|
| `llms.txt` | Entry point for AI tools: how to navigate the package, plus a link to every page |
| `llms-full.txt` | All docs + the API quick reference in one file (upload this to NotebookLM, a Gem, a GPT or a Claude Project) |
| `llms-gametypes.txt` | All 29 commented gametypes in one file, with summaries |
| `assistant-instructions.md` | Ready-made instructions for a custom assistant (GPT, Gem, Poe bot or Claude Project) |
| `tools/` | The scripts that build this package, so it can be regenerated when the docs change |
| `api/quick-reference.md` | Every script function, property and variable: signature, one-line description, link |
| `api/api.json` | Structured API index: 23 types/namespaces, 193 entries (110 actions and conditions) with argument names and types, return types, aliases and the gametypes that use each one |
| `docs/` | All 284 documentation pages as Markdown with YAML front matter; API pages start with their signature |
| `examples/gametypes/` | 29 commented gametype scripts: 24 from the site's *Commented Game Variants* page, the rest from the community |
| `examples/README.md` | Per-gametype summary: script options, events, functions used |
| `examples/usage-index.md` | Function → gametypes that call it |
| `guides/bungie-scripts.md` | How to read Bungie's own scripts (from the Halo: Reach Editing Kit) and write them in RVT's language |

<!-- snippets:start -->
## Community snippets

[`snippets/`](snippets/README.md) has 45 pages of reusable scripts and techniques from the community, each with credit and usage notes. `llms-snippets.txt` has them all in one file. They are not part of the official documentation, and the CC0 license below does not cover them: each snippet belongs to its author.
<!-- snippets:end -->

## Build and test what you write

This package is only reference. [Reach Workshop](https://github.com/JoeCuddlefish/reach-workshop) has the tools that go with it: an AI (or you, in VS Code) can compile a script, see its errors by line, change settings, make a test map and hot reload the gametype into MCC. It downloads this package by itself. Windows only.

These docs cover ReachVariantTool's version of Megalo. To write Bungie's own `.txt` format instead, see [MegaloEvolved](https://github.com/craftycodie/MegaloEvolved).

## Bungie's own scripts

The Halo: Reach Editing Kit has the source of Bungie's gametypes, in another language. They're Microsoft's, so they aren't here, but [guides/bungie-scripts.md](guides/bungie-scripts.md) says where to find them and how to translate them. The community snippets and the commented gametypes here cover more, and are already in RVT's language: look there first.

## Sources and accuracy

- **Docs:** the official [ReachVariantTool documentation](https://davidjcobb.github.io/ReachVariantEditor/) by DavidJCobb. Page text comes from the published `gh-pages` branch and is current with RVT v2.3.4 (December 2026). It was converted to Markdown with nothing summarized; images and videos were removed.
- **Structured API data** (kinds, argument types, return types, aliases): RVT's documentation source XML from the same repository. Old function names, which the site keeps as redirect pages, are listed as aliases (for example `player.set_round_card_title` is now `player.set_objective_text`).
- **The original commented gametypes and the Player Traits page:** from the [sopitive/ReachVariantEditor](https://sopitive.github.io/ReachVariantEditor/) fork. These aren't on the official site, and their pages are marked `supplement` in their front matter. Community gametypes are listed with their authors in [`examples/README.md`](examples/README.md).
- **Gametype usage** is detected by matching function names (and old aliases) in the scripts, ignoring comments. Functions with the same name on different types are matched together.
- **Known errors in the original** are kept as-is. Nine links with mistyped paths on the official site were pointed to the right pages; one with no clear target (`traits.html`) was left as is.

## License

According to the RVT README, ReachVariantTool's documentation (source XML, rendered HTML and embedded images) is provided under CC0. This restructured edition is also CC0, except for the community snippets and community gametypes, which belong to their authors. The full terms are in [LICENSE.md](LICENSE.md).
