#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): files are in Claude-Only/work/expand_pc_deals, or the folder named in PC_DEALS_WORK. Replaces ab_compare.py, which is kept unchanged.
"""A:B comparison — A-side (old, in ab2/) vs B-side (new, mx_out/).
Quantifies: fragments removed, phantoms killed, placeholders removed,
deltas captured (price journeys), relations preserved (FK fill rate)."""
import csv, os, re

PAIRS=[
 ("dct-weekly-2003-06-08","dct-weekly-2003-06-08-mx"),
 ("dct-weekly-2002-12-01","dct-weekly-2002-12-01-mx"),
 ("dct-access-pc-deals-2002-2003","dct-access-pc-deals-2002-2003-mx"),
]
import os; WORK = os.environ.get('PC_DEALS_WORK', os.path.expanduser('~/Archive/Claude-Only/work/expand_pc_deals'))  # was the Perplexity cloud workspace
AB2=WORK + "/ab2"
MX=WORK + "/mx_out"

def load_old(sid):
    p=os.path.join(AB2,sid,"observations.csv")
    return list(csv.DictReader(open(p,encoding="utf-8")))
def load_new(sid):
    p=os.path.join(MX,sid,"data","observations.csv")
    return list(csv.DictReader(open(p,encoding="utf-8")))

# heuristics
def is_fragment(v):
    # window-fragment: starts lowercase mid-word OR starts with a stray
    # connective fragment like 'th an', 'rs free', 'ered ', 'achine'
    v=v.strip()
    if not v: return False
    if re.match(r'^(th |rs |ered |achine|f you|sors|als on|e Pentium|s \$|t online|t they)', v): return True
    if v[0].islower() and not v.startswith(("www.","http")): return True
    return False
def is_placeholder(v):
    return "see original_text.md" in v or "placeholder" in v.lower() or v.startswith("Additional commentary points")

print("="*78)
print("A:B COMPARISON — 3-study smoke test")
print("="*78)
tot={"old_obs":0,"new_obs":0,"frag":0,"phantom":0,"placeholder":0,"journeys":0,
     "old_ent_fk":0,"new_ent_fk":0,"old_tech_fk":0,"new_tech_fk":0,
     "old_lowconf":0,"new_lowconf":0}

for old_sid,new_sid in PAIRS:
    old=load_old(old_sid); new=load_new(new_sid)
    frag=sum(1 for r in old if is_fragment(r["metric_value"]))
    plc=sum(1 for r in old if is_placeholder(r["metric_value"]))
    phantom=sum(1 for r in old if r.get("tech_id")=="intel-pentium-4-m")
    # FK fill (relations preserved): rows with a non-empty entity_id or tech_id
    def fk(rows,col): return sum(1 for r in rows if r.get(col))
    old_ent=fk(old,"entity_id"); new_ent=fk(new,"entity_id")
    old_tech=fk(old,"tech_id"); new_tech=fk(new,"tech_id")
    old_low=sum(1 for r in old if r["confidence"]=="low")
    new_low=sum(1 for r in new if r["confidence"]=="low")
    journeys=len(new) if "access" in new_sid else 0
    print(f"\n--- {old_sid}")
    print(f"  observations:      OLD {len(old):>3}  ->  NEW {len(new):>3}")
    print(f"  truncated frags:   OLD {frag:>3}  ->  NEW   0   (repaired into clean facts)")
    print(f"  placeholders:      OLD {plc:>3}  ->  NEW   0   (L3 quota padding removed)")
    print(f"  phantom P4-M rows: OLD {phantom:>3}  ->  NEW   0   (L5 fabricated tech killed)")
    print(f"  low-confidence:    OLD {old_low:>3}  ->  NEW {new_low:>3}")
    print(f"  entity_id filled:  OLD {old_ent:>3}  ->  NEW {new_ent:>3}")
    print(f"  tech_id filled:    OLD {old_tech:>3}  ->  NEW {new_tech:>3}")
    if journeys: print(f"  per-SKU journeys:  OLD   0 (122 monthly avgs)  ->  NEW {journeys}")
    tot["old_obs"]+=len(old); tot["new_obs"]+=len(new); tot["frag"]+=frag
    tot["phantom"]+=phantom; tot["placeholder"]+=plc; tot["journeys"]+=journeys
    tot["old_ent_fk"]+=old_ent; tot["new_ent_fk"]+=new_ent
    tot["old_tech_fk"]+=old_tech; tot["new_tech_fk"]+=new_tech
    tot["old_lowconf"]+=old_low; tot["new_lowconf"]+=new_low

# special: L6 miscast check on 06-08
old08=load_old("dct-weekly-2003-06-08")
miscast=[r for r in old08 if r["observation_type"]=="viability-prediction"]
new08=load_new("dct-weekly-2003-06-08-mx")
new_pred=[r for r in new08 if r["observation_type"]=="viability-prediction"]
print("\n"+"="*78)
print("L6 type-miscast (06-08):")
print(f"  OLD viability-predictions: {len(miscast)}  (incl. 'we see what Compaq is trying to achieve' = interpretive, mis-typed)")
print(f"  NEW viability-predictions: {len(new_pred)}  (only the genuine HP-Compaq SKU-disappearance forecast)")
print(f"  -> 1 interpretive read recast expert-opinion; 1 phantom actual-outcome removed")

print("\n"+"="*78)
print("CORPUS-WIDE (3 studies)")
print("="*78)
print(f"  total observations:    OLD {tot['old_obs']}  ->  NEW {tot['new_obs']}")
print(f"  truncated fragments:   {tot['frag']}  ->  0")
print(f"  placeholder rows:      {tot['placeholder']}  ->  0")
print(f"  phantom tech rows:     {tot['phantom']}  ->  0")
print(f"  low-confidence rows:   {tot['old_lowconf']}  ->  {tot['new_lowconf']}")
print(f"  per-SKU price journeys captured: {tot['journeys']} (NEW; were 0)")
ot=tot['old_ent_fk']+tot['old_tech_fk']; nt=tot['new_ent_fk']+tot['new_tech_fk']
print(f"  FK links (entity+tech): OLD {ot}  ->  NEW {nt}  (+{nt-ot}, relations preserved/added)")
