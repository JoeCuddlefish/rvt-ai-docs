"""Re-index examples/gametypes/ after adding a community gametype.

Run from anywhere: python tools/gametypes.py
Put the script in examples/gametypes/<name>.txt and add it to COMMUNITY below first.
Uses the same matching rules as build.py, but works on this repository directly.
"""
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Gametypes that don't come from the Commented Game Variants page.
COMMUNITY = {
    'forge_race': {
        'author': 'Sofasleeper5',
        'about': 'Players take turns buying objects to build a track and racing on it.',
    },
    'pictionary': {
        'author': 'Sofasleeper5',
        'about': 'One player draws by shooting blocks, and the others stand in the zone with the right answer.',
    },
    'prop_hunt_revamped': {
        'author': 'Sofasleeper5',
        'about': 'Props disguise themselves as the nearest Forge object and score by staying close to hunters.',
    },
    'quarantine': {
        'author': 'Gamergotten',
        'about': 'Co-op survival against scripted zombies, with buyable doors, weapons and a store.',
    },
    'run_from_joe': {
        'author': 'EliteCuddlefish',
        'about': 'A checkpoint chase where falling behind Joe is fatal.',
    },
}


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def write(path, text):
    if not (ROOT / path).exists() or read(path) != text:
        (ROOT / path).write_text(text, encoding='utf-8', newline='\n')


def pretty(k):
    return ' '.join(w.upper() if w in ('ctf', 'koth', 'tu') else w.capitalize() for w in k.split('_'))


def full_name(e):
    return e['name'] if e['owner'] == 'unnamed' else f"{e['owner']}.{e['name']}"


src = {p.stem: p.read_text(encoding='utf-8') for p in sorted((ROOT / 'examples/gametypes').glob('*.txt'))}
code = {k: re.sub(r'--[^\n]*', '', v) for k, v in src.items()}
community = {k: v for k, v in COMMUNITY.items() if k in src}
api = json.loads(read('api/api.json'))
entries = api['entries']

# ---------- which gametypes use each entry
for e in entries:
    if e['kind'] in ('action', 'condition'):
        names = [e['name']] + [a.strip() for a in (e.get('alias') or '').split(',') if a.strip()]
        if e['owner'] == 'unnamed':
            pat = r'(?<![\w.])(%s)\s*\('
        elif e['owner_kind'] == 'namespace':
            pat = re.escape(e['owner']) + r'\.(%s)\s*\('
        else:
            pat = r'\.(%s)\s*\('
        rx = re.compile(pat % '|'.join(map(re.escape, names)))
    elif e['kind'] == 'member' and e['owner'] in ('game', 'unnamed') and e['name'] not in ('player', 'team'):
        rx = re.compile((r'game\.' if e['owner'] == 'game' else r'(?<![\w.])') + re.escape(e['name']) + r'(?!\w)')
    else:
        continue
    e['used_in_gametypes'] = sorted(k for k, v in code.items() if rx.search(v))

# ---------- per-gametype summary
info = []
for k, v in src.items():
    g = {
        'name': k, 'title': pretty(k), 'file': f'examples/gametypes/{k}.txt', 'lines': len(v.splitlines()),
        'script_options': [o[0] for o in re.findall(r'alias\s+(\w+)\s*=\s*script_option\[(\d+)\]', v)],
        'widgets': len(set(re.findall(r'script_widget\[(\d+)\]', v))),
        'traits': len(set(re.findall(r'script_traits\[(\d+)\]', v))),
        'events': sorted(set(re.findall(r'^\s*on\s+([a-z][\w ]*?)\s*:', code[k], re.M))),
        'functions_used': sorted({full_name(e) for e in entries
                                  if e['kind'] in ('action', 'condition') and k in (e.get('used_in_gametypes') or [])}),
    }
    if k in community:
        g['author'] = community[k]['author']
    info.append(g)
api['gametypes'] = info
write('api/api.json', json.dumps(api, indent=1, ensure_ascii=False))

# ---------- API pages
for doc, e in {e['doc']: e for e in entries if e.get('doc')}.items():
    used = e.get('used_in_gametypes')
    if not used:
        continue
    text = read(doc)
    head, body = re.match(r'(---\n.*?\n)(---\n.*)', text, re.S).groups()
    head = re.sub(r'^used_in_gametypes:.*\n', '', head, flags=re.M) + f'used_in_gametypes: {json.dumps(used)}\n'
    links = ', '.join(f"[{pretty(g)}]({os.path.relpath(f'examples/gametypes/{g}.txt', os.path.dirname(doc)).replace(os.sep, '/')})" for g in used)
    body, n = re.subn(
        r'(\*\*Kind:\*\* [^\n]*(?:\n\n\*\*Arguments \(structured\):\*\*(?:\n- [^\n]*)+)?)(?:\n\n\*\*Used in commented gametypes:\*\*[^\n]*)?',
        lambda m: m.group(1) + '\n\n**Used in commented gametypes:** ' + links, body, count=1)
    assert n == 1, doc
    write(doc, head + body)

