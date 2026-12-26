#!/usr/local/bin/python3
"""fix_ie_outcome_links_v1.py - bring outcome_year and outcome_confidence in _prediction_outcome_links.csv into line with the
three Intelligent Electronics outcome records corrected on 2026-12-25. Same rows and columns. Dry run; --commit writes."""
import csv,datetime as dt,io,shutil,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent; f=R/'_prediction_outcome_links.csv'; b=f.read_bytes(); I='kastner-ie-v-andersen-expert-report-3de98a-OBS-0'
rd=lambda t:list(csv.reader(io.StringIO(t,newline='')))
def dump(r): x=io.StringIO(newline=''); csv.writer(x,quoting=csv.QUOTE_ALL,lineterminator='\r\n' if b'\r\n' in b else '\n').writerows(r); return x.getvalue().encode('utf-8')
rows=rd(b.decode('utf-8')); assert dump(rows)==b,'a write would reformat other rows'
h={n:i for i,n in enumerate(rows[0])}; O={r['obs_id']:r for r in csv.DictReader(open(R/'_master_observations.csv',encoding='utf-8-sig',newline='')) if r['obs_id'] in {I+x for x in('11','12','13')}}; assert len(O)==3; n=0
for r in rows[1:]:
    o=O.get(r[h['outcome_obs_id']])
    if o:
        new=(o['year_observed'],o['confidence']); old=(r[h['outcome_year']],r[h['outcome_confidence']])
        if new!=old: print(r[0],'->',o['obs_id'],old,'->',new); r[h['outcome_year']],r[h['outcome_confidence']]=new; n+=1
print('rows',len(rows)-1,'->',len(rows)-1,'changed',n)
if '--commit' not in sys.argv: sys.exit('DRY RUN')
shutil.copy2(f,R.parent/f"Perplexity_Only/backups/{f.name}.bak_ie_fix_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"); f.write_bytes(dump(rows)); print('COMMITTED')
