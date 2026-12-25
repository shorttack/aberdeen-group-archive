#!/usr/local/bin/python3
"""add_volume3_fulltext_v1.py - post the full text of the six older Volume 3 studies as public packages (Pete, 2026-12-24).

Writes kastner-author/<study>/ (records from the masters plus the final text) and marks them "yes" in
kastner-memoir/volume-3-contents.md. Masters are read, never written. In the public copy only: five retired or mistyped
study ids are corrected, and code marks that broke the SAP text's links are removed. Finals in Kastner_Only are untouched.
Dry run by default (checks everything, writes nothing); --commit writes."""
import argparse,csv,io,json,re,shutil,sys
from pathlib import Path
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parent.parent; V=R.parent/'Kastner_Only/Memoirs, Volume 2/final'; DATE='2026-12-24'; AU='Peter S. Kastner'
p=argparse.ArgumentParser(); p.add_argument('--commit',action='store_true'); a=p.parse_args()
SRC={'2026-kastner-appdev-tools-gui-cade':'appdev_tools_1988_2005_V3-final.md','2026-kastner-compaq-dell-pc-clones-split':'COMPAQ_DELL_NARRATIVE_KASTNER_v5-final.md',
 '2026-kastner-compaq-long-fall-demise':'COMPAQ_DEMISE_NARRATIVE_KASTNER_v4-final.md','2026-kastner-database-decade-rdbms':'RDBMS_NARRATIVE_KASTNER_v3.md',
 '2026-kastner-fault-tolerant-wars':'the_fault_tolerant_wars_v3_edited.md','2026-kastner-sap-r3-hana-longitudinal':'sap-r3-hana-longitudinal-study-v3.md'}
FIX={"study-1997-hewlett-packard's-strategy-to-surpa-905013":'study-1997-hewlett-packard’s-strategy-to-surpa-905013','study-linuxcare-ab95f6':'study-linuxcare-profile-1999',
 'study-2001-hp-compaq-kastner-insight1-d6dc38':'study-hp-compaq-kastner-insight1-a5a4e0','study-dec-primer-comparing-debit-credit-tests-c30cfa':'study-dec-primer-comparing-debit-credit-tests--c30cfa'}
rows=lambda f:list(csv.DictReader(open(R/f,encoding='utf-8-sig',newline='')))
M={k:rows(f'_master_{k}.csv') for k in('studies','observations','entity_studies','tech_studies','entities','technologies','codes')}
S={r['study_id']:r for r in M['studies']}; E={r['entity_id']:r for r in M['entities']}; T={r['tech_id']:r for r in M['technologies']}; K={r['code_id']:r for r in M['codes']}
def unfence(t):
    t=re.sub(r'\n[ \t]*`{1,2}[ \t]*(?=\n|$)','',t); out=[]
    for l in t.split('\n'):
        l=re.sub(r'^(\s*)``\s*(?=<a )',r'\1',l)
        if l.count('`')%2: l=re.sub(r'^(\s*(?:\d+\.\s+)?)`',r'\1',l)
        out.append(l)
    return '\n'.join(out).replace('`study_id + observation IDs in','study_id + observation IDs in').replace('carries no numbered citation.`','carries no numbered citation.')
def dump(rs,h):
    b=io.StringIO(newline=''); w=csv.DictWriter(b,h,quoting=csv.QUOTE_ALL,lineterminator='\r\n',extrasaction='ignore'); w.writeheader(); w.writerows(rs); return b.getvalue()
