#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): files are in Claude-Only/work/expand_pc_deals, or the folder named in PC_DEALS_WORK. Replaces build_package.py, which is kept unchanged.
"""Generate codes.csv + datapackage.json per mx study (smoke-test stand-in for
the Mac-side assembler). Frictionless tabular-data-package descriptor."""
import csv, os, json
import os; WORK = os.environ.get('PC_DEALS_WORK', os.path.expanduser('~/Archive/Claude-Only/work/expand_pc_deals'))  # was the Perplexity cloud workspace
ROOT=WORK + "/mx_out"
STUDIES=["dct-weekly-2003-06-08-mx","dct-weekly-2002-12-01-mx","dct-access-pc-deals-2002-2003-mx"]

# standard methodology + observation-type codes used across DCT studies
STD_CODES=[
 ("industry-analysis","methodology","Qualitative industry/market analysis"),
 ("market-tracking","methodology","Systematic tracking of market prices/lineups"),
 ("price-tracking","methodology","Dated price-point capture"),
 ("expert-opinion","methodology","Author's expert market assessment"),
 ("document-review","methodology","Review of source documents/outcomes"),
 ("market-data","observation-type","Quantitative market/price fact"),
 ("expert-opinion","observation-type","Author judgment/commentary"),
 ("technology-assessment","observation-type","Assessment of a technology's positioning"),
 ("topic-insight","observation-type","Distinctive analytic insight / reasoning"),
 ("viability-prediction","observation-type","Forward-looking forecast"),
 ("actual-outcome","observation-type","Verified outcome paired to a prediction"),
]

def w(path,header,rows):
    with open(path,"w",newline="",encoding="utf-8") as f:
        cw=csv.writer(f,quoting=csv.QUOTE_ALL); cw.writerow(header); cw.writerows(rows)

for sid in STUDIES:
    d=os.path.join(ROOT,sid,"data")
    # codes.csv: standard codes filtered to those actually used + any study-specific
    used=set()
    with open(os.path.join(d,"observations.csv"),encoding="utf-8") as f:
        for r in csv.DictReader(f):
            used.add(("methodology",r["methodology_code"]))
            used.add(("observation-type",r["observation_type"]))
    code_rows=[]
    seen=set()
    for code,ctype,desc in STD_CODES:
        if (ctype,code) in used and (ctype,code) not in seen:
            code_rows.append([code,ctype,desc]); seen.add((ctype,code))
    # any used code not in std list
    for ctype,code in sorted(used):
        if (ctype,code) not in seen and code:
            code_rows.append([code,ctype,"(study-specific code)"]); seen.add((ctype,code))
    w(os.path.join(d,"codes.csv"),["code","code_type","description"],code_rows)

    # datapackage.json (Frictionless)
    def field_list(fn):
        with open(os.path.join(d,fn),encoding="utf-8") as f:
            hdr=next(csv.reader(f))
        return [{"name":h,"type":"string"} for h in hdr]
    # read study meta row
    with open(os.path.join(d,"studies.csv"),encoding="utf-8") as f:
        srow=next(csv.DictReader(f))
    dp={
      "name":sid,"title":srow["title"],"profile":"tabular-data-package",
      "licenses":[{"name":"CC-BY-4.0","title":"Creative Commons Attribution 4.0"}],
      "created":srow["date"],"contributors":[{"title":srow["author"],"role":"author"}],
      "description":srow["abstract"],
      "resources":[{"name":n.replace(".csv",""),"path":f"data/{n}","format":"csv",
                    "mediatype":"text/csv","profile":"tabular-data-resource",
                    "schema":{"fields":field_list(n)}}
                   for n in ["studies.csv","entities.csv","technologies.csv",
                             "observations.csv","codes.csv"]],
    }
    with open(os.path.join(ROOT,sid,"datapackage.json"),"w",encoding="utf-8") as f:
        json.dump(dp,f,indent=2)
    print(f"{sid}: codes.csv={len(code_rows)} rows, datapackage.json written")
print("DONE packages")
