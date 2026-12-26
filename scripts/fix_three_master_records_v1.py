#!/usr/local/bin/python3
"""fix_three_master_records_v1.py - three record corrections Pete approved on 2026-12-26, with their public copies:
1. HP study OBS-018: large consulting firms belong to Fiorina's era; Hurd cut that spending.
2. IE expert report OBS-018: HP announced the end of the HP 3000 in November 2001 and ended support in 2010 (was 2003 and 2008).
3. Company record intelligent-electronics: successor and notes.
Same rows and columns. No scores changed. Prints every changed field. Dry run by default; --commit backs up, then writes."""
import csv,datetime as dt,io,shutil,sys
from pathlib import Path
csv.field_size_limit(10**9); R=Path(__file__).resolve().parent.parent; U=[]
S='https://www.sec.gov/Archives/edgar/data/'; IE='kastner-ie-v-andersen-expert-report-3de98a'; HP='2026-kastner-hp-after-minicomputer'
hp={'metric_value':"Under Carly Fiorina, HP relied on large consulting firms. In 2005 Mark Hurd and Ann Livermore declined to work with Aberdeen. Hurd also cut HP's spending on outside consultants to almost nothing.",
    'notes':"On Kastner's authority, except the consulting cut: Bloomberg Businessweek, January 10, 2013, https://billgeorge.org/blog/can-meg-whitman-reverse-hewlett-packards-free-fall/ . Corrected 2026-12-26: earlier text put the consulting firms in Hurd's time."}
h3={'year_observed':'2001','metric_value':'HP announced the end of the HP 3000 on November 14, 2001; HP support ended December 31, 2010','confidence':'verified',
    'notes':'Confirms HP 3000 declining trajectory noted in 1994. Corrected 2026-12-26: earlier text said 2003 and 2008. Sources: https://www.theregister.com/on-prem/2001/11/14/hp-puts-3000-mpe-warhorse-out-to-grass/394685 ; https://en.wikipedia.org/wiki/HP_3000'}
suc='Ingram Micro and GE Capital (distribution businesses, 1997); Xerox (remaining company, 1998)'
ie={'successor':suc,'notes':f'PC distributor; about $3 billion revenue in 1993. Plaintiff in Intelligent Electronics v. Andersen Consulting. Sold its distribution businesses in July 1997; Xerox completed its purchase of the rest on May 20, 1998. Sources: {S}814430/000081443097000031/0000814430-97-000031.txt ; {S}108772/0000108772-98-000013.txt'}
JOBS=[('_master_observations.csv','obs_id',HP+'-OBS-018',hp),(f'kastner-author/{HP}/data/observations.csv','obs_id',HP+'-OBS-018',hp),
 ('_master_observations.csv','obs_id',IE+'-OBS-018',h3),(f'kastner-author/{IE}/data/observations.csv','obs_id',IE+'.018',h3),
 ('_master_entities.csv','entity_id','intelligent-electronics',ie),('_known_entities.csv','entity_id','intelligent-electronics',{'successor':suc}),
 ('other-authors/_known_entities.csv','entity_id','intelligent-electronics',{'successor':suc}),(f'kastner-author/{IE}/data/entities.csv','entity_id','intelligent-electronics',{'successor':suc}),
 ('_prediction_outcome_links.csv','outcome_obs_id',IE+'-OBS-018',{'outcome_year':'2001'})]
new={}
def cells(r,nl): x=io.StringIO(newline=''); csv.writer(x,quoting=csv.QUOTE_ALL,lineterminator=nl).writerow(r); return x.getvalue()
for f,key,val,ch in JOBS:
    b=new.get(f) or (R/f).read_bytes().decode(); L=b.splitlines(True); h=next(csv.reader([L[0].lstrip('\ufeff')])); k=h.index(key); hit=[]
    for i,l in enumerate(L[1:],1):
        if val not in l: continue
        r=next(csv.reader([l]));
        if len(r)!=len(h) or r[k]!=val: continue
        nl='\r\n' if l.endswith('\r\n') else '\n'; assert cells(r,nl)==l,(f,'row would be reformatted'); hit.append(r[0]); print(f'\n### {f}  [{val}]'+(f'  row {r[0]}' if key!=h[0] else ''))
        for c,n in ch.items():
            j=h.index(c)
            if r[j]!=n: print(f'  {c}\n   - {r[j]}\n   + {n}'); r[j]=n
        L[i]=cells(r,nl)
    assert len(hit)==(2 if key=='outcome_obs_id' else 1),(f,val,hit); new[f]=''.join(L)
for f,b in new.items():
    x,y=(list(csv.reader(io.StringIO(t,newline=''))) for t in((R/f).read_bytes().decode(),b)); assert [len(r) for r in x]==[len(r) for r in y]; print(f'{f}: rows {len(x)-1} -> {len(y)-1}, rows changed {sum(p!=q for p,q in zip(x,y))}')
if '--commit' not in sys.argv: print('DRY RUN - nothing written'); sys.exit()
bk=R.parent/f"Perplexity_Only/backups/fix_three_records_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for f in new: (bk/f).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(R/f,bk/f)
for f,b in new.items(): (R/f).write_bytes(b.encode())
print('backup',bk,'\nCOMMITTED')
