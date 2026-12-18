import os, re, json, glob, subprocess, shutil, textwrap
from urllib.parse import urljoin
from bs4 import BeautifulSoup
SITE="/home/claude/site"; BASE="https://sopitive.github.io/ReachVariantEditor/"
OUT="/home/claude/out/rvt-ai-docs"
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
api=json.load(open('/home/claude/build/api_raw.json'))
E_,T_=api['entries'],api['types']
fix={('unnamed','member','target_team'):('script/api/ns_unnamed/hud_target_player_team.html','hud_target_player_team'),
     ('player','property','money'):('script/api/player/properties/unknown_09.html','unknown_09'),
     ('player','action','get_button_press_duration'):('script/api/player/actions/get-button-time.html','get_button_time'),
     ('player','action','set_vehicle_spawning_enabled'):('script/api/player/actions/set-vehicle-spawning-enabled.html',None)}
for e in E_:
    k=(e['owner'],e['kind'],e['name'])
    if k in fix:
        p,n=fix[k]; e['page']=p
        if n: e['alias']=e['name'] if not e.get('alias') else e['alias']+', '+e['name']; e['signature']=e['signature'].replace(e['name'],n,1); e['name']=n
for n in ('hud_target_object_team','unk_14_team','unk_15_team'):
    E_.append({'name':n,'kind':'member','type':'team','read_only':True,'owner':'unnamed','owner_kind':'namespace',
               'signature':f'{n} : team (read-only)','blurb':None,'page':f'script/api/ns_unnamed/{n}.html','source':'site only'})
for e in E_:
    if not e['page']: e['note']='Documented in RVT source XML only; no page on the published site.'
# ---------- page list & order
pages=[os.path.relpath(p,SITE) for p in glob.glob(SITE+'/**/*.html',recursive=True) if '/resources/' not in p]
def order(p):
    sec=['index.html','tools.html','concepts/','script/syntax','script/','script/api/index','script/api/','editor/main_window/','editor/script_window/','editor/main_window_ff/']
    i=next((n for n,s in enumerate(sec) if p.startswith(s)),99)
    m=re.match(r'script/api/([^/.]+)',p)
    if m and p!='script/api/index.html':
        sub=p[len('script/api/'+m.group(1)):]
        return (i,m.group(1),0 if sub=='.html' else 1,sub)
    return (i,'',0 if p.endswith('index.html') else 1,p)
pages.sort(key=order)
md_path=lambda p:'docs/'+p[:-5]+'.md'
pageset=set(pages)
by_page={}
for e in E_:
    if e['page']: by_page[e['page']]=e
type_by_page={t['page']:t for t in T_ if t['page']}
# ---------- gametypes
GT=sorted(glob.glob(SITE+'/resources/commented_variants/*.txt'))
gt_src={os.path.basename(g)[:-4]:open(g,encoding='utf-8').read() for g in GT}
def strip_comments(s): return re.sub(r'--[^\n]*','',s)
gt_nc={k:strip_comments(v) for k,v in gt_src.items()}
for e in E_:
    if e['kind'] in ('action','condition'):
        names=[e['name']]+[a.strip() for a in (e.get('alias') or '').split(',') if a.strip()]
        if e['owner']=='unnamed': pat=r'(?<![\w.])(%s)\s*\('
        elif e['owner_kind']=='namespace': pat=re.escape(e['owner'])+r'\.(%s)\s*\('
        else: pat=r'\.(%s)\s*\('
        rx=re.compile(pat%'|'.join(map(re.escape,names)))
        used=sorted(k for k,v in gt_nc.items() if rx.search(v))
        e['used_in_gametypes']=used
    elif e['kind']=='member' and e['owner'] in('game','unnamed') and e['name'] not in('player','team'):
        rx=re.compile((r'game\.' if e['owner']=='game' else r'(?<![\w.])')+re.escape(e['name'])+r'(?!\w)')
        e['used_in_gametypes']=sorted(k for k,v in gt_nc.items() if rx.search(v))
