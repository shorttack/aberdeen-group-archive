#!/usr/local/bin/python3
"""retire_wiki_pages_v1.py - move the 1,053 wiki pages Pete approved on 2026-12-26 to the Trash.
1. Repoints links in the remaining pages to each retired page's replacement; displayed words stay the same. A link with no replacement becomes plain text.
2. Moves the pages to ~/.Trash/<folder>, keeping their folders, and drops them from data/pages_manifest.parquet.
The page list is the reviewed Markdown file. Stops if any page on it has a master record. Dry run by default; --commit backs up edited files first.
Then run write_wiki_redirects_v1.py and Phases 4, 5 and 6."""
import csv,datetime as dt,re,shutil,sys
from pathlib import Path
import pandas as pd
csv.field_size_limit(10**9); H=Path.home(); A=Path(__file__).resolve().parents[1]; R=H/'Repos/kastner-aberdeen-wiki'; W=R/'wiki'
LIST=H/'Archive/Perplexity_Only/retired_pages_20261226/RETIRED_WIKI_PAGES_v1.md'; KEEP='study-aberdeen-1991-robbins-atm-future'
sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.strip().lower()).strip('-') or 'untitled'
FOL={'Group 1':'studies','Group 2':'entities','Group 3':'technologies'}; pg={}; cur=None
for l in LIST.read_text().splitlines():
    if l.startswith('## '): cur=l[3:10]; continue
    c=[x.strip() for x in l.strip('|').split('|')]
    if cur in FOL and l.startswith('| `'): pg[(FOL[cur],c[0].strip('`'))]=c[-1].strip('`')
    elif cur in('Group 4','Group 5') and re.match(r'\| (studies|entities|technologies) \|',l): pg[(c[0],c[1].strip('`'))]=''
assert len(pg)==1053 and not any(k[1]==KEEP for k in pg),len(pg)
for f,m,k,p in(('studies','_master_studies.csv','study_id','study-'),('entities','_master_entities.csv','entity_id',''),('technologies','_master_technologies.csv','tech_id','')):
    live={p+sl(r[k]) for r in csv.DictReader(open(A/m,encoding='utf-8-sig',newline=''))}; bad=[x for g,x in pg if g==f and x.lower() in live]; assert not bad,bad
paths={k:W/k[0]/f'{k[1]}.md' for k in pg}; assert all(p.exists() for p in paths.values())
for (f,_),t in pg.items(): assert not t or (W/f/f'{t}.md').exists() and (f,t) not in pg,(f,t)
stay={x.stem.lower() for x in W.rglob('*.md') if x not in set(paths.values())}; to={}
for (f,x),t in pg.items():
    if x.lower() in stay: continue
    assert to.get(x.lower(),t)==t or not t or not to[x.lower()],x; to[x.lower()]=t or to.get(x.lower(),'')
    if f=='studies' and x[6:].lower() not in stay: to[x[6:].lower()]=t
LK=re.compile(r'\[\[([^\]|#]+)(#[^\]|]*)?(?:\\?\|([^\]]*))?\]\]'); edits={}; n=[0,0]
for x in sorted(W.rglob('*.md')):
    if x in set(paths.values()): continue
    b=x.read_bytes().decode('utf-8','surrogateescape'); log=[]
    def sub(m):
        k=m[1].strip().split('/')[-1].lower()
        if k not in to: return m[0]
        w=m[3] or m[1]; new=f'[[{to[k]}{m[2] or ""}|{w}]]' if to[k] else w; n[0 if to[k] else 1]+=1; log.append(f'{m[0]} -> {new}'); return new
    c=LK.sub(sub,b)
    if c!=b: edits[x]=c; print(x.relative_to(W)); [print('   ',z) for z in log]
print(f'pages to move {len(pg)} | files edited {len(edits)} | links repointed {n[0]} | links turned to plain text {n[1]}')
P=R/'data/pages_manifest.parquet'; pm=pd.read_parquet(P); T={'studies':'study','entities':'entity','technologies':'technology'}; gone={(T[f],x) for f,x in pg}
q=pm[[(a,b) not in gone for a,b in zip(pm['type'],pm['slug'])]]; print('manifest rows',len(pm),'->',len(q),'| wiki pages',sum(1 for _ in W.rglob('*.md')))
if '--commit' not in sys.argv: print('DRY RUN - nothing written'); sys.exit()
s=f'{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}'; bk=H/f'Archive/Perplexity_Only/backups/retire_wiki_pages_v1_{s}'; tr=H/f'.Trash/retired_wiki_pages_{s}'
for x in [*edits,P]: d=bk/x.relative_to(R); d.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(x,d)
for f in T: (tr/f).mkdir(parents=True)
for x,c in edits.items(): x.write_bytes(c.encode('utf-8','surrogateescape'))
for (f,x),p in paths.items(): shutil.move(str(p),str(tr/f/p.name))
q.to_parquet(P,index=False); print('moved',sum(1 for _ in tr.rglob('*.md')),'to',tr,'| wiki pages now',sum(1 for _ in W.rglob('*.md')),'| backup',bk,'\nCOMMITTED')