# ---------- examples/
old = read('examples/README.md')
lines = [re.sub(r'\n\n<!-- community -->.*', '', old[:old.index('\n\nThe details below')], flags=re.S)]
if community:
    lines += ['', '<!-- community -->', 'These were added from the community and are not on that page. They are shared with their authors\' permission and belong to them, and the CC0 license does not cover them:', '']
    lines += [f"- [{pretty(k)}](gametypes/{k}.txt), by {c['author']}: {c['about']}" for k, c in sorted(community.items())]
lines += ['', re.search(r'The details below[^\n]*', old).group(0), '']
for g in info:
    by = f" · by {g['author']}" if 'author' in g else ''
    lines += [f"## {g['title']}", f"File: [{g['file']}](gametypes/{g['name']}.txt) · {g['lines']} lines · {g['widgets']} HUD widgets · {g['traits']} trait sets{by}", '']
    if g['script_options']:
        lines.append('Script option aliases: ' + ', '.join(f'`{o}`' for o in g['script_options']))
    if g['events']:
        lines.append('Events: ' + ', '.join(f'`on {x}`' for x in g['events']))
    lines += ['Functions used: ' + (', '.join(f'`{f}`' for f in g['functions_used']) or '(none detected)'), '']
write('examples/README.md', '\n'.join(lines))

u = read('examples/usage-index.md').split('\n')[:4]
for e in sorted((e for e in entries if e.get('used_in_gametypes')), key=lambda e: (e['owner'], e['name'])):
    u.append(f"- `{full_name(e)}` ({e['kind']}): " + ', '.join(f'[{pretty(g)}](gametypes/{g}.txt)' for g in e['used_in_gametypes']))
unused = [e for e in entries if e['kind'] in ('action', 'condition') and not e.get('used_in_gametypes')]
u += ['', '## Functions not used in any commented gametype', '', ' '.join(f'`{full_name(e)}`' for e in unused)]
write('examples/usage-index.md', '\n'.join(u) + '\n')

# ---------- lists and counts in other files
def credit(g):
    return f", by {g['author']}" if 'author' in g else ''


page = 'docs/concepts/game-variants.md'
rows = '\n'.join(f"- [{g['title']}](../../{g['file']}) — {g['lines']} lines{credit(g)}" for g in info)
write(page, re.sub(r'(?:^- \[[^\n]*\n)+', lambda _: rows + '\n', read(page), count=1, flags=re.M))

rows = '\n'.join(f"- [{g['title']}]({g['file']}): {g['lines']} lines{credit(g)}" for g in info)
write('llms.txt', re.sub(r'(\n## Example gametypes\n\n)(?:- [^\n]*\n)+', lambda m: m.group(1) + rows + '\n', read('llms.txt')))
for f in ('README.md', 'llms.txt', 'assistant-instructions.md'):
    write(f, re.sub(r'\b\d+(?= (?:complete, commented|commented gametype|complete example))', str(len(info)), read(f)))

# ---------- single-file versions
parts = re.split(r'(\n<!-- file: [^\n]* -->\n)', read('llms-full.txt'))
for i in range(1, len(parts), 2):
    path = re.search(r'file: (\S+)', parts[i]).group(1)
    parts[i + 1] = read(path).strip() + '\n' + ('\n' if i + 2 < len(parts) else '')
write('llms-full.txt', ''.join(parts))

out = ['# ReachVariantTool commented gametypes (single file)', '',
       f'{len(info)} complete, commented Megalo scripts for Halo: Reach gametypes. Each script starts with a `<!-- file: PATH -->` line. A summary of each one (script options, events, functions used) comes first.', '']
for f in ('examples/README.md', 'examples/usage-index.md'):
    out.append(f'\n<!-- file: {f} -->\n' + read(f))
for g in info:
    out.append(f"\n<!-- file: {g['file']} -->\n## {g['title']}\n\n```megalo\n{src[g['name']].rstrip()}\n```\n")
write('llms-gametypes.txt', '\n'.join(out))

print(f'{len(info)} gametypes indexed, {len(community)} from the community')
