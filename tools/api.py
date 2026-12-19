import re, os, json, glob, html
import xml.etree.ElementTree as ET
SRC="/home/claude/cobb/native/src/ReachVariantTool/docs/working - help docs/script/api"
SITE="/home/claude/cobbpages"
def load(f):
    t=open(f,encoding='utf-8').read()
    t=re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;|#)(\w+);',lambda m: html.unescape('&'+m.group(1)+';') if html.unescape('&'+m.group(1)+';')!='&'+m.group(1)+';' else m.group(0),t)
    return ET.fromstring(t.encode())
def txt(el):
    if el is None: return None
    s=' '.join(''.join(el.itertext()).split())
    return s or None
def code(el):
    if el is None: return None
    import textwrap
    return textwrap.dedent(''.join(el.itertext())).strip('\n') or None
def page(*cands):
    for c in cands:
        if c and os.path.exists(os.path.join(SITE,c)): return c
    return None
def args(m):
    out=[]
    a=m.find('args')
    if a is not None:
        for x in a.findall('arg'):
            out.append({'name':x.get('name'),'type':x.get('type'),'description':txt(x)})
    return out
def sig(owner,name,kind,ar,ret,is_ns):
    prefix = '' if owner in ('unnamed',) else (owner+'.' if is_ns else f'<{owner}>.')
    a=', '.join(f"{x['name']}" + (f": {x['type']}" if x['type'] else '') for x in ar)
    s=f"{prefix}{name}({a})"
    if ret: s+=f" -> {ret}"
    return s
entries=[]; types=[]
for f in sorted(glob.glob(SRC+'/*.xml')):
    stem=os.path.basename(f)[:-4]
    if stem=='index': continue
    try: r=load(f)
    except Exception as e: print('ERR',f,e); continue
    if r.tag not in ('script-type','script-namespace'): continue
    is_ns = r.tag=='script-namespace'
    owner = r.get('name')
    tpage = page(f'script/api/{stem}.html')
    types.append({'name':owner,'kind':'namespace' if is_ns else 'type','friendly':txt(r.find('friendly')),
                  'blurb':txt(r.find('blurb')),'is_variable':r.get('is-variable'),
                  'scope':dict(r.find('scope').attrib) if r.find('scope') is not None else None,'page':tpage})
    def add(e,cands):
        e['owner']=owner; e['owner_kind']='namespace' if is_ns else 'type'
        e['page']=page(*cands); entries.append(e)
    for p in r.iter('property'):
        n=p.get('name')
        add({'name':n,'kind':'property','type':p.get('type'),'read_only':p.get('read-only')=='true','indexed':p.get('indexed')=='true',
             'blurb':txt(p.find('blurb')),'signature':(f"{owner}.{n}" if is_ns else f"<{owner}>.{n}")+('[n]' if p.get('indexed')=='true' else '')+f" : {p.get('type')}"+(' (read-only)' if p.get('read-only')=='true' else '')},
            [f'script/api/{stem}/properties/{n}.html'])
    for p in r.iter('accessor'):
        n=p.get('name')
        add({'name':n,'kind':'accessor','type':p.get('type'),'blurb':txt(p.find('blurb')),
             'signature':f"<{owner}>.{n} : {p.get('type')}"},[f'script/api/{stem}/accessors/{n}.html'])
    for p in r.iter('member'):
        n=p.get('name'); n2=p.get('name2')
        pre='' if owner=='unnamed' else owner+'.'
        add({'name':n,'alias':n2,'kind':'member','type':p.get('type'),'read_only':p.get('read-only')=='true','indexed':p.get('indexed')=='true',
             'transient':p.get('transient')=='true','none_value':p.get('none')=='true','blurb':txt(p.find('blurb')),
             'signature':f"{pre}{n}"+('[n]' if p.get('indexed')=='true' else '')+f" : {p.get('type')}"+(' (read-only)' if p.get('read-only')=='true' else '')},
            [f'script/api/{stem}/{n}.html',f'script/api/{stem}/{n2}.html' if n2 else None])
    for kind in ('conditions','actions'):
        for sec in r.iter(kind):
            for m in sec.findall('method'):
                n=m.get('name'); n2=m.get('name2'); ov=m.get('overload-id'); ar=args(m)
                rel=[{'name':x.get('name'),'type':x.get('type'),'context':x.get('context')} for x in m.findall('related')]
                add({'name':n,'alias':n2,'kind':kind[:-1],'opcode_id':m.get('id'),'overload':m.get('overload-name'),
                     'returns':m.get('returns'),'args':ar,'blurb':txt(m.find('blurb')),'example':code(m.find('example')),
                     'related':rel or None,'signature':sig(owner,n,kind,ar,m.get('returns'),is_ns)+(' [condition: use in `if`]' if kind=='conditions' else '')},
                    [f'script/api/{stem}/{kind}/{n}'+(f'__{ov}' if ov else '')+'.html',f'script/api/{stem}/{kind}/{n2}.html' if n2 else None,
                     f'script/api/{stem}/{kind}/{n}.html'])
# pages on site not matched
sitepages={os.path.relpath(p,SITE) for p in glob.glob(SITE+'/script/api/**/*.html',recursive=True)}
matched={e['page'] for e in entries}|{t['page'] for t in types}
print('entries',len(entries),'types',len(types),'missing page',[ (e['owner'],e['kind'],e['name']) for e in entries if not e['page']])
print('site api pages without xml entry',sorted(sitepages-matched))
json.dump({'types':types,'entries':entries},open('/home/claude/build/api_raw.json','w'),indent=1)
