#!/usr/local/bin/python3
"""fix_replacement_readmes_v1.py - correct the scoring sentence in the README of a study that replaced a thinner version.

The merge writes "Claims carried from the earlier version keep their scores; the rest have not been scored." Once the study is
scored that is out of date. The new sentence gives the number of claims scored 1 to 5 and the rating, both from the masters.
Usage: fix_replacement_readmes_v1.py STUDY_ID... [--commit]. Dry run by default; --commit backs up first.
"""
import argparse, csv, datetime as dt, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; csv.field_size_limit(10**9)
OLD = "Claims carried from the earlier version keep their scores; the rest have not been scored."
p = argparse.ArgumentParser(); p.add_argument("ids", nargs="+"); p.add_argument("--commit", action="store_true"); a = p.parse_args()
rows = lambda n: csv.DictReader(open(R / n, newline="", encoding="utf-8-sig"))
rate = {s["study_id"]: s["prescience"] for s in rows("_master_studies.csv") if s["study_id"] in a.ids}
n = dict.fromkeys(a.ids, 0)
for r in rows("_master_prescience_scores.csv"):
    if r["study_id"] in n and r["prescience_score"] and float(r["prescience_score"]) >= 1: n[r["study_id"]] += 1
new = {}
for s in a.ids:
    f = list(R.glob(f"*/{s}/README.md"))
    if len(f) != 1 or rate.get(s) not in ("high", "medium", "low"): sys.exit(f"ERROR: {s}: {len(f)} READMEs, rating {rate.get(s)}")
    t = f[0].read_bytes().decode("utf-8")
    if t.count(OLD) != 1: sys.exit(f"ERROR: {s}: sentence found {t.count(OLD)} times")
    m = f"{n[s]} of them have been scored for prescience against searched, cited evidence, and the study is rated {rate[s]}. Scores and evidence are in `_master_prescience_scores.csv`."
    new[f[0]] = t.replace(OLD, m); print(s, n[s], rate[s])
if a.commit:
    b = R.parent / "Perplexity_Only/backups" / f"fix_replacement_readmes_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, t in new.items():
        (b / f.parent.name).mkdir(parents=True); shutil.copy2(f, b / f.parent.name); f.write_bytes(t.encode("utf-8"))
    print("COMMITTED; backups", b)
else: print("DRY-RUN")
