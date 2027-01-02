#!/usr/local/bin/python3
# v8 (2027-01-01, by Claude): builds pages with 03_generate_vault_v9.py, whose summaries are checked and redrafted once. Replaces refresh_wiki_pages_v7.py, which is kept unchanged.
"""refresh_wiki_pages_v8.py - bring stale study, company and technology pages into line with the masters, without a full Phase 3.
Run Phases 1 and 2 first. Builds every page with the canonical emitters of 03_generate_vault_v9.py in a scratch folder, reusing
each page's existing summary, then compares with the live wiki. Only pages that differ are replaced. Existing pages
keep their tier (only a full Phase 3 re-ranks the top companies and technologies); pages sharing one file name are skipped.
--resummarize study:ID,entity:ID,technology:ID  pages whose facts changed: write a new summary with the local wiki model.
Dry run by default (lists the pages; no model runs); --commit backs up the old pages, then writes. Then run Phases 4, 5 and 6."""
import argparse,collections,datetime as dt,importlib.util,json,re,shutil,sys
from pathlib import Path
import pandas as pd
sys.dont_write_bytecode=True; H=Path.home(); B=H/'Archive/scripts/build'
p=argparse.ArgumentParser(); p.add_argument('--wiki',default=str(H/'Repos/kastner-aberdeen-wiki')); p.add_argument('--scratch',required=True); p.add_argument('--resummarize',default=''); p.add_argument('--commit',action='store_true'); a=p.parse_args()
sys.path.insert(0,str(B)); s=importlib.util.spec_from_file_location('p3',B/'03_generate_vault_v9.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
W=Path(a.wiki); D=W/'data'; X=Path(a.scratch); assert not X.exists() or not any(X.iterdir()),'scratch folder must be empty'
rd=lambda n:pd.read_parquet(D/f'{n}.parquet'); S,E,T,O=rd('studies'),rd('entities'),rd('technologies'),rd('observations')
for f in(E,T): f['occurrence_count']=pd.to_numeric(f['occurrence_count'],errors='coerce').fillna(0).astype(int)
S['prescience_max']=pd.to_numeric(S['prescience_max'],errors='coerce')
hi=set(S.loc[S['prescience_max'].fillna(0)>=4,'study_id']); et=set(E.sort_values('occurrence_count',ascending=False).head(200)['entity_id']); tt=set(T.sort_values('occurrence_count',ascending=False).head(150)['tech_id'])
RE=set(filter(None,a.resummarize.split(','))); BLOCK=re.compile(r'\n## Summary\n.*?(?=\n## )',re.S); real=m.add_summary; cur={}; made=[]; none=[]
def keep(body,prompt,system,allowed,cap,who):
    k=cur['key']; old=cur['old']; b=BLOCK.search(old) if old else None
    if k in RE or (not b and old is None):
        if a.commit: real(body,prompt,system,allowed,cap,who)
        made.append(k)
    elif b: body.append(b.group(0).rstrip('\n')+'\n')
    else: none.append(k)
m.add_summary=keep; diff=[]; clash=set()
for kind,df,idc,top,fn,sub in(('study',S,'study_id',hi,m.emit_study,'studies'),('entity',E,'entity_id',et,m.emit_entity,'entities'),('technology',T,'tech_id',tt,m.emit_technology,'technologies')):
    G={k:g for k,g in O.groupby(idc)}; (X/'wiki'/sub).mkdir(parents=True,exist_ok=True)
    C=collections.Counter(('study-' if kind=='study' else '')+m.slugify(i) for i in df[idc]);
    low=collections.Counter(k.lower() for k in C.elements())
    for _,r in df.iterrows():
        i=r[idc]; slug=('study-' if kind=='study' else '')+m.slugify(i); live=W/'wiki'/sub/f'{slug}.md'; key=f'{kind}:{i}'
        if low[slug.lower()]>1: clash.add(key); continue
        old=live.read_text(encoding='utf-8') if live.exists() else None; cur.update(key=key,old=old)
        t=top if old is None else ({i} if '\ntier: 1\n' in old else set())
        fn(r,G.get(i,O.iloc[0:0]),X,t,True); new=(X/'wiki'/sub/f'{slug}.md').read_text(encoding='utf-8')
        n=lambda t:re.sub(r'\n{2,}','\n\n',t or '').strip()
        if n(new)!=n(old) or key in RE: diff.append((key,live,X/'wiki'/sub/f'{slug}.md',old is None))
print('skipped, shared file name',sorted(clash)); print('pages built',len(S)+len(E)+len(T)-len(clash),'| differ',len(diff),collections.Counter(k.split(':')[0] for k,*_ in diff),'| new',[k for k,_,_,z in diff if z],'| new summaries',made,'| top-tier pages with no summary',len(none))
miss=RE-{k for k,*_ in diff}; assert not miss,miss
(X/'pages.json').write_text(json.dumps([k for k,*_ in diff],indent=0))
if not a.commit: print('DRY RUN - live wiki untouched'); sys.exit()
if m.STATS['failed']: sys.exit(f"summary failures, live wiki untouched: {m.STATS}")
bk=H/f"Archive/Claude-Only/backups/refresh_wiki_pages_v8_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for k,live,src,_ in diff:
    q=bk/live.relative_to(W); q.parent.mkdir(parents=True,exist_ok=True)
    if live.exists(): shutil.copy2(live,q)
    shutil.copyfile(src,live)
P=D/'pages_manifest.parquet'; pm=pd.read_parquet(P); shutil.copy2(P,bk/P.name); add=[dict(slug=l.stem,tier=1 if '\ntier: 1\n' in s_.read_text() else 2,type=k.split(':')[0]) for k,l,s_,_ in diff]
pm=pd.concat([pm[~pm['slug'].isin({x['slug'] for x in add})],pd.DataFrame(add)],ignore_index=True)[list(pm.columns)]; pm.to_parquet(P,index=False)
print('summaries',m.STATS,'| pages in manifest',len(pm),'| backup',bk,'\nCOMMITTED')
