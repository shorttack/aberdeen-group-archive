#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): files are in Claude-Only/work/expand_pc_deals, or the folder named in PC_DEALS_WORK. Replaces build_access_skus.py, which is kept unchanged.
"""expand_pc_deals model-extraction — dct-access-pc-deals-2002-2003-mx
L7 FIX: 2,160-row SKU table -> per-SKU price journeys (one obs per PCmaker x SKU).
Replaces A-side's 122 monthly PCmaker averages.

NOTE: This is an INTENTIONAL DEPARTURE from archival-ingest v20 13.6 rule #1
('for aggregate files 2000+ rows, always aggregate'). Per Pete's option-1
decision, per-SKU price journeys are the chosen granularity. Full row-level
data is still preserved in source/_raw_text.txt per the same rule.
"""
import csv, os, re, statistics
from collections import defaultdict, OrderedDict

import os; WORK = os.environ.get('PC_DEALS_WORK', os.path.expanduser('~/Archive/Claude-Only/work/expand_pc_deals'))  # was the Perplexity cloud workspace
SRC=WORK + "/ab2/dct-access-pc-deals-2002-2003/original_text.md"
BASE=WORK + "/mx_out/dct-access-pc-deals-2002-2003-mx/data"
SID="dct-access-pc-deals-2002-2003-mx"
os.makedirs(BASE,exist_ok=True)

# canonical PCmaker -> entity_id
PCMAKER={
 "alienware":"alienware","best buy":"vpr-matrix","compaq":"compaq","dell":"dell",
 "emachines":"emachines","gateway":"gateway-inc","hp":"hewlett-packard",
 "hewlett-packard":"hewlett-packard","sony":"sony","ibm":"ibm","fujitsu":"fujitsu",
 "toshiba":"toshiba","apple":"apple-computer","vpr matrix":"vpr-matrix",
 "vpr":"vpr-matrix","vprmatrix":"vpr-matrix","medion":"medion",
}
def norm_maker(m):
    """Collapse VPR Matrix house-brand variants; Best Buy sold under VPR Matrix."""
    s=m.lower().strip()
    if s in ("vpr","vpr matrix","vprmatrix","best buy"): return "VPR Matrix"
    return m.strip()
def cpu_tech(cpuclass):
    c=cpuclass.lower().replace("althon","athlon").replace("penitum","pentium")
    if "pentium 4 ht" in c: return "intel-pentium-4-ht"
    if "pentium 4" in c: return "intel-pentium-4"
    if "celeron" in c: return "intel-celeron"
    if "athlon xp" in c: return "amd-athlon-xp"
    if "athlon" in c: return "amd-athlon"
    if "pentium m" in c: return "intel-pentium-m"
    if "duron" in c: return "amd-duron"
    return ""

# ---- parse rows ----
rows=[]
pat=re.compile(r'^\[r\d+\]\s*(.*)$')
with open(SRC,encoding="utf-8") as f:
    for line in f:
        m=pat.match(line.strip())
        if not m: continue
        parts=[p.strip() for p in m.group(1).split("|")]
        if len(parts)<12: continue
        date,maker,sku,price,cpuclass,cpuspeed,mem,hdd,opt,mon,prn,merch=parts[:12]
        try: price=float(price)
        except: continue
        rows.append(dict(date=date,maker=maker,sku=sku,price=price,
            cpuclass=cpuclass,cpuspeed=cpuspeed,mem=mem,hdd=hdd,opt=opt,
            mon=mon,prn=prn,merch=merch))
print(f"parsed {len(rows)} data rows")

# ---- normalize maker variants, then group by (maker, sku) ----
for r in rows:
    r["maker"]=norm_maker(r["maker"])
groups=defaultdict(list)
for r in rows:
    groups[(r["maker"],r["sku"])].append(r)
print(f"distinct PCmaker x SKU journeys: {len(groups)}")

# ---- build per-SKU journey observations ----
H=["obs_id","study_id","entity_id","tech_id","observation_type","year_observed",
   "metric_name","metric_value","confidence","methodology_code","source_page","notes"]
def oid(n): return f"{SID}-OBS-{n:03d}"
obs=[]
maker_set=set(); cpu_set=set(); merch_set=set()
for (maker,sku),recs in sorted(groups.items(), key=lambda kv:(kv[0][0].lower(),kv[0][1].lower())):
    recs_sorted=sorted(recs,key=lambda r:r["date"])
    prices=[r["price"] for r in recs_sorted]
    first=recs_sorted[0]; last=recs_sorted[-1]
    pmin=min(prices); pmax=max(prices)
    delta=last["price"]-first["price"]
    pct=(delta/first["price"]*100) if first["price"] else 0
    channels=sorted({r["merch"] for r in recs_sorted})
    cpus=sorted({r["cpuclass"] for r in recs_sorted if r["cpuclass"]})
    eid=PCMAKER.get(maker.lower().strip(),"")
    maker_set.add((maker,eid))
    for c in cpus: cpu_set.add(c)
    for ch in channels: merch_set.add(ch)
    top_cpu=max(set(r["cpuclass"] for r in recs_sorted),
               key=lambda x:[r["cpuclass"] for r in recs_sorted].count(x))
    tid=cpu_tech(top_cpu)
    yr=first["date"][:4]
    val=(f"{maker} {sku}: ${first['price']:.0f} ({first['date']}) -> "
         f"${last['price']:.0f} ({last['date']}); "
         f"delta ${delta:+.0f} ({pct:+.0f}%); "
         f"min ${pmin:.0f} / max ${pmax:.0f} over {len(recs_sorted)} obs; "
         f"CPU {top_cpu}")
    notes=(f"Per-SKU price journey across {len(channels)} channel(s): "
           f"{', '.join(channels)}. CPU class(es): {', '.join(cpus)}. "
           f"Configs vary by mem/HDD/optical; see _raw_text.txt for full rows.")
    obs.append([oid(len(obs)+1),SID,eid,tid,"market-data",yr,
        f"Price journey: {maker} {sku}",val,"high","market-tracking",
        f"Consumer sheet / {first['date']}..{last['date']}",notes])

print(f"per-SKU journey observations: {len(obs)}")
print(f"distinct makers: {len(maker_set)}; distinct CPU classes: {len(cpu_set)}; distinct channels: {len(merch_set)}")

with open(os.path.join(BASE,"observations.csv"),"w",newline="",encoding="utf-8") as f:
    cw=csv.writer(f,quoting=csv.QUOTE_ALL); cw.writerow(H); cw.writerows(obs)
with open(os.path.join(BASE,"observations.csv"),newline="",encoding="utf-8") as f:
    rb=list(csv.reader(f))
assert all(len(x)==len(H) for x in rb),"col mismatch"
print(f"observations.csv: {len(obs)} rows x {len(H)} cols OK")

# stash discovered sets for entity/tech build
import json
with open(WORK + "/mx_out/_access_sets.json","w") as f:
    json.dump({"makers":sorted(list(maker_set)),"cpus":sorted(list(cpu_set)),
               "channels":sorted(list(merch_set))},f,indent=1)
print("wrote _access_sets.json")