EC=('entity_id','entity_name','entity_type','sector','status','successor','years_active'); TC=('tech_id','tech_name','category','vendor','era','lifecycle_at_study','lifecycle_current')
ref=R/'kastner-author/2026-kastner-intel-longitudinal-776f7e/scripts/demo_analysis.py'; bad=0
for i,f in SRC.items():
    raw=(V/f).read_text(); t=raw; n=0
    for x,y in FIX.items(): n+=t.count(x); t=t.replace(x,y)
    if 'sap' in i:
        b=t; t=unfence(t); strip=lambda s:re.sub(r'[`\s]','',s); assert strip(b)==strip(t),'words changed'
        left=[l for l in t.split('\n') if l.count('`')%2]
        print('  unpaired code marks left:',len(left),left[:3])
    cited=set(re.findall(r'`(?:study-)?([^`\s]*(?:-[0-9a-f]{5,6}|-\d{4}))`',t)); miss=sorted(c for c in cited if c not in S and not re.match(r'\d{4}-\d\d',c)); print(' ',len(cited),'study ids cited; not in masters:',miss); bad+=len(miss)
    st=S[i]; ob=[o for o in M['observations'] if o['study_id']==i]; od=[c for c in ob[0] if c not in('collection','thread_tag','legacy_obs_id')]
    es=[r['entity_id'] for r in M['entity_studies'] if r['study_id']==i]; ts=[r['tech_id'] for r in M['tech_studies'] if r['study_id']==i]
    cs=sorted(({o['observation_type'] for o in ob}|{o['methodology_code'] for o in ob})&set(K))
    tab=dict(studies=[st],entities=[{**{c:E[x][c] for c in EC},'study_id':i,'notes':''} for x in es],technologies=[{**{c:T[x][c] for c in TC},'study_id':i,'notes':''} for x in ts],observations=[{c:o[c] for c in od} for o in ob],codes=[K[c] for c in cs])
    d=R/'kastner-author'/i; assert not d.exists(),d
    print(f"{i}: {f}, {len(t.split())} words, {n} ids corrected, {len(ob)} records, {len(es)} companies, {len(ts)} technologies")
    if not a.commit: continue
    for x in('data','schema','scripts','source'): (d/x).mkdir(parents=True)
    head={'entities':[*EC,'study_id','notes'],'technologies':[*TC,'study_id','notes'],'codes':list(M['codes'][0])}
    H={k:list(r[0]) if r else head[k] for k,r in tab.items()}
    for k,r in tab.items(): (d/f'data/{k}.csv').write_text(dump(r,H[k]),newline='')
    for x in('_raw_text.txt','original_text.md'): (d/'source'/x).write_text(t)
    shutil.copy2(ref,d/'scripts'); lic='https://creativecommons.org/licenses/by/4.0/'
    (d/'datapackage.json').write_text(json.dumps(dict(name=i,title=st['title'],description=st['abstract'],version='1.0.0',created=DATE,licenses=[dict(name='CC-BY-4.0',path=lic)],contributors=[dict(title=AU,role='author')],resources=[dict(name=k,path=f'data/{k}.csv',schema=dict(fields=[dict(name=c,type='string') for c in H[k]])) for k in tab]),indent=2,ensure_ascii=False)+'\n')
    (d/'schema/schema_org.json').write_text(json.dumps({'@context':'https://schema.org','@type':'Dataset','name':st['title'],'description':st['abstract'],'creator':{'@type':'Person','name':AU},'datePublished':st['date'],'license':lic,'distribution':[{'@type':'DataDownload','encodingFormat':'text/csv','contentUrl':'data/observations.csv'}]},indent=2,ensure_ascii=False)+'\n')
    (d/'README.md').write_text(f"# {st['title']}\n\nPeter S. Kastner, 2026. Part of the Memoirs, Volume 3 set. License: CC-BY-4.0.\n\n{st['abstract']}\n\n- **Full text:** [`source/original_text.md`](source/original_text.md), from `{f}`\n- **Records:** {len(ob)} curated records in [`data/observations.csv`](data/observations.csv), copied from the archive masters on {DATE}.\n")
c=R/'kastner-memoir/volume-3-contents.md'; s=c.read_text()
for i in SRC:
    x=f'| `{i}` | not yet; records only |'; assert s.count(x)==1,i; s=s.replace(x,f'| `{i}` | [yes](../kastner-author/{i}/source/original_text.md) |')
if a.commit: c.write_text(s)
print('COMMITTED' if a.commit else 'DRY RUN, nothing written',f'({bad} ids to look at)')