pretty=lambda k:' '.join(w.upper() if w in('ctf','koth','tu') else w.capitalize() for w in k.split('_'))
# ---------- link rewriting
def rewrite(md,frm):
    def r(m):
        text,url=m.group(1),m.group(2)
        if url.startswith(BASE):
            path,_,frag=url[len(BASE):].partition('#')
            if path in pageset:
                rel=os.path.relpath(md_path(path),os.path.dirname(frm)) if frm else md_path(path)
                return f'[{text}]({rel}{"#"+frag if frag else ""})'
        return m.group(0)
    return re.sub(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\((https?://[^)\s]+)\)',r,md)
def convert(p):
    s=BeautifulSoup(open(os.path.join(SITE,p),encoding='utf-8'),'html.parser')
    m=s.find('main')
    for t in m.find_all(['script','iframe','img','video','button']): t.decompose()
    url=urljoin(BASE,p); b=s.find('base')
    lb=urljoin(url,b['href']) if b and b.get('href') else url
    for v in m.select('code var, code em, code i, code b'): v.unwrap()
    for pre in m.find_all('pre'): (pre.find('code') or pre)['class']=['megalo']
    for a in m.find_all('a',href=True):
        if not re.match(r'^(https?:|mailto:|#)',a['href']): a['href']=urljoin(lb,a['href'])
    md=subprocess.run(['pandoc','-f','html','-t','gfm-raw_html','--wrap=none'],input=str(m),capture_output=True,text=True).stdout
    md=re.sub(r'\n{3,}','\n\n',md).strip()
    h1=m.find('h1'); title=h1.get_text(' ',strip=True) if h1 else None
    return title,md
def yaml(d):
    out=['---']
    for k,v in d.items():
        if v is None or v==[] or v=='': continue
        if isinstance(v,list): out.append(f'{k}: [{", ".join(json.dumps(x) for x in v)}]')
        else: out.append(f'{k}: {json.dumps(v)}')
    return '\n'.join(out+['---'])
def section(p):
    for k,n in [('script/api/','Script API reference'),('script/','Scripting language'),('concepts/','Concepts'),('editor/main_window_ff/','Editor: Firefight window'),('editor/script_window/','Editor: script window'),('editor/main_window/','Editor: main window')]:
        if p.startswith(k): return n
    return 'Overview'
docs=[]
for p in pages:
    title,md=convert(p)
    out=md_path(p)
    e=by_page.get(p); t=type_by_page.get(p)
    if p=='concepts/game-variants.html':
        title='Commented Game Variants'
        rows='\n'.join(f'- [{pretty(k)}](../../examples/gametypes/{k}.txt) — {len(v.splitlines())} lines' for k,v in gt_src.items())
        md=f"# {title}\n\nThe published site loads these scripts with JavaScript, so they're stored here as plain-text files. They are Halo: Reach's built-in gametypes (plus a few community and Bungie-made variants), decompiled and commented by the community. Use them as worked examples of real Megalo code.\n\nSee [the gametype index](../../examples/README.md) for the script options, events and API functions each one uses.\n\n{rows}\n"
    title={'tools.html':'Tools','script/bool.html':'Booleans'}.get(p) or title or p
    md=md.replace('``` megalo\n```','').strip()
    fm={'title':title,'section':section(p),'path':out,'source_url':urljoin(BASE,p)}
    extra=''
    if e:
        fm.update({'api_kind':e['kind'],'owner':e['owner'],'signature':e['signature'],'returns':e.get('returns'),
                   'aliases':[a.strip() for a in (e.get('alias') or '').split(',') if a.strip()] or None,
                   'used_in_gametypes':e.get('used_in_gametypes')})
        extra=f"\n\n**Signature:** `{e['signature']}`  \n**Kind:** {e['kind']} on `{e['owner']}`"
        if e.get('args'): extra+='\n\n**Arguments (structured):**\n'+'\n'.join(f"- `{a['name']}`" +(f" ({a['type']})" if a['type'] else '') for a in e['args'])
        if e.get('used_in_gametypes'):
            extra+='\n\n**Used in commented gametypes:** '+', '.join(f'[{pretty(g)}]({os.path.relpath("examples/gametypes/"+g+".txt",os.path.dirname(out))})' for g in e['used_in_gametypes'])
    if t: fm.update({'api_kind':t['kind'],'name':t['name']})
    md=rewrite(md,out)
    # put signature block right after H1
    if extra:
        md=re.sub(r'^(# .*\n)',lambda m:m.group(1)+'\n'+extra.lstrip('\n')+'\n',md,count=1) if md.startswith('# ') else f'# {title}\n{extra}\n\n'+md
    elif not md.startswith('# '): md=f'# {title}\n\n'+md
    else: md=re.sub(r'^# .*',f'# {title}',md,count=1) if p in('tools.html','script/bool.html') else md
    if e and e['page']: e['doc']=out
    if t: t['doc']=out
    content=yaml(fm)+'\n\n'+md+'\n'
    os.makedirs(os.path.join(OUT,os.path.dirname(out)),exist_ok=True)
    open(os.path.join(OUT,out),'w').write(content)
    docs.append((p,out,title,fm,md))
for e in E_:
    if e['page']: e['source_url']=urljoin(BASE,e['page'])
# ---------- examples
os.makedirs(OUT+'/examples/gametypes')
for k,v in gt_src.items(): open(f'{OUT}/examples/gametypes/{k}.txt','w').write(v)
gt_info=[]
for k,v in gt_src.items():
    nc=gt_nc[k]
    opts=re.findall(r'alias\s+(\w+)\s*=\s*script_option\[(\d+)\]',v)
    events=sorted(set(re.findall(r'^\s*on\s+([a-z][\w ]*?)\s*:',nc,re.M)))
    funcs=sorted({f"{e['owner']}.{e['name']}" if e['owner']!='unnamed' else e['name'] for e in E_ if k in (e.get('used_in_gametypes') or []) and e['kind'] in('action','condition')})
    gt_info.append({'name':k,'title':pretty(k),'file':f'examples/gametypes/{k}.txt','lines':len(v.splitlines()),
        'script_options':[o[0] for o in opts],'widgets':len(set(re.findall(r'script_widget\[(\d+)\]',v))),
        'traits':len(set(re.findall(r'script_traits\[(\d+)\]',v))),'events':events,'functions_used':funcs})
lines=["# Commented gametypes (examples)","","Halo: Reach's built-in gametypes plus a few Bungie-made and community variants, decompiled and commented by the community. Each file is a complete Megalo script you can read as a worked example. They are taken from the ReachVariantTool documentation site's *Commented Game Variants* page.","","The details below were extracted automatically from each script. Function matching is by name, so a function shared by several types (for example `set_waypoint_icon`) is counted wherever that name is called.",""]
for g in gt_info:
    lines+= [f"## {g['title']}",f"File: [{g['file']}](gametypes/{g['name']}.txt) · {g['lines']} lines · {g['widgets']} HUD widgets · {g['traits']} trait sets",""]
    if g['script_options']: lines.append('Script option aliases: '+', '.join(f'`{o}`' for o in g['script_options']))
    if g['events']: lines.append('Events: '+', '.join(f'`on {x}`' for x in g['events']))
    lines.append('Functions used: '+(', '.join(f'`{f}`' for f in g['functions_used']) or '(none detected)'))
    lines.append('')
open(OUT+'/examples/README.md','w').write('\n'.join(lines))
# usage index
u=["# Which gametypes use each function","","Look up a function to find real gametype code that calls it. Matching is by name and ignores comments. See [README.md](README.md) for per-gametype details.",""]
for e in sorted([e for e in E_ if e.get('used_in_gametypes')],key=lambda e:(e['owner'],e['name'])):
    nm=f"{e['owner']}.{e['name']}" if e['owner']!='unnamed' else e['name']
    u.append(f"- `{nm}` ({e['kind']}): "+', '.join(f'[{pretty(g)}](gametypes/{g}.txt)' for g in e['used_in_gametypes']))
unused=[e for e in E_ if e['kind'] in('action','condition') and not e.get('used_in_gametypes')]
u+=["","## Functions not used in any commented gametype",""," ".join(f"`{(e['owner']+'.' if e['owner']!='unnamed' else '')+e['name']}`" for e in unused)]
open(OUT+'/examples/usage-index.md','w').write('\n'.join(u)+'\n')
# ---------- api files
os.makedirs(OUT+'/api')
for e in E_: e.pop('page',None)
for t in T_: t.pop('page',None)
json.dump({'about':'ReachVariantTool Megalo script API. Entries come from RVT source XML, cross-checked against the published docs site. "doc" is the Markdown page in this package; "signature" uses <type> for a variable of that type.',
           'types':T_,'entries':E_,'gametypes':gt_info},open(OUT+'/api/api.json','w'),indent=1,ensure_ascii=False)
q=["# Script API quick reference","","Every function, property and variable in one place: one line each with its signature, what it does and a link to the full page. Conditions belong in `if` statements; actions are statements. `<object>` means any object variable (for example `current_object`).",""]
for t in T_:
    q+=[f"## {t.get('friendly') or t['name']} (`{t['name']}`, {t['kind']})",""]
    if t.get('blurb'): q+=[t['blurb'],""]
    if t.get('doc'): q+=[f"Overview: [{t['doc']}](../{t['doc']})",""]
    for kind in ('member','property','accessor','condition','action'):
        es=[e for e in E_ if e['owner']==t['name'] and e['kind']==kind]
        if not es: continue
        q.append(f"**{kind.capitalize()}s**\n")
        for e in sorted(es,key=lambda e:e['name']):
            link=f" — [doc](../{e['doc']})" if e.get('doc') else ' — (no page; XML only)'
            q.append(f"- `{e['signature']}`" + (f" — {e['blurb']}" if e.get('blurb') else '')+link)
        q.append('')
open(OUT+'/api/quick-reference.md','w').write('\n'.join(q))
json.dump({'docs':[(p,o,t,s) for p,o,t,s,_ in [(d[0],d[1],d[2],d[3]['section'],0) for d in docs]],'gt':gt_info},open('/home/claude/build/manifest.json','w'))
print('docs',len(docs),'entries',len(E_),'gametypes',len(gt_info))
