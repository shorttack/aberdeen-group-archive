#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): files are in Claude-Only/work/expand_pc_deals, or the folder named in PC_DEALS_WORK. Replaces validate.py, which is kept unchanged.
"""v20 CSV Validation Gate (Section 16) applied to the 3 mx studies.
Checks: plain-text, column counts, enum values, QUOTE_ALL, obs_id format,
referential integrity (entity_id/tech_id FKs resolve)."""
import csv, os, re, glob

STUDIES=[
 "dct-weekly-2003-06-08-mx",
 "dct-weekly-2002-12-01-mx",
 "dct-access-pc-deals-2002-2003-mx",
]
import os; WORK = os.environ.get('PC_DEALS_WORK', os.path.expanduser('~/Archive/Claude-Only/work/expand_pc_deals'))  # was the Perplexity cloud workspace
ROOT=WORK + "/mx_out"
COLS={"studies.csv":16,"entities.csv":9,"technologies.csv":9,"observations.csv":12}
ENUM_STUDY={"license":{"CC-BY-4.0"},"importance":{"high","medium","low"},
  "relevance":{"high","medium","low"},
  "prescience":{"high","medium","low","not-applicable","[DEFERRED]"}}
ENUM_CONF={"high","medium","low","verified","[DEFERRED]","partially-verified",
  "refuted","unknown [REVIEW]"}
fails=[]

def is_quote_all(path):
    with open(path,encoding="utf-8") as f:
        first=f.readline()
    # QUOTE_ALL => header starts and ends with quote, fields all quoted
    return first.startswith('"') and first.rstrip("\r\n").endswith('"')

for sid in STUDIES:
    d=os.path.join(ROOT,sid,"data")
    # load FK universes
    ent_ids=set(); tech_ids=set()
    with open(os.path.join(d,"entities.csv"),encoding="utf-8") as f:
        for r in csv.DictReader(f): ent_ids.add(r["entity_id"])
    with open(os.path.join(d,"technologies.csv"),encoding="utf-8") as f:
        for r in csv.DictReader(f): tech_ids.add(r["tech_id"])
    for fn,ncol in COLS.items():
        p=os.path.join(d,fn)
        if not os.path.exists(p): fails.append(f"{sid}/{fn}: MISSING"); continue
        # QUOTE_ALL
        if not is_quote_all(p): fails.append(f"{sid}/{fn}: not QUOTE_ALL")
        with open(p,newline="",encoding="utf-8") as f:
            rows=list(csv.reader(f))
        hdr=rows[0]
        if len(hdr)!=ncol: fails.append(f"{sid}/{fn}: header {len(hdr)} cols != {ncol}")
        for i,row in enumerate(rows[1:],2):
            if len(row)!=ncol: fails.append(f"{sid}/{fn} row{i}: {len(row)} cols != {ncol}")
        # per-file deep checks
        dr=list(csv.DictReader(open(p,encoding="utf-8")))
        if fn=="studies.csv":
            for r in dr:
                for k,allowed in ENUM_STUDY.items():
                    if r[k] not in allowed: fails.append(f"{sid}/studies {k}={r[k]!r} invalid")
                if len(r["abstract"])<30: fails.append(f"{sid}/studies abstract too short")
        if fn=="observations.csv":
            seen=set()
            for r in dr:
                if r["confidence"] not in ENUM_CONF:
                    fails.append(f"{sid}/obs {r['obs_id']} confidence={r['confidence']!r} invalid")
                if not re.match(rf"^{re.escape(sid)}-OBS-\d{{3}}$", r["obs_id"]):
                    fails.append(f"{sid}/obs bad id format: {r['obs_id']}")
                if r["obs_id"] in seen: fails.append(f"{sid}/obs dup id {r['obs_id']}")
                seen.add(r["obs_id"])
                # FK integrity
                if r["entity_id"] and r["entity_id"] not in ent_ids:
                    fails.append(f"{sid}/obs {r['obs_id']} entity_id '{r['entity_id']}' not in entities.csv")
                if r["tech_id"] and r["tech_id"] not in tech_ids:
                    fails.append(f"{sid}/obs {r['obs_id']} tech_id '{r['tech_id']}' not in technologies.csv")

print("="*60)
if fails:
    print(f"VALIDATION: {len(fails)} FAILURES")
    for x in fails: print("  FAIL:",x)
else:
    print("VALIDATION: ALL CHECKS PASS")
print("="*60)
# summary table
for sid in STUDIES:
    d=os.path.join(ROOT,sid,"data")
    cnt={fn:sum(1 for _ in open(os.path.join(d,fn),encoding="utf-8"))-1 for fn in COLS}
    print(f"{sid}: studies={cnt['studies.csv']} entities={cnt['entities.csv']} "
          f"techs={cnt['technologies.csv']} obs={cnt['observations.csv']}")
