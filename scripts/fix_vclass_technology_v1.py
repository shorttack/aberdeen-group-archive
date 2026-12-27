#!/usr/local/bin/python3
"""fix_vclass_technology_v1.py - technology record t2-01 (HP 9000 V-Class), approved by Pete on 2026-12-26: its notes said the HP 9000
line was discontinued in 2003; HP took the last orders on December 31, 2008. Fixes the master and its three copies, notes only.
Prints every changed field. Dry run by default; --commit backs up, then writes."""
import csv,datetime as dt,io,shutil,sys
from pathlib import Path
csv.field_size_limit(10**9); R=Path(__file__).resolve().parent.parent
n={'notes':'Announced May 1997; shipped November 1997. HP took its last orders for the PA-RISC HP 9000 line on December 31, 2008; succeeded by HP Integrity (Itanium). Source: https://www.openpa.net/pa-risc_itanium.html'}
JOBS=[(f,'tech_id','t2-01',n) for f in('_master_technologies.csv','_known_technologies.csv','other-authors/_known_technologies.csv','other-authors/1997-hewlett-packard-v-class--providing--897f7a/data/technologies.csv')]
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
    assert len(hit)==1,(f,val,hit); new[f]=''.join(L)
for f,b in new.items():
    x,y=(list(csv.reader(io.StringIO(t,newline=''))) for t in((R/f).read_bytes().decode(),b)); assert [len(r) for r in x]==[len(r) for r in y]; print(f'{f}: rows {len(x)-1} -> {len(y)-1}, rows changed {sum(p!=q for p,q in zip(x,y))}')
if '--commit' not in sys.argv: print('DRY RUN - nothing written'); sys.exit()
bk=R.parent/f"Perplexity_Only/backups/fix_vclass_technology_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for f in new: (bk/f).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(R/f,bk/f)
for f,b in new.items(): (R/f).write_bytes(b.encode())
print('backup',bk,'\nCOMMITTED')
