#!/usr/local/bin/python3
"""label_unproven_v1.py - label observations "unproven" when their study has no readable source text (Pete, 2026-12-23).

_master_observations.csv: confidence becomes "unproven"; the old value and the reason go in notes.
_master_studies.csv: "unproven-no-source-text" is added to the methodology tags.
The same change is made in the study folder's data/ files where one exists. No columns, rows or scores change.
To undo for a study once its source is read: --clear STUDY_ID. Dry-run by default; --commit backs up first.
"""
import argparse, collections, csv, datetime as dt, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
TEXT = Path.home() / "Archive/Perplexity_Only/source_check_20261223/text"; TAG = "unproven-no-source-text"
NOTE = re.compile(r"\s*\[unproven 2026-12-23: no readable source text; confidence was '([^']*)'\]")
def main():
    p = argparse.ArgumentParser(); p.add_argument("--clear"); p.add_argument("--expect", type=int); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    R = c.R; S = c.sources(); count = collections.Counter(r["study_id"] for r in c.rows(R / "_master_observations.csv"))
    ids = {a.clear} if a.clear else {s for s in count if len(c.text(S.get(s, []))) <= 600 and not (TEXT / f"{s}.txt").exists()}
    print(len(ids), "studies,", sum(count[i] for i in ids), "observations")
    if a.expect and len(ids) != a.expect: sys.exit(f"ERROR: expected {a.expect} studies; nothing written")
    files = [R / "_master_observations.csv", R / "_master_studies.csv"] + [f for n in ("observations", "studies") for f in R.rglob(f"data/{n}.csv") if f.parent.parent.name in ids]
    new = {}
    for f in files:
        rows, fmt, rt = table(f.read_bytes()); h = rows[0]; si = h.index("study_id"); n = 0; was = collections.Counter()
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        for r in rows[1:]:
            if not r or r[si] not in ids: continue
            if "observations" in f.name:
                ci, ni = h.index("confidence"), h.index("notes"); m = NOTE.search(r[ni])
                if a.clear and m: r[ci] = m.group(1); r[ni] = NOTE.sub("", r[ni]); n += 1
                elif not a.clear and r[ci] != "unproven": was[r[ci]] += 1; r[ni] = f"{r[ni]} [unproven 2026-12-23: no readable source text; confidence was '{r[ci]}']".strip(); r[ci] = "unproven"; n += 1
            elif "methodology" in h:
                mi = h.index("methodology"); t = [x for x in r[mi].split(",") if x.strip() != TAG]; v = ",".join(t if a.clear else t + [("" if not t[-1:] or ", " not in r[mi] else " ") + TAG]).strip(",")
                n += v != r[mi]; r[mi] = v
        print(f"{f.relative_to(R)}: rows {len(rows) - 1} -> {len(rows) - 1}, changed {n}", dict(was) or "")
        if n: new[f] = out(rows, fmt)
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"label_unproven_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in new.items(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(d)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
