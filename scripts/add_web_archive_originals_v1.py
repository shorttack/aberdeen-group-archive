#!/usr/local/bin/python3
"""add_web_archive_originals_v1.py - file the Web Archive originals found on 2026-12-24 in the public archive, under each study's source/.
Pete's ruling of 2026-12-24: Web Archive downloads may be posted publicly. Files whose origin is not the Web Archive stay in the private repo.
Adds source/original.pdf (or .htm) and source/_raw_text.txt; never overwrites a file. Studies with no folder get one holding source/ only.
Dry-run by default; --commit copies.
"""
import csv, os, shutil, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; V = Path.home() / "Repos/kastner-restricted-sources"; go = "--commit" in sys.argv
S = {r["study_id"]: r for r in csv.DictReader(open(R / "_master_studies.csv", encoding="utf-8", newline=""))}; D = {}
for top in ("other-authors", "kastner-author", "kastner-memoir", "aberdeen-group-inc"):
    for d, ds, _ in os.walk(R / top):
        if "source" in ds or "data" in ds: D.setdefault(os.path.basename(d), Path(d))
n = new = size = 0; skip = []; held = []
for r in csv.DictReader(open(V / "recovered-sources/MANIFEST.csv", encoding="utf-8", newline="")):
    s, rel, at = [r[k] for k in (list(r)[0], list(r)[2], list(r)[3])]
    if s not in S: continue
    if not ("web.archive.org" in at or "/Wayback Machine/" in at): held.append(s); continue
    f = V / rel; d = D.get(s)
    if not d: d = R / ("kastner-author" if "kastner" in S[s]["author"].lower() else "other-authors") / s; new += 1
    q = d / "source" / ("original" + f.suffix.lower())
    if q.exists(): skip.append(s); continue
    n += 1; size += f.stat().st_size; print(q.relative_to(R), "<-", at[-90:])
    if go:
        q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); t = q.parent / "_raw_text.txt"; x = f.parent / "extracted_text.txt"
        if x.exists() and not t.exists(): shutil.copy2(x, t)
print(n, "files,", round(size / 1e6, 1), "MB;", new, "new folders; already had an original:", len(skip), "; not from the Web Archive, left private:", len(held)); print("COPIED" if go else "DRY-RUN")
