#!/usr/local/bin/python3
"""add_volume3_studies_v1.py - add the HP and ERP longitudinal studies to the masters and as public packages.
Appends rows only: 2 studies, their records, and study links. No new companies, technologies, codes, scores or columns.
Dry run by default: works on a scratch copy given by --root. --commit writes the real masters after a backup."""
import argparse,csv,datetime as dt,io,json,re,shutil,sys
from pathlib import Path
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parent.parent; W=R.parent/'Perplexity_Only/vol3_integration_20261224'; V=R.parent/'Kastner_Only/Memoirs, Volume 2/final'
sys.path.insert(0,str(W)); import records_v1 as rec
p=argparse.ArgumentParser(); p.add_argument('--commit',action='store_true'); p.add_argument('--root'); a=p.parse_args()
if a.commit==bool(a.root): sys.exit('Give either --commit or --root SCRATCH_FOLDER')
root=R if a.commit else Path(a.root); DATE='2026-12-24'; AU='Peter S. Kastner'
rows=lambda f:list(csv.DictReader(open(root/f,encoding='utf-8-sig',newline='')))
F={k:f'_master_{k}.csv' for k in('studies','observations','entity_studies','tech_studies','entities','technologies','codes')}; M={k:rows(f) for k,f in F.items()}
E={r['entity_id']:r for r in M['entities']}; T={r['tech_id']:r for r in M['technologies']}; K={r['code_id']:r for r in M['codes']}
TY={'I':('topic-insight','industry-analysis'),'O':('expert-opinion','expert-opinion'),'R':('personal-recollection','oral-history')}
new={k:[] for k in('studies','observations','entity_studies','tech_studies')}; pk={}
for key,obs in(('HP',rec.HP),('ERP',rec.ERP)):
    s=rec.STUDIES[key]; i=s['id']; assert all(r['study_id']!=i for r in M['studies']),i+' already present'
    st=dict(study_id=i,title=s['title'],author=AU,date=DATE,type='topic-analysis',subject_domain=s['dom'],methodology='industry-analysis, longitudinal-synthesis, expert-opinion',source_file=s['src'],abstract=s['abstract'],license='CC-BY-4.0',importance='high',importance_rationale=s['imp'],relevance='high',relevance_rationale=s['rel'],prescience='not-applicable',prescience_rationale='Written in 2026 with outcomes known, so not scored. The period forecasts it discusses are scored in the studies it cites.',prescience_3y_enum='',prescience_3y_rationale='',prescience_5y_enum='',prescience_5y_rationale='')
    assert list(st)==list(M['studies'][0]); new['studies'].append(st); ob=[]
    for n,(t,y,e,te,m,v,sec,cf,note) in enumerate(obs,1):
        assert e in E and (not te or te in T),(e,te); ty,me=TY[t]
        ob.append(dict(obs_id=f'{i}-OBS-{n:03}',study_id=i,entity_id=e,tech_id=te,observation_type=ty,year_observed=y,metric_name=m,metric_value=v,confidence=cf,verification_method='ingest-extraction',methodology_code=me,source_page=sec,notes='2026 synthesis. '*(t!='R')+note,collection='',thread_tag='',section=sec,legacy_obs_id=''))
    assert list(ob[0])==list(M['observations'][0]); new['observations']+=ob
    es=sorted({o['entity_id'] for o in ob}|{'peter-s-kastner'}); ts=sorted({o['tech_id'] for o in ob}-{''}); new['entity_studies']+=[dict(entity_id=x,study_id=i) for x in es]; new['tech_studies']+=[dict(tech_id=x,study_id=i) for x in ts]
    pk[i]=(st,ob,es,ts,s)
def dump(rs,h):
    b=io.StringIO(newline=''); w=csv.DictWriter(b,h,quoting=csv.QUOTE_ALL,lineterminator='\r\n'); w.writeheader(); w.writerows(rs); return b.getvalue()
stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
if a.commit:
    bk=R.parent/f'Perplexity_Only/backups/add_volume3_studies_v1_{stamp}'; bk.mkdir(parents=True); [shutil.copy2(root/F[k],bk) for k in new]; print('backup',bk)
for k,v in new.items():
    f=root/F[k]; b=f.read_bytes(); nl=b'\r\n' if b.rstrip(b'\r\n')!=b and b.endswith(b'\r\n') else b'\n'; assert b.endswith(b'\n')
    x=io.StringIO(newline=''); csv.DictWriter(x,list(v[0]),quoting=csv.QUOTE_ALL,lineterminator=nl.decode()).writerows(v); f.write_bytes(b+x.getvalue().encode())  # append only: old bytes untouched
    print(f'{F[k]:32}{len(M[k])} -> {len(rows(F[k]))}')
