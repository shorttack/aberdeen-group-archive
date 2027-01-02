#!/usr/local/bin/python3
# v3 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces retire_wiki_pages_v2.py, which is kept unchanged.
"""retire_wiki_pages_v3.py - move wiki pages of merged records to the Trash.
General form of v1: the page list comes from alias-maps/ (every retired company, person, technology and study id), not a reviewed file.
A page is retired only if its id is in an alias map and no live master record has that page name.
1. Repoints links in the remaining pages to the replacement; displayed words stay the same. 2. Moves the pages to ~/.Trash and drops them from data/pages_manifest.parquet.
Dry run by default; --commit backs up edited files first. Then run write_wiki_redirects_v2.py and Phases 4, 5 and 6."""
import csv,datetime as dt,re,shutil,sys
from pathlib import Path
import pandas as pd
csv.field_size_limit(10**9); H=Path.home(); A=Path(__file__).resolve().parents[1]; R=H/'Repos/kastner-aberdeen-wiki'; W=R/'wiki'
import glob
sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.strip().lower()).strip('-') or 'untitled'; rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8-sig',newline=''))); pg={}
for f,m,k,p,g in(('studies','_master_studies.csv','study_id','study-','study'),('entities','_master_entities.csv','entity_id','','entity'),('technologies','_master_technologies.csv','tech_id','','tech')):
    live={p+sl(r[k]) for r in rd(A/m)}; mp={}
    for x in sorted(glob.glob(str(A/f'alias-maps/{g}_alias_map_*.csv'))):
        for r in rd(x):
            if 'old_study_id' in r: mp[r['old_study_id']]=r['kept_study_id']
            elif r.get('disposition')=='MERGE_INTO': al=next(z for z in r if z.startswith('alias_') and z.endswith('_id')); mp[r[al]]=r[al.replace('alias','canonical')]
    for o in mp:
        t=mp[o]
        for _ in range(9): t=mp.get(t,t)
        o2,t2=p+sl(o),p+sl(t)
        if o2 not in live and (W/f/f'{o2}.md').exists(): pg[(f,o2)]=t2 if t2 in live else ''
print('pages of retired ids still in the wiki',{f:sum(k[0]==f for k in pg) for f in('studies','entities','technologies')}); [print('  ',k[1],'->',t or '(none)') for k,t in pg.items()]
if not pg: sys.exit()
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
s=f'{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}'; bk=H/f'Archive/Claude-Only/backups/retire_wiki_pages_v3_{s}'; tr=H/f'.Trash/retired_wiki_pages_{s}'
for x in [*edits,P]: d=bk/x.relative_to(R); d.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(x,d)
for f in T: (tr/f).mkdir(parents=True)
for x,c in edits.items(): x.write_bytes(c.encode('utf-8','surrogateescape'))
for (f,x),p in paths.items(): shutil.move(str(p),str(tr/f/p.name))
q.to_parquet(P,index=False); print('moved',sum(1 for _ in tr.rglob('*.md')),'to',tr,'| wiki pages now',sum(1 for _ in W.rglob('*.md')),'| backup',bk,'\nCOMMITTED')
