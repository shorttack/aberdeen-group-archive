#!/usr/local/bin/python3
"""Three corrections approved by Pete Kastner 2026-12-26. Dry run by default; --commit writes.
1. crossroads-platform: folded into IBM, not webMethods.
2. Volume 1 ch.10 package file OBS-027: match the master (2026, not 1992).
3. Hood Canal evening with Bill Gates: 1991 (two years before NT shipped, his recollection), not 1993."""
import csv,sys,shutil
from datetime import datetime,timezone
from pathlib import Path
csv.field_size_limit(10**9)
R=Path(__file__).resolve().parent.parent; C='--commit' in sys.argv
B=R.parent/'Perplexity_Only/backups'/('apply_crossroads_tax_hoodcanal_v1_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
N=" Year corrected from 1993 to 1991 on 2026-12-26: Kastner recalls it was two years before Windows NT shipped (July 1993)."
def load(p):
    raw=p.read_bytes(); 
    with p.open(newline='',encoding='utf-8') as f: r=csv.DictReader(f); rows=list(r)
    return r.fieldnames,rows,('\r\n' if b'\r\n' in raw[:3000] else '\n')
def run(rel,fn):
    p=R/rel; cols,rows,eol=load(p); n0=len(rows); ch=0
    for r in rows:
        old=dict(r); fn(r)
        if r!=old:
            ch+=1
            for k in cols:
                if r[k]!=old[k]: print(f"  {list(r.values())[0]} {k}:\n    - {old[k]}\n    + {r[k]}")
    print(f"{rel}: rows {n0} -> {len(rows)}, changed {ch}")
    if C and ch:
        b=B/rel; b.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,b)
        with p.open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,cols,quoting=csv.QUOTE_ALL,lineterminator=eol); w.writeheader(); w.writerows(rows)
    return rows
def tech(r):
    if r['tech_id']=='crossroads-platform': r['lifecycle_current']='discontinued-folded-into-ibm'
V='volume-2-ch01-managed-conversation-analyst-relations-OBS-00'; M='2026-kastner-microsoft-accidental-empire-OBS-002'
def hood(r):
    if r['obs_id'] in (V+'1',V+'2',M) and r['year_observed']=='1993':
        r['year_observed']='1991'
        for k in ('metric_value','notes'): r[k]=r[k].replace('1993 Hood Canal','1991 Hood Canal').replace('1993 Allchin','1991 Allchin')
        r['notes']=r['notes'].replace('Year approximate: the memoir says early 1990s.','The memoir says early 1990s.')+N
run('_master_technologies.csv',tech)
obs=run('_master_observations.csv',hood)
m=next(r for r in obs if r['obs_id']=='volume-1-ch10-the-long-view-1966-2026-OBS-027')
def tax(r):
    if r['obs_id']==m['obs_id']:
        for k in r:
            if k in m: r[k]=m[k]
run('kastner-memoir/volume-1-ch10-the-long-view-1966-2026/data/observations.csv',tax)
run('kastner-author/2026-kastner-microsoft-accidental-empire/data/observations.csv',hood)
print('COMMITTED, backup '+str(B) if C else 'DRY RUN')
