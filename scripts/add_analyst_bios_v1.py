#!/usr/local/bin/python3
"""add_analyst_bios_v1.py - put each Aberdeen analyst's biography in the notes of that analyst's row in _master_entities.csv.

--input is bios_ready.json: a condensed biography per analyst, drawn from Aberdeen's own bio pages, with the archived addresses of every page used.
The bio is appended after the existing notes; no other field of an existing row changes. Analysts with no row get one (type person).
New rows also go into _known_entities.csv, the lookup list for ingest; its existing rows are left alone. No column is added. Dry-run by default; --commit backs up first. Safe to repeat: rows that already carry the bio marker are skipped.
"""
import argparse, datetime as dt, json, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
from study_files_sync_v1 import table, out
MARK = "[Aberdeen biography"
def main():
    p = argparse.ArgumentParser(); p.add_argument("--input", required=True); p.add_argument("--root", default=str(Path(__file__).resolve().parent.parent)); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = Path(a.root); B = json.load(open(a.input)); W = {}
    for fn in ("_master_entities.csv", "_known_entities.csv"):
        rows, fmt, ok = table((R / fn).read_bytes()); h = rows[0]; I = {r[h.index("entity_id")]: r for r in rows[1:]}; nt = h.index("notes"); st = dict(updated=0, added=0, skipped=0)
        if not ok: sys.exit(f"ERROR: writing {fn} would reformat other rows; nothing written")
        low = {k.lower() for k in I}; names = {r[h.index("entity_name")].lower() for r in rows[1:]}; add = []
        for b in B:
            yrs = b["first"] if b["first"] == b["last"] else f"{b['first']}-{b['last']}"; t = f"{MARK}, from its web pages of {yrs}] {b['bio']} Source: {' ; '.join(b['pages'])}"; r = I.get(b["entity_id"])
            if fn == "_known_entities.csv" and (r is not None or not b["new"]): st["skipped"] += 1; continue
            if r is None and not b["new"]:
                sys.exit(f"ERROR: no row {b['entity_id']}")
            if r is not None:
                if MARK in r[nt]: st["skipped"] += 1; continue
                if b["new"]: sys.exit(f"ERROR: {b['entity_id']} already exists")
                r[nt] = (r[nt].rstrip() + "\n---\n" if r[nt].strip() else "") + t; st["updated"] += 1
            else:
                if b["entity_id"].lower() in low or b["name"].lower() in names: sys.exit(f"ERROR: {b['name']} already has a row")
                v = {"entity_id": b["entity_id"], "entity_name": b["name"], "entity_type": "person", "sector": "IT Research / Industry Analysis", "status": "unknown", "years_active": f"{yrs} (Aberdeen Group)", "notes": t}; add.append([v.get(c, "") for c in h]); st["added"] += 1
        print(f"{fn}: {len(rows) - 1:,} -> {len(rows) - 1 + len(add):,} {st}"); W[R / fn] = out(rows + add, fmt)
    if not a.commit: print("DRY-RUN"); return
    d = R.parent / "Perplexity_Only/backups" / f"add_analyst_bios_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; d.mkdir(parents=True)
    for f, z in W.items(): shutil.copy2(f, d / f.name); f.write_bytes(z)
    print("COMMITTED; backups", d)
if __name__ == "__main__": main()
