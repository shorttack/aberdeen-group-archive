#!/usr/local/bin/python3
"""add_storage_study_v1.py - add the storage longitudinal study to the masters and as a public package, and correct the
title and date on the two records of Kastner's Computerworld file copy and the README credit for "midline storage".
Adds rows: 1 study, its records and links. Edits one existing row in _master_studies.csv and two in _collection_stats.csv.
No new companies, technologies, codes, scores or columns. --root SCRATCH works on a copy; --commit writes after a backup."""
import argparse,csv,datetime as dt,io,json,shutil,sys
from pathlib import Path
sys.dont_write_bytecode=True; csv.field_size_limit(10**9)
R=Path(__file__).resolve().parent.parent; W=R.parent/'Perplexity_Only/storage_study_20261223'; V=R.parent/'Kastner_Only/Memoirs, Volume 2/final'
sys.path.insert(0,str(W)); import records_storage_v1 as rec
p=argparse.ArgumentParser(); p.add_argument('--commit',action='store_true'); p.add_argument('--root'); a=p.parse_args()
if a.commit==bool(a.root): sys.exit('Give either --commit or --root SCRATCH_FOLDER')
root=R if a.commit else Path(a.root); DATE='2026-12-25'; AU='Peter S. Kastner'; i=rec.ID; s=rec.STUDY
rows=lambda f:list(csv.DictReader(open(root/f,encoding='utf-8-sig',newline='')))
F={k:f'_master_{k}.csv' for k in('studies','observations','entity_studies','tech_studies','entities','technologies','codes')}; M={k:rows(f) for k,f in F.items()}
E={r['entity_id']:r for r in M['entities']}; T={r['tech_id']:r for r in M['technologies']}; K={r['code_id']:r for r in M['codes']}
TY={'I':('topic-insight','industry-analysis'),'O':('expert-opinion','expert-opinion'),'R':('personal-recollection','oral-history')}
assert all(r['study_id']!=i for r in M['studies']),'already present'
st=dict(study_id=i,title=s['title'],author=AU,date=DATE,type='topic-analysis',subject_domain=s['dom'],methodology='industry-analysis, longitudinal-synthesis, expert-opinion',source_file=s['src'],abstract=s['abstract'],license='CC-BY-4.0',importance='high',importance_rationale=s['imp'],relevance='high',relevance_rationale=s['rel'],prescience='not-applicable',prescience_rationale='Written in 2026 with outcomes known, so not scored. The period forecasts it discusses are scored in the studies it cites.',prescience_3y_enum='',prescience_3y_rationale='',prescience_5y_enum='',prescience_5y_rationale='')
assert list(st)==list(M['studies'][0]); ob=[]
for n,(t,y,e,te,m,v,sec,cf,note) in enumerate(rec.OBS,1):
    assert (not e or e in E) and (not te or te in T),(e,te); ty,me=TY[t]
    ob.append(dict(obs_id=f'{i}-OBS-{n:03}',study_id=i,entity_id=e,tech_id=te,observation_type=ty,year_observed=y,metric_name=m,metric_value=v,confidence=cf,verification_method='ingest-extraction',methodology_code=me,source_page=sec,notes='2026 synthesis. '*(t!='R')+note,collection='',thread_tag='',section=sec,legacy_obs_id=''))
assert list(ob[0])==list(M['observations'][0])
es=sorted({o['entity_id'] for o in ob}-{''}|{'peter-s-kastner'}); ts=sorted({o['tech_id'] for o in ob}-{''})
new=dict(studies=[st],observations=ob,entity_studies=[dict(entity_id=x,study_id=i) for x in es],tech_studies=[dict(tech_id=x,study_id=i) for x in ts])
# --- corrections, prepared and checked before anything is written
PUB='A six-step recipe for adopting ILM over time'; TI=PUB+' (file copy headed Waiting for ILM?)'; OLD='Waiting for ILM?'
LEAD=f"Published by Computerworld on August 18, 2004 as {PUB} (record a-six-step-recipe-for-adopting-ilm-over-8cb71a). This is the author's file copy, headed Waiting for ILM? and dated July 29, 2004. The column "
A1="Published in Computerworld in July 2004, this advisory column "; A2="Published in Computerworld on 29 July 2004, this advisory article "
edits={}
def ed(f,pairs):
    b=edits.get(f) or (root/f).read_bytes().decode('utf-8')
    for o,n,c in pairs:
        assert b.count(o)==c,(f,o[:70],b.count(o),c); b=b.replace(o,n)
    edits[f]=b
ed(F['studies'],[(f'"computerworld-ilm-waiting-2004","{OLD}","{AU}","2004-07-29"',f'"computerworld-ilm-waiting-2004","{TI}","{AU}","2004-08-18"',1),(A1,LEAD,1)])
ed('_collection_stats.csv',[(f'"{x}","{OLD}","2004-07-29"',f'"{x}","{TI}","2004-08-18"',1) for x in('computerworld-ilm-waiting-2004','computerworld-ilm-article-15f604')])
for d,A,q in(('project-examples/maxtor-storage/computerworld-ilm-waiting-2004',A1,''),('kastner-author/computerworld-ilm-article-15f604',A2,'"')):
    ed(d+'/data/studies.csv',[(f'"{OLD}"',f'"{TI}"',1),(f'{q}2004-07-29{q}',f'{q}2004-08-18{q}',1),(A,LEAD,1)])
    ed(d+'/schema/schema_org.json',[(f'"name": "{OLD}"',f'"name": "{TI}"',1),('"2004-07-29"','"2004-08-18"',1),(A,LEAD,1)])
    ed(d+'/datapackage.json',[(f'"title": "{OLD}"',f'"title": "{TI}"',1),(A,LEAD,1)])
    ed(d+'/README.md',[('# '+OLD+'\n','# '+TI+'\n',1),('| Date | 2004-07-29 |','| Date | 2004-08-18 |',1),('(2004). '+OLD,'(2004). '+TI,1),(A,LEAD,1)])
    ed(d+'/source/original_text.md',[('# '+OLD+'\n','# '+TI+'\n',1),('publication date: 2004-07-29','publication date: 2004-08-18',1),(f'| title | {OLD} |',f'| title | {TI} |',1),('| date | 2004-07-29 |','| date | 2004-08-18 |',1),(A,LEAD,1)])
