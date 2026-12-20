#!/usr/local/bin/python3
"""apply_5b4524_db2_association_v1.py — FLORIDA PENDING-CHANGES row 170 (c), Kastner decision 2026-12-20:
"ibm-db2 is the DB2 discussed in FLORIDA."

Adds an ibm-db2 association to study unisys-florida-hrs-expert-witness-tallah-5b4524 for the DB2 of the
1988 bid record (IBM Pace memo, Reel 2574 p. 1423; DB2FILE, Reel 2573 pp. 1280-1281). ibm-ims stays:
IMS was the as-built and production database (AG 13287 pp. 15-16).

Adds ROWS only; no master changes shape:
  _master_tech_studies.csv                     + ("ibm-db2", SID)            if absent
  <5b4524 package>/data/technologies.csv       + one ibm-db2 row             if absent
Does NOT touch _master_technologies.csv (ibm-db2 already exists there), observations, or prescience files.
Does NOT reverse apply_5b4524_ims_correction_v1.py.

Invariants: dry-run by default (--commit to write); UTC-stamped backup to
~/Desktop/Archive/Perplexity_Only/backups/ before every write; csv.QUOTE_ALL; header parity asserted;
row counts printed before/after; idempotent (a second run adds nothing).
After --commit: bash ~/Desktop/Archive/scripts/pipeline_canonical_v3.sh --commit --only 1,2

Usage:
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/apply_5b4524_db2_association_v1.py            # dry-run
  /usr/local/bin/python3 scripts/apply_5b4524_db2_association_v1.py --commit   # write
"""
import csv
import datetime
import shutil
import sys
from pathlib import Path

SID = "unisys-florida-hrs-expert-witness-tallah-5b4524"
PKG = "kastner-author/memoirs/unisys-florida-hrs-expert-witness-tallahassee-5b4524"
TECH = "ibm-db2"
PKG_ROW = {
    "tech_id": TECH, "tech_name": "IBM DB2", "category": "application", "vendor": "IBM",
    "era": "1983-present", "lifecycle_at_study": "growing", "lifecycle_current": "active", "study_id": SID,
    "notes": ("DB2 in the 1988 bid record, not the as-built system: IBM's June 30, 1988 capacity memorandum "
              "(Jerry D. Pace to Tom Ward) gives the hardware chosen as \"a 3090-300E running MVS/ESA, CICS, and "
              "DB/2 at a central site in Tallahassee\" (Leon County Reel 2574 p. 1423), and EDS's August 28, 1988 "
              "SNAP/SHOT sizing run carries a DB2 component, DB2FILE (Reel 2573 pp. 1280-1281). The as-built and "
              "production database was IMS (ibm-ims; AG 13287 pp. 15-16). Added 2026-12-20, FLORIDA "
              "PENDING-CHANGES row 170."),
}

commit = "--commit" in sys.argv
archive = Path.home() / "Desktop/Archive/aberdeen-group-archive"
if "--archive" in sys.argv:
    archive = Path(sys.argv[sys.argv.index("--archive") + 1]).expanduser()
backups = Path.home() / "Desktop/Archive/Perplexity_Only/backups"
ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
print(f"Mode: {'COMMIT' if commit else 'DRY-RUN'}   archive: {archive}")


def load(p):
    with open(p, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def save(p, header, rows, n_before, cols_before):
    assert len(header) == cols_before, f"column parity broken in {p.name}"
    assert all(len(r) == cols_before for r in rows), f"ragged row in {p.name}"
    print(f"  {p.relative_to(archive)}: {n_before} -> {len(rows)} rows, {len(header)} cols")
    if not commit:
        print("  DRY-RUN: nothing written")
        return
    backups.mkdir(parents=True, exist_ok=True)
    bak = backups / f"{p.name}.bak_5b4524_db2_{ts}"
    shutil.copy2(p, bak)
    print(f"  backup: {bak}")
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(header)
        w.writerows(rows)
    print("  written")


# ---- _master_tech_studies.csv
p = archive / "_master_tech_studies.csv"
h, rows = load(p)
n0, c0 = len(rows), len(h)
assert h == ["tech_id", "study_id"], h
if [TECH, SID] in rows:
    print(f"_master_tech_studies.csv: ({TECH}, {SID}) already present; nothing to add")
else:
    rows.append([TECH, SID])
    assert len(rows) == n0 + 1
    print(f"_master_tech_studies.csv: + ({TECH}, {SID})")
    save(p, h, rows, n0, c0)

# ---- master technologies must already carry ibm-db2 (no new entity is created here)
th, trows = load(archive / "_master_technologies.csv")
assert any(r[th.index("tech_id")] == TECH for r in trows), "ibm-db2 missing from _master_technologies.csv; stop"
print(f"_master_technologies.csv: {TECH} present ({len(trows)} rows); not touched")

# ---- package data/technologies.csv
p = archive / PKG / "data/technologies.csv"
h, rows = load(p)
n0, c0 = len(rows), len(h)
assert set(PKG_ROW) == set(h), f"package header differs: {h}"
i_t = h.index("tech_id")
if any(r[i_t] == TECH for r in rows):
    print(f"{PKG}/data/technologies.csv: {TECH} already present; nothing to add")
else:
    rows.append([PKG_ROW[k] for k in h])
    assert len(rows) == n0 + 1
    print(f"{PKG}/data/technologies.csv: + {TECH}")
    save(p, h, rows, n0, c0)

print("Done." + ("" if commit else "  Re-run with --commit to write."))
