#!/usr/local/bin/python3
"""adl_name_fix_v1.py - the parent firm's record is Arthur D. Little, Inc.; ADL Systems (ADLS) stays its own record.
Pete, 2026-12-23: "ADL and ADLS are two entities, but related. Keep both." Dry-run by default; --commit backs up first."""
import csv, datetime as dt, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
from hp_entity_merge_v1 import load, dump
csv.field_size_limit(10**9)
R = Path(__file__).resolve().parent.parent; commit = "--commit" in sys.argv
B = R.parent / "Perplexity_Only/backups" / f"adl_name_fix_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
REL = {"arthur-d-little": "Related record: arthur-d-little-systems (ADLS), its custom-systems unit.",
       "arthur-d-little-systems": "Related record: arthur-d-little (Arthur D. Little, Inc.), the parent firm."}
for n in ("_master_entities.csv", "_known_entities.csv"):
    h, rows, e = load(R / n); c = h.index
    m = {r[0]: r for r in rows}
    p = m["arthur-d-little"]; p[c("entity_name")] = "Arthur D. Little, Inc. (ADL)"
    for k, v in dict(status="bankrupt-revived", successor="Various asset purchases by Altran/Kearney etc.", years_active="1886-present").items(): p[c(k)] = v
    m["arthur-d-little-systems"][c("entity_name")] = "Arthur D. Little Systems, Inc. (ADLS)"
    for k, t in REL.items():
        if t not in m[k][c("notes")]: m[k][c("notes")] = (m[k][c("notes")] + " " + t).strip()
    print(n, "rows", len(rows), "->", len(rows)); [print("  ", m[k][:7]) for k in REL]
    if commit: B.mkdir(parents=True, exist_ok=True); shutil.copy2(R / n, B / n); (R / n).write_bytes(dump(h, rows, e))
print("COMMITTED" if commit else "DRY-RUN")
