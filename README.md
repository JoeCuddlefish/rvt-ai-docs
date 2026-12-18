# ReachVariantTool documentation — AI edition

This is the complete [ReachVariantTool documentation site](https://sopitive.github.io/ReachVariantEditor/), restructured so AI assistants and agents can look up actions, arguments, concepts and real examples reliably.

## What's inside

| Path | What it is |
|---|---|
| `llms.txt` | Entry point for AI tools: how to navigate the package, plus a link to every page |
| `llms-full.txt` | All docs + the API quick reference in one file (upload this to NotebookLM, a Gem, a GPT or a Claude Project) |
| `llms-gametypes.txt` | All 24 commented gametypes in one file, with summaries |
| `assistant-instructions.md` | Ready-made instructions for a custom assistant (GPT, Gem, Poe bot or Claude Project) |
| `api/quick-reference.md` | Every script function, property and variable: signature, one-line description, link |
| `api/api.json` | Structured API index: 23 types/namespaces, 196 entries (110 actions and conditions) with argument names and types, return types, aliases and the gametypes that use each one |
| `docs/` | All 283 site pages as Markdown with YAML front matter; API pages start with their signature |
| `examples/gametypes/` | 24 commented gametype scripts from the site's *Commented Game Variants* page |
| `examples/README.md` | Per-gametype summary: script options, events, functions used |
| `examples/usage-index.md` | Function → gametypes that call it |

## Sources and accuracy

- **Page text:** the published site (`gh-pages` branch, last updated January 2024), converted to Markdown with nothing summarized. Images and videos were removed.
- **Structured API data** (kinds, argument types, return types, aliases): RVT's documentation source XML (`dev` branch, July 2023), matched to the site pages. Where the site renamed something, the site's name is used and the XML name is listed as an alias (for example `player.get_button_time` a.k.a. `get_button_press_duration`). A few XML entries have no page on the site; they're flagged in `api.json`.
- **Gametype usage** is detected by matching function names in the scripts, ignoring comments. Functions with the same name on different types are matched together.
- **Known errors in the original:** a few remain, such as the y and z arguments of `object.attach_to` being described as "X-coordinate," and 11 links that are broken on the live site.

## License

According to the RVT README, ReachVariantTool's documentation (source XML, rendered HTML and images) is released under CC0. This restructured edition is also CC0.
