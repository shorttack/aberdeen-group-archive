#!/usr/local/bin/python3
"""fix_deferred_verdicts_v1.py - replace the verdict "[DEFERRED]", which is not an allowed value, with "not-applicable" (Rule A: no usable scores).
The rationale keeps saying the study is not yet scored. Dry-run by default; --commit backs up first."""
import sys, shutil, datetime as dt
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
R = c.R; new = {}; n = 0; ids = set()
f = R / "_master_studies.csv"; rows, fmt, ok = table(f.read_bytes()); assert ok; h = rows[0]; p, q = h.index("prescience"), h.index("prescience_rationale")
def fix(r):
    r[p] = "not-applicable"; r[q] = "Rule A: no usable scored obs -> not-applicable. " + (r[q] or "Not yet scored.")
for r in rows[1:]:
    if r[p] == "[DEFERRED]": fix(r); ids.add(r[0])
new[f] = out(rows, fmt)
for i in ids:
    for g in R.rglob(f"{i}/data/studies.csv"):
        x, m, ok = table(g.read_bytes())
        if not ok or x[0] != h: continue
        k = 0
        for r in x[1:]:
            if len(r) > q and r[p] == "[DEFERRED]": fix(r); k += 1
        if k: new[g] = out(x, m)
print("rows before/after", len(rows) - 1, len(rows) - 1, "| verdicts fixed", len(ids), "| files", len(new))
if "--commit" not in sys.argv: sys.exit("DRY-RUN")
b = R.parent / "Perplexity_Only/backups" / f"fix_deferred_verdicts_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for g, d in new.items():
    t = b / g.relative_to(R); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(g, t); g.write_bytes(d)
print("COMMITTED", b)
