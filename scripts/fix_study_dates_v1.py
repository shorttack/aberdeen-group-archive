#!/usr/local/bin/python3
"""fix_study_dates_v1.py - correct study dates that an early ingest guessed wrong (often a company's founding year, or digits in a file name).
--plan is a JSON list of {study_id, old, new, why}. Changes the study's date, and year_observed only where it repeated the wrong year.
Studies' own data files are kept in step. No rows or columns change. Dry-run by default; --commit backs up first."""
import argparse, collections, datetime as dt, json, shutil, sys
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
p = argparse.ArgumentParser(); p.add_argument("--plan", required=True); p.add_argument("--commit", action="store_true"); a = p.parse_args()
R = c.R; P = {x["study_id"]: x for x in json.load(open(a.plan))}; new = {}; n = collections.Counter(); seen = set()
def go(f, need=False):
    rows, fmt, ok = table(f.read_bytes())
    if not ok:
        if need: sys.exit(f"ERROR: writing {f} would reformat other rows")
        return
    h = rows[0]; s = h.index("study_id"); k = 0
    for col in ("date", "year_observed"):
        if col not in h: continue
        i = h.index(col)
        for r in rows[1:]:
            x = P.get(r[s]) if len(r) == len(h) else None
            if not x: continue
            if col == "date":
                if r[i] == x["old"]: r[i] = x["new"]; k += 1; seen.add(r[s])
            elif r[i] == x["old"][:4] and x["new"][:4] != r[i]: r[i] = x["new"][:4]; k += 1
    if k: new[f] = out(rows, fmt); n[f.name if f.parent == R else "study folder cells"] += k
for name in ("_master_studies.csv", "_master_observations.csv"): go(R / name, True)
print("in plan", len(P), "| dates changed", len(seen), "| not matched", sorted(set(P) - seen))
for d in R.rglob("data"):
    if d.is_dir() and d.parent.name in P and "Pete_Only" not in d.parts:
        for q in ("studies.csv", "observations.csv"):
            if (d / q).exists(): go(d / q)
print(dict(n), "| files", len(new))
if not a.commit: sys.exit("DRY-RUN")
b = R.parent / "Perplexity_Only/backups" / f"fix_study_dates_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for g, d in new.items(): t = b / g.relative_to(R); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(g, t); g.write_bytes(d)
print("COMMITTED", b)
