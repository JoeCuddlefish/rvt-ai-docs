# Build scripts

These scripts regenerate this package from the original ReachVariantTool documentation.

1. Clone the sources:
   - `git clone -b gh-pages https://github.com/DavidJCobb/ReachVariantEditor.git cobbpages` (the official published docs)
   - `git clone https://github.com/DavidJCobb/ReachVariantEditor.git cobb` (the docs source XML, used for structured API data)
   - `git clone -b gh-pages https://github.com/sopitive/ReachVariantEditor.git site` (the fork's commented gametypes and supplement pages)
2. Update the paths at the top of each script (`SRC`, `SITE`, `SUPP`, `OUT`) to match your folders.
3. Run, in order: `python3 api.py`, `python3 build.py`, `python3 assemble.py`

Requirements: Python 3, `beautifulsoup4` and `pandoc`.

## Community snippets

`snippets/` is written by hand and is not generated from the official docs. `build.py` deletes its whole output folder first, so never point `OUT` at this repository: build somewhere else and copy the result over.

Then run `python tools/snippets.py` from this repository. It checks every snippet, rebuilds `snippets/README.md` and `llms-snippets.txt`, and puts the links back in `llms.txt`, `README.md` and `assistant-instructions.md`. It needs only Python 3.

## Community gametypes

To add a gametype that isn't on the *Commented Game Variants* page, put it in `examples/gametypes/<name>.txt`, add its author and a one-line description to `COMMUNITY` in `tools/gametypes.py`, and run `python tools/gametypes.py`. It updates `examples/`, `api/api.json`, the API pages, the counts and the single-file versions. It only needs Python 3 and works on this repository directly.
