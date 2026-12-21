import json,os,re
OUT="/home/claude/out/rvt-ai-docs"
m=json.load(open('/home/claude/build/manifest.json'))
docs=m['docs']; gt=m['gt']
api=json.load(open(OUT+'/api/api.json'))
n_fn=sum(1 for e in api['entries'] if e['kind'] in('action','condition'))
from collections import OrderedDict
g=OrderedDict()
for p,o,t,s in docs: g.setdefault(s,[]).append((o,t))
llms=["# ReachVariantTool (RVT) documentation — AI edition","",
"> The complete official ReachVariantTool documentation (current with v2.3.4), restructured for AI assistants and agents: per-page Markdown with front matter, a typed index of the Megalo script API, and 24 commented gametype scripts cross-referenced to the functions they use. ReachVariantTool edits Halo: Reach game variants (Halo: The Master Chief Collection), including the Megalo scripting language used to make custom gametypes.","",
"How to use this package:",
"- To find a function or variable, start with `api/quick-reference.md` (one line per item, with its signature) or `api/api.json` (structured: kind, owner type, args with types, return type, doc path, `used_in_gametypes`).",
"- For full details, open the page in `docs/`. Each page starts with YAML front matter: `title`, `section`, `source_url`, plus `api_kind`, `owner`, `signature` and `used_in_gametypes` on API pages.",
"- For real code, `examples/usage-index.md` maps each function to the gametypes that call it, and the scripts are in `examples/gametypes/`.",
"- Megalo looks like Lua but is a different language. Use only the syntax in `docs/script/` and the functions in the API reference.",
"- Single-file versions: `llms-full.txt` (all docs + quick reference) and `llms-gametypes.txt` (all commented gametypes).",
"- This package is reference only. To compile scripts, change settings, make maps and hot reload into MCC, use the MCP tools or VS Code extension in Reach Workshop: https://github.com/JoeCuddlefish/reach-workshop","",
"## Start here","",
"- [API quick reference](api/quick-reference.md): every function, property and variable with its signature",
"- [API index (JSON)](api/api.json): machine-readable",
"- [Script syntax](docs/script/syntax.md): the language basics",
"- [Commented gametypes](examples/README.md): 24 complete example scripts",
"- [Function usage index](examples/usage-index.md): which gametypes use each function",
"- [Reading Bungie's own scripts](guides/bungie-scripts.md): where they are, and Bungie's names next to RVT's. Look in the snippets and commented gametypes first",""]
for s,items in g.items():
    llms+=[f"## {s}",""]+[f"- [{t}]({o})" for o,t in items]+[""]
llms+=["## Example gametypes",""]+[f"- [{x['title']}]({x['file']}): {x['lines']} lines" for x in gt]+[""]
llms+=["## Optional","","- [README](README.md): where this package came from, its license and how it was built",""]
open(OUT+'/llms.txt','w').write('\n'.join(llms))
def body(path):
    t=open(os.path.join(OUT,path)).read()
    return t
full=["# ReachVariantTool documentation — AI edition (single file)","","This file combines the API quick reference and every documentation page. Each page begins with a line `<!-- file: PATH -->` and its YAML front matter. Links between pages are relative paths inside the package, so search for `file: PATH` to follow one. The commented gametype scripts are in llms-gametypes.txt.",""]
for path in ['api/quick-reference.md']+[o for _,o,_,_ in docs]:
    full.append(f"\n<!-- file: {path} -->\n"+body(path).strip()+"\n")
open(OUT+'/llms-full.txt','w').write('\n'.join(full))
gts=["# ReachVariantTool commented gametypes (single file)","","24 complete, commented Megalo scripts for Halo: Reach gametypes. Each script starts with a `<!-- file: PATH -->` line. A summary of each one (script options, events, functions used) comes first.",""]
gts.append("\n<!-- file: examples/README.md -->\n"+body('examples/README.md'))
gts.append("\n<!-- file: examples/usage-index.md -->\n"+body('examples/usage-index.md'))
for x in gt:
    gts.append(f"\n<!-- file: {x['file']} -->\n## {x['title']}\n\n```megalo\n{body(x['file']).rstrip()}\n```\n")
