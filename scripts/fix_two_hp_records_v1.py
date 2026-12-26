#!/usr/local/bin/python3
"""fix_two_hp_records_v1.py - two HP record corrections Pete approved on 2026-12-26, with their package copies:
1. V-Class study OBS-014: last HP 9000 orders December 31, 2008 (was "discontinued 2003"); its three prediction links get the same year.
2. Commercial RISC/Unix study OBS-030: HP-UX standard support ended December 31, 2025, limited support to at least December 31, 2028.
Same rows and columns. No scores changed. Other records that repeat these dates wait for the rescoring.
Prints every changed field. Dry run by default; --commit backs up, then writes."""
import csv,datetime as dt,io,shutil,sys
from pathlib import Path
csv.field_size_limit(10**9); R=Path(__file__).resolve().parent.parent
V='1997-hewlett-packard-v-class--providing--897f7a'; C='1997-commercial-risc-unix-1996-mvp-711569'
v={'year_observed':'2008','metric_value':'HP took its last orders for the PA-RISC HP 9000 on December 31, 2008','confidence':'verified',
    'notes':'HP planned to support the servers until 2013; HP Integrity (Itanium) servers replaced them. Corrected 2026-12-26: earlier text said discontinued in 2003, from the opening of the Wikipedia HP 9000 article, which gives the 2008 date further down. Source: https://www.openpa.net/pa-risc_itanium.html'}
u={'metric_value':'HP-UX standard support ended December 31, 2025; limited support, without further engineering, runs to at least December 31, 2028','confidence':'verified',
    'notes':'Applies to HP-UX 11i v3 on HPE Integrity servers. Corrected 2026-12-26: earlier text gave only the 2025 date and cited no source. Source: https://www.theregister.com/software/2026/01/05/the-last-supported-version-of-hp-ux-is-no-more/2347266'}
JOBS=[('_master_observations.csv','obs_id',V+'-OBS-014',v),(f'other-authors/{V}/data/observations.csv','obs_id','o2-14',v),
 ('_master_observations.csv','obs_id',C+'-OBS-030',u),(f'other-authors/{C}/data/observations.csv','obs_id',C+'.030',u),
 ('_prediction_outcome_links.csv','outcome_obs_id',V+'-OBS-014',{'outcome_year':'2008'})]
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
    assert len(hit)==(3 if key=='outcome_obs_id' else 1),(f,val,hit); new[f]=''.join(L)
for f,b in new.items():
    x,y=(list(csv.reader(io.StringIO(t,newline=''))) for t in((R/f).read_bytes().decode(),b)); assert [len(r) for r in x]==[len(r) for r in y]; print(f'{f}: rows {len(x)-1} -> {len(y)-1}, rows changed {sum(p!=q for p,q in zip(x,y))}')
if '--commit' not in sys.argv: print('DRY RUN - nothing written'); sys.exit()
bk=R.parent/f"Perplexity_Only/backups/fix_two_hp_records_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for f in new: (bk/f).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(R/f,bk/f)
for f,b in new.items(): (R/f).write_bytes(b.encode())
print('backup',bk,'\nCOMMITTED')
