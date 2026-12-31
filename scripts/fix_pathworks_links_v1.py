#!/usr/local/bin/python3
"""fix_pathworks_links_v1.py - 26 claims about Digital Equipment were linked to Digital (PathWorks); link them to Digital Equipment (Pete, 2026-12-31).

Cause: ingest_harvest_v1's rule for "Digital" named the id "dec", which had been merged into digital-equipment-corporation, so the name matcher fell back to PathWorks.
Changes only the company link: _master_observations.csv, _master_entity_studies.csv, and observations.csv and entities.csv in the three study folders. No claim, score or column changes.
A claim that mentions PathWorks stops the run. Dry-run by default; --commit backs up first.
"""
import argparse, datetime as dt, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
from study_files_sync_v1 import table, out
R = Path(__file__).resolve().parent.parent; BAD, GOOD = "digital-pathworks", "digital-equipment-corporation"
STUDIES = ("digital-pulls-an-nt-alphaserver-fast-one-6563db", "aberdeen-group-viewpoints-e46d63", "aberdeen-group-viewpoints-1cf86c")
def load(f):
    rows, fmt, ok = table(f.read_bytes())
    if not ok: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
    return rows, fmt
def relink(f, want=None):
    rows, fmt = load(f); h = rows[0]; e, s = h.index("entity_id"), h.index("study_id"); n = 0
    for r in rows[1:]:
        if r[e] == BAD and r[s] in STUDIES:
            if re.search("pathworks", r[h.index("metric_value")] + r[h.index("notes")], re.I): sys.exit(f"ERROR: {r[0]} mentions PathWorks")
            r[e] = GOOD; n += 1
    print(f"{f.relative_to(R)}: {len(rows) - 1:,} rows before and after, {n} links changed"); return out(rows, fmt), n
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); new = {}
    f = R / "_master_observations.csv"; new[f], n = relink(f); assert n == 26, n
    f = R / "_master_entity_studies.csv"; rows, fmt = load(f); have = {tuple(r[:2]) for r in rows[1:]}; k = 0; keep = [rows[0]]
    for r in rows[1:]:
        if r[0] == BAD and r[1] in STUDIES:
            k += 1
            if (GOOD, r[1]) in have: continue
            r[0] = GOOD
        keep.append(r)
    print(f"{f.name}: {len(rows) - 1:,} -> {len(keep) - 1:,}, {k} links changed"); new[f] = out(keep, fmt)
    er, _ = load(R / "_master_entities.csv"); dec = next(r for r in er[1:] if r[0] == GOOD); m = 0
    for s in STUDIES:
        d = R / "other-authors" / s / "data"; new[d / "observations.csv"], n = relink(d / "observations.csv"); m += n; f = d / "entities.csv"; rows, fmt = load(f); h = rows[0]; val = {**dict(zip(er[0], dec)), "study_id": s}
        z = [r for r in rows[1:] if r[0] != BAD]; assert len(z) == len(rows) - 2, s
        if not any(r[0] == GOOD for r in z): z.append([val.get(c, "") for c in h])
        print(f"{f.relative_to(R)}: {len(rows) - 1} -> {len(z)}"); new[f] = out([h] + sorted(z), fmt)
    assert m == 26, m
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"fix_pathworks_links_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, z in new.items(): t = b / f.relative_to(R); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, t); f.write_bytes(z)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
