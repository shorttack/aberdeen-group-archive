#!/usr/local/bin/python3
"""fix_empty_about_notes_v1.py - remove the empty words "About: ." that ingest_extracted_v1.py left in notes when a record names no company.
Dry-run by default; --commit backs up first."""
import sys, shutil, datetime as dt
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
R = c.R; new = {}; ids = set()
def go(f, only=None):
    x, m, ok = table(f.read_bytes())
    if not ok: return 0
    n, s = x[0].index("notes"), x[0].index("study_id"); k = 0
    for r in x[1:]:
        if len(r) > n and r[n].startswith("Source words:") and " About: ." in r[n]: r[n] = r[n].replace(" About: .", ""); ids.add(r[s]); k += 1
    if k: new[f] = out(x, m)
    print(f.name, "rows before/after", len(x) - 1, len(x) - 1, "changed", k) if f.parent == R else None
    return k
go(R / "_master_observations.csv")
k = sum(go(g) for i in sorted(ids) for g in R.rglob(f"{i}/data/observations.csv")); print("study-folder rows", k, "| files", len(new))
if "--commit" not in sys.argv: sys.exit("DRY-RUN")
b = R.parent / "Perplexity_Only/backups" / f"fix_empty_about_notes_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for g, d in new.items():
    t = b / g.relative_to(R); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(g, t); g.write_bytes(d)
print("COMMITTED", b)