ref=R/'kastner-author/2026-kastner-intel-longitudinal-776f7e'
for i,(st,ob,es,ts,s) in pk.items():
    src=(V/s['src']) if (V/s['src']).exists() else W/s['src']; text=src.read_text(); d=root/'kastner-author'/i; [(d/x).mkdir(parents=True) for x in('data','schema','scripts','source')]
    if a.commit and not (V/s['src']).exists(): shutil.copy2(src,V/s['src'])
    cs=sorted({o['observation_type'] for o in ob}|{o['methodology_code'] for o in ob}); od=[c for c in ob[0] if c not in('collection','thread_tag','legacy_obs_id')]
    tab=dict(studies=[st],entities=[{**{c:E[x][c] for c in('entity_id','entity_name','entity_type','sector','status','successor','years_active')},'study_id':i,'notes':''} for x in es],technologies=[{**{c:T[x][c] for c in('tech_id','tech_name','category','vendor','era','lifecycle_at_study','lifecycle_current')},'study_id':i,'notes':''} for x in ts],observations=[{c:o[c] for c in od} for o in ob],codes=[K[c] for c in cs])
    for n,r in tab.items(): (d/f'data/{n}.csv').write_text(dump(r,list(r[0])),newline='')
    for n in('_raw_text.txt','original_text.md'): (d/'source'/n).write_text(text)
    shutil.copy2(ref/'scripts/demo_analysis.py',d/'scripts')
    (d/'datapackage.json').write_text(json.dumps(dict(name=i,title=st['title'],description=st['abstract'],version='1.0.0',created=DATE,licenses=[dict(name='CC-BY-4.0',path='https://creativecommons.org/licenses/by/4.0/')],contributors=[dict(title=AU,role='author')],resources=[dict(name=n,path=f'data/{n}.csv',schema=dict(fields=[dict(name=c,type='string') for c in r[0]])) for n,r in tab.items()]),indent=2,ensure_ascii=False)+'\n')
    (d/'schema/schema_org.json').write_text(json.dumps({'@context':'https://schema.org','@type':'Dataset','name':st['title'],'description':st['abstract'],'creator':{'@type':'Person','name':AU},'datePublished':DATE,'license':'https://creativecommons.org/licenses/by/4.0/','distribution':[{'@type':'DataDownload','encodingFormat':'text/csv','contentUrl':'data/observations.csv'}]},indent=2,ensure_ascii=False)+'\n')
    (d/'README.md').write_text(f"# {st['title']}\n\nPeter S. Kastner, 2026. Part of the Memoirs, Volume 3 set. License: CC-BY-4.0.\n\n{st['abstract']}\n\n- **Full text:** [`source/original_text.md`](source/original_text.md)\n- **Records:** {len(ob)} curated records in [`data/observations.csv`](data/observations.csv). They are 2026 conclusions, not period forecasts, and carry no prescience score. Recollections are marked `personal-recollection`.\n")
    print('package',d,len(text.split()),'words',len(ob),'records')
v3=root/'kastner-memoir'; v3.mkdir(exist_ok=True); f=v3/'volume-3-contents.md'; assert not f.exists()
S={r['study_id']:r for r in rows(F['studies'])}
ids=['2026-kastner-appdev-tools-gui-cade','2026-kastner-compaq-dell-pc-clones-split','2026-kastner-compaq-long-fall-demise','2026-kastner-database-decade-rdbms','2026-kastner-fault-tolerant-wars','2026-kastner-sap-r3-hana-longitudinal',*pk]
f.write_text('# Memoirs, Volume 3: contents\n\nThe 2026 longitudinal studies by Peter S. Kastner that make up Volume 3. Chapter order is not set; they are listed by study ID.\n\n| Study | Archive ID | Full text here |\n|---|---|---|\n'+''.join(f"| {S[i]['title']} | `{i}` | {'[yes](../kastner-author/'+i+'/source/original_text.md)' if i in pk else 'not yet; records only'} |\n" for i in sorted(ids)))
if a.commit:
    m=R/'kastner-memoir/README.md'; t=m.read_text(); x='- `volume-2-*` — The first Volume 2 chapters.\n'; assert x in t; m.write_text(t.replace(x,x+'- `volume-3-contents.md` — The longitudinal studies that make up Volume 3, with links.\n'))
print('COMMITTED' if a.commit else 'DRY RUN on '+str(root))
