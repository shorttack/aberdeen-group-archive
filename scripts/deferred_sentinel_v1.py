#!/usr/local/bin/python3
"""deferred_sentinel_v1.py - company records: replace the working marks [DEFERRED] and [REVIEW] with the plain words "Deferred Review" (worklist Phase E).
Changes cell text in _master_entities.csv only. Dry-run by default; --commit backs up first."""
import argparse, collections, datetime as dt, re, shutil, sys
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); f = c.R / "_master_entities.csv"
rows, fmt, ok = table(f.read_bytes()); n = collections.Counter()
if not ok: sys.exit("ERROR: file would be reformatted")
def fix(v):
    if v.strip() in ("[DEFERRED]", "[REVIEW]", "unknown [REVIEW]", "unknown [DEFERRED]"): return "Deferred Review"
    return re.sub(r"\s*\[(?:DEFERRED|REVIEW)\]\.?", " (Deferred Review)", v).strip()
for r in rows[1:]:
    for i, v in enumerate(r):
        if "[DEFERRED]" in v or "[REVIEW]" in v: r[i] = fix(v); n[rows[0][i]] += 1
print("rows", len(rows) - 1, "cells", dict(n))
if not a.commit: sys.exit("DRY-RUN")
b = c.R.parent / "Perplexity_Only/backups" / f"deferred_sentinel_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True); shutil.copy2(f, b / f.name); f.write_bytes(out(rows, fmt)); print("COMMITTED", b)
