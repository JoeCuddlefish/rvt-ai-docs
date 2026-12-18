# Build scripts

These scripts regenerate this package from the original ReachVariantTool documentation.

1. Clone the sources:
   - `git clone -b gh-pages https://github.com/sopitive/ReachVariantEditor.git site` (the published site, including the commented gametypes)
   - `git clone -b dev https://github.com/sopitive/ReachVariantEditor.git rvedev` (the documentation source XML, used for structured API data)
2. Update the `SRC`, `SITE` and `OUT` paths at the top of each script to match your folders.
3. Run, in order: `python3 api.py`, `python3 build.py`, `python3 assemble.py`

Requirements: Python 3, `beautifulsoup4` and `pandoc`.