ed('README.md',[('Stephen Defranco and Kastner created "midline storage" and Hill and Kastner created "Pools of Storage" categories.','"Midline storage" came out of Aberdeen\'s 2003 work for Maxtor, where Kastner recalls Stephen DiFranco as a major contributor. The earliest known use is Aberdeen\'s survey report of May 20, 2003; the files do not show who coined it. Hill and Kastner created the "Pools of Storage" category.',1)])
L=lambda x,t:f'| {t} | `{x}` | [yes](../kastner-author/{x}/source/original_text.md) |\n'
v3='kastner-memoir/volume-3-contents.md'; sap=next(l for l in (root/v3).read_text().splitlines(True) if '`2026-kastner-sap-r3' in l); ed(v3,[(sap,L(i,s['title'])+sap,1)])
text=(V/s['src']).read_text(); d=root/'kastner-author'/i; assert not d.exists()
stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
if a.commit:
    bk=R.parent/f'Perplexity_Only/backups/add_storage_study_v1_{stamp}'
    for f in {*edits,*(F[k] for k in new)}: (bk/f).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(root/f,bk/f)
    print('backup',bk)
for f,b in edits.items(): (root/f).write_bytes(b.encode('utf-8')); print('corrected',f)
for k,v in new.items():
    f=root/F[k]; b=f.read_bytes(); assert b.endswith(b'\n'); nl='\r\n' if b.endswith(b'\r\n') else '\n'
    x=io.StringIO(newline=''); csv.DictWriter(x,list(v[0]),quoting=csv.QUOTE_ALL,lineterminator=nl).writerows(v); f.write_bytes(b+x.getvalue().encode())
    n=rows(F[k]); assert len(n)==len(M[k])+len(v); print(f'{F[k]:32}{len(M[k])} -> {len(n)}')
def dump(rs):
    b=io.StringIO(newline=''); w=csv.DictWriter(b,list(rs[0]),quoting=csv.QUOTE_ALL,lineterminator='\r\n'); w.writeheader(); w.writerows(rs); return b.getvalue()
for x in('data','schema','scripts','source'): (d/x).mkdir(parents=True)
cs=sorted({o['observation_type'] for o in ob}|{o['methodology_code'] for o in ob}); od=[c for c in ob[0] if c not in('collection','thread_tag','legacy_obs_id')]
tab=dict(studies=[st],entities=[{**{c:E[x][c] for c in('entity_id','entity_name','entity_type','sector','status','successor','years_active')},'study_id':i,'notes':''} for x in es],technologies=[{**{c:T[x][c] for c in('tech_id','tech_name','category','vendor','era','lifecycle_at_study','lifecycle_current')},'study_id':i,'notes':''} for x in ts],observations=[{c:o[c] for c in od} for o in ob],codes=[K[c] for c in cs])
for n,r in tab.items(): (d/f'data/{n}.csv').write_text(dump(r),newline='')
for n in('_raw_text.txt','original_text.md'): (d/'source'/n).write_text(text)
shutil.copy2(R/'kastner-author/2026-kastner-hp-after-minicomputer/scripts/demo_analysis.py',d/'scripts')
(d/'datapackage.json').write_text(json.dumps(dict(name=i,title=st['title'],description=st['abstract'],version='1.0.0',created=DATE,licenses=[dict(name='CC-BY-4.0',path='https://creativecommons.org/licenses/by/4.0/')],contributors=[dict(title=AU,role='author')],resources=[dict(name=n,path=f'data/{n}.csv',schema=dict(fields=[dict(name=c,type='string') for c in r[0]])) for n,r in tab.items()]),indent=2,ensure_ascii=False)+'\n')
(d/'schema/schema_org.json').write_text(json.dumps({'@context':'https://schema.org','@type':'Dataset','name':st['title'],'description':st['abstract'],'creator':{'@type':'Person','name':AU},'datePublished':DATE,'license':'https://creativecommons.org/licenses/by/4.0/','distribution':[{'@type':'DataDownload','encodingFormat':'text/csv','contentUrl':'data/observations.csv'}]},indent=2,ensure_ascii=False)+'\n')
(d/'README.md').write_text(f"# {st['title']}\n\nPeter S. Kastner, 2026. Part of the Memoirs, Volume 3 set. License: CC-BY-4.0.\n\n{st['abstract']}\n\n- **Full text:** [`source/original_text.md`](source/original_text.md)\n- **Records:** {len(ob)} curated records in [`data/observations.csv`](data/observations.csv). They are 2026 conclusions, not period forecasts, and carry no prescience score. Recollections are marked `personal-recollection`.\n")
print('package',d,len(text.split()),'words',len(ob),'records'); print('COMMITTED' if a.commit else 'DRY RUN on '+str(root))
