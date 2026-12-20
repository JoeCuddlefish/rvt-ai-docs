"""Index the community snippets in snippets/ and link them from the rest of the package.

Run from anywhere: python tools/snippets.py
Safe to run repeatedly. Run it after assemble.py, which rewrites llms.txt and README.md.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNIPPETS = ROOT / 'snippets'
REQUIRED = ('title', 'summary', 'author', 'source', 'permission')
# "pending" is deliberately not accepted: nothing is indexed until its author agrees.
# "technique only" means the page explains someone's idea in new words and new code, with credit.
PERMISSIONS = ('own work', 'granted by author', 'technique only')


def read(path):
    return path.read_text(encoding='utf-8')


def write(path, text):
    path.write_text(text, encoding='utf-8', newline='\n')


def load():
    pages, errors = [], []
    api = json.loads(read(ROOT / 'api/api.json'))
    known = set()
    for e in api['entries']:
        for name in filter(None, (e['name'], e.get('alias'))):
            known.add(re.split(r'[.:]', name)[-1])
    for path in sorted(SNIPPETS.glob('*.md')):
        if path.name == 'README.md':
            continue
        text = read(path)
        m = re.match(r'---\n(.*?)\n---\n', text, re.S)
        if not m:
            errors.append(f'{path.name}: no front matter')
            continue
        meta = dict(re.findall(r'^(\w+): "(.*)"$', m[1], re.M))
        for key in REQUIRED:
            if not meta.get(key):
                errors.append(f'{path.name}: missing {key}')
        if meta.get('permission') not in PERMISSIONS:
            errors.append(f'{path.name}: permission must be one of {PERMISSIONS}')
        blocks = re.findall(r'```megalo\n(.*?)\n```', text, re.S)
        if not blocks and meta.get('permission') != 'technique only':
            errors.append(f'{path.name}: no megalo code block')
        code = re.sub(r'--.*', '', '\n'.join(blocks))
        code = re.sub(r'"[^"\n]*"', '""', code)
        for name in sorted(set(re.findall(r'\.(\w+)\(', code)) - known):
            errors.append(f'{path.name}: {name}() is not in the API index')
        pages.append((path.name, meta, text))
    if errors:
        sys.exit('\n'.join(errors))
    return pages


def put_block(path, block, before=None):
    """Replace the marked block in a file, or insert it before a heading (or at the end)."""
    start, end = '<!-- snippets:start -->', '<!-- snippets:end -->'
    block = f'{start}\n{block}\n{end}'
    text = read(path)
    if start in text:
        text = re.sub(re.escape(start) + '.*?' + re.escape(end), lambda _: block, text, flags=re.S)
    elif before:
        if text.count(before) != 1:
            sys.exit(f'{path.name}: expected one "{before.strip()}"')
        text = text.replace(before, f'\n{block}\n{before}')
    else:
        text = text.rstrip('\n') + f'\n\n{block}\n'
    write(path, text)


pages = load()
def credit(m):
    return ('Technique from ' if m['permission'] == 'technique only' else 'By ') + m['author']


items = [f"- [{m['title']}]({{}}{name}): {m['summary']} {credit(m)}." for name, m, _ in pages]
intro = ('Reusable Megalo code and techniques from the community, not part of the official documentation. '
         'Each page explains what it does, what it needs and its known limits.')

write(SNIPPETS / 'README.md', '\n'.join([
    '# Community snippets', '', intro, '', *[i.format('') for i in items], '',
    '## Adding a snippet', '',
    'Add one Markdown file here using the same front matter as the existing pages, then run `python tools/snippets.py`.',
    f"Set `permission` to `{PERMISSIONS[0]}`, `{PERMISSIONS[1]}` or `{PERMISSIONS[2]}`. Don't add someone else's code until they have agreed. `{PERMISSIONS[2]}` is for explaining their idea in your own words and code, with credit.", '']))

write(ROOT / 'llms-snippets.txt', '\n'.join([
    '# Community RVT snippets (single file)', '',
    intro + ' Each snippet starts with a `<!-- file: PATH -->` line.', '',
    *[i.format('snippets/') for i in items], '',
    *[f'<!-- file: snippets/{name} -->\n{text}' for name, _, text in pages]]))

put_block(ROOT / 'llms.txt', '\n'.join([
    '## Community snippets', '', intro + ' Single file: `llms-snippets.txt`.', '',
    *[i.format('snippets/') for i in items]]), before='\n## Example gametypes\n')

put_block(ROOT / 'README.md', '\n'.join([
    '## Community snippets', '',
    f'[`snippets/`](snippets/README.md) has {len(pages)} pages of reusable scripts and techniques from the community, each with credit and usage notes. '
    '`llms-snippets.txt` has them all in one file. They are not part of the official documentation, and the CC0 license below does not cover them: each snippet belongs to its author.']), before='\n## Sources and accuracy\n')

put_block(ROOT / 'assistant-instructions.md', '\n'.join([
    'Community snippets:',
    '- llms-snippets.txt contains reusable scripts and techniques for things the API has no function for, such as reading coordinates. Check it before writing a workaround from scratch or saying something is impossible.',
    '- Follow the usage notes on the snippet, keep its required aliases and init code, and credit its author.',
    '- These are not official documentation. If a snippet and the docs disagree about a function, trust the docs.']))

print(f'{len(pages)} snippets indexed')