open(OUT+'/llms-gametypes.txt','w').write('\n'.join(gts))
readme=f"""# ReachVariantTool documentation — AI edition

This is the complete [ReachVariantTool documentation](https://davidjcobb.github.io/ReachVariantEditor/) (current with RVT v2.3.4), restructured so AI assistants and agents can look up actions, arguments, concepts and real examples reliably.

## What's inside

| Path | What it is |
|---|---|
| `llms.txt` | Entry point for AI tools: how to navigate the package, plus a link to every page |
| `llms-full.txt` | All docs + the API quick reference in one file (upload this to NotebookLM, a Gem, a GPT or a Claude Project) |
| `llms-gametypes.txt` | All 24 commented gametypes in one file, with summaries |
| `assistant-instructions.md` | Ready-made instructions for a custom assistant (GPT, Gem, Poe bot or Claude Project) |
| `tools/` | The scripts that build this package, so it can be regenerated when the docs change |
| `api/quick-reference.md` | Every script function, property and variable: signature, one-line description, link |
| `api/api.json` | Structured API index: {len(api['types'])} types/namespaces, {len(api['entries'])} entries ({n_fn} actions and conditions) with argument names and types, return types, aliases and the gametypes that use each one |
| `docs/` | All {len(docs)} documentation pages as Markdown with YAML front matter; API pages start with their signature |
| `examples/gametypes/` | 24 commented gametype scripts from the site's *Commented Game Variants* page |
| `examples/README.md` | Per-gametype summary: script options, events, functions used |
| `examples/usage-index.md` | Function → gametypes that call it |
| `guides/bungie-scripts.md` | How to read Bungie's own scripts (from the Halo: Reach Editing Kit) and write them in RVT's language |

## Build and test what you write

This package is only reference. [Reach Workshop](https://github.com/JoeCuddlefish/reach-workshop) has the tools that go with it: an AI (or you, in VS Code) can compile a script, see its errors by line, change settings, make a test map and hot reload the gametype into MCC. It downloads this package by itself. Windows only.

These docs cover ReachVariantTool's version of Megalo. To write Bungie's own `.txt` format instead, see [MegaloEvolved](https://github.com/craftycodie/MegaloEvolved).

## Bungie's own scripts

The Halo: Reach Editing Kit has the source of Bungie's gametypes, in another language. They're Microsoft's, so they aren't here, but [guides/bungie-scripts.md](guides/bungie-scripts.md) says where to find them and how to translate them. The community snippets and the commented gametypes here cover more, and are already in RVT's language: look there first.

## Sources and accuracy

- **Docs:** the official [ReachVariantTool documentation](https://davidjcobb.github.io/ReachVariantEditor/) by DavidJCobb. Page text comes from the published `gh-pages` branch and is current with RVT v2.3.4 (December 2026). It was converted to Markdown with nothing summarized; images and videos were removed.
- **Structured API data** (kinds, argument types, return types, aliases): RVT's documentation source XML from the same repository. Old function names, which the site keeps as redirect pages, are listed as aliases (for example `player.set_round_card_title` is now `player.set_objective_text`).
- **Commented gametypes and the Player Traits page:** from the [sopitive/ReachVariantEditor](https://sopitive.github.io/ReachVariantEditor/) fork. These aren't on the official site, and their pages are marked `supplement` in their front matter.
- **Gametype usage** is detected by matching function names (and old aliases) in the scripts, ignoring comments. Functions with the same name on different types are matched together.
- **Known errors in the original** are kept as-is. Nine links with mistyped paths on the official site were pointed to the right pages; one with no clear target (`traits.html`) was left as is.

## License

According to the RVT README, ReachVariantTool's documentation (source XML, rendered HTML and embedded images) is provided under CC0. This restructured edition is also CC0. The full terms are in [LICENSE.md](LICENSE.md).
"""
open(OUT+'/README.md','w').write(readme)
for f in ['llms.txt','llms-full.txt','llms-gametypes.txt']: print(f,os.path.getsize(OUT+'/'+f))
