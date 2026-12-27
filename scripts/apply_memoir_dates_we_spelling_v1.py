#!/usr/local/bin/python3
"""Approved by Pete Kastner 2026-12-26. Dry run by default; --commit writes.
1. Aberdeen tenure: September 1988 to June 2007, with a 2004-2006 lapse (was the typo '1919-2006').
2. Spelling: Waggener Edstrom (was Waggoner)."""
import csv,io,sys,shutil
from datetime import datetime,timezone
from pathlib import Path
csv.field_size_limit(10**9)
R=Path(__file__).resolve().parent.parent; C='--commit' in sys.argv
B=R.parent/'Perplexity_Only/backups'/('apply_memoir_dates_we_spelling_v1_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
T='kastner-memoir/volume-1-appendix-career-timeline/'
def save(p,data):
    if not C: return
    b=B/p.name if R not in p.parents else B/p.relative_to(R)
    b.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,b); p.write_bytes(data)
def text(p,old,new,expect):
    d=p.read_bytes(); n=d.count(old.encode()); assert n==expect,(p,n)
    save(p,d.replace(old.encode(),new.encode())); print(f'{p.name}: {n} replaced')
for f in (T+'source/original_text.md',T+'source/_raw_text.txt','kastner-memoir/Peter S Kastner Memoir, vol 1.md'):
    text(R/f,'| 1919–2006 | Co-founder','| Sept 1988–June 2007 (away 2004–2006) | Co-founder',1)
W=('Waggoner Edstrom','Waggener Edstrom')
text(R/'kastner-memoir/volume-2-ch01-managed-conversation-analyst-relations/source/original_text.md',*W,2)
text(R.parent/'Kastner_Only/Memoirs, Volume 2/The Managed Conversation  Analyst Relations and Executive Access in the Golden Age of IT.md',*W,2)
def table(rel,fn,expect):
    p=R/rel; raw=p.read_bytes(); eol='\r\n' if b'\r\n' in raw[:3000] else '\n'
    r=csv.DictReader(io.StringIO(raw.decode('utf-8'),newline='')); rows=list(r); ch=0
    for x in rows:
        o=dict(x); fn(x)
        if x!=o:
            ch+=1
            for k in r.fieldnames:
                if x[k]!=o[k]: print(f'  {k}: {o[k][:170]!r} -> {x[k][:170]!r}')
    print(f'{rel}: rows {len(rows)} -> {len(rows)}, changed {ch}'); assert ch==expect,(rel,ch)
    s=io.StringIO(newline=''); w=csv.DictWriter(s,r.fieldnames,quoting=csv.QUOTE_ALL,lineterminator=eol); w.writeheader(); w.writerows(rows)
    save(p,s.getvalue().encode('utf-8'))
def obs(x):
    if x['obs_id']=='volume-1-appendix-career-timeline-OBS-032':
        x['year_observed']='1988'
        x['notes']="Kastner's dates, given 2026-12-26: September 1988 to June 2007, with a 2004-2006 lapse. The timeline's '1919' was a typo, now corrected."
def ms(x):
    obs(x)
    for k in x: x[k]=(x[k] or '').replace(*W)
def st(x):
    for k in x: x[k]=(x[k] or '').replace(*W)
def ent(x):
    if x['entity_id']=='aberdeen-group':
        for k in x:
            if x[k]=='1989-2006': x[k]='1988-2006'
            x[k]=x[k].replace(' Note: timeline lists founding year as 1919 which appears a typo for 1989/1990.',' Kastner was there September 1988 to June 2007, with a 2004-2006 lapse.')
table('_master_observations.csv',ms,3); table('_master_studies.csv',st,1)
table(T+'data/observations.csv',obs,1); table(T+'data/entities.csv',ent,1)
print('COMMITTED, backup '+str(B) if C else 'DRY RUN')
