#!/usr/bin/env python3
"""
repoint_florida_sources_mirrors_v1.py: repoint the 82 non-press SOURCES.md
"mirrored:" links (files never committed) to the retention captures listed in
FLORIDA/sources/mirrors/MIRROR-REGISTER.md. Pete's decision, 2026-12-21.

Each  ` — mirrored: [`sources/X`](sources/X)`  becomes
      ` — retention capture [M01](sources/mirrors/MIRROR-REGISTER.md) (private copy)`
and a dated note is added under "## Mirroring pass, August 19, 2026".
Dry-run by default; --commit writes after backing SOURCES.md up to
Perplexity_Only/backups/. Press entries are not touched.

Usage:
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/repoint_florida_sources_mirrors_v1.py            # dry-run
  /usr/local/bin/python3 scripts/repoint_florida_sources_mirrors_v1.py --commit
"""
import argparse, csv, datetime, re, shutil, sys
from pathlib import Path

NOTE = ("\n**Update, December 21, 2026.** The mirror files this pass describes were never committed "
        "to the archive. The 82 non-press sources among them were re-captured on December 21, 2026; "
        "each entry below now points to its retention capture (M01–M82) in "
        "[`sources/mirrors/MIRROR-REGISTER.md`](sources/mirrors/MIRROR-REGISTER.md), which gives "
        "retrieval date, capture status, Wayback copy and checksums. The full captures are held in a "
        "private repository, available on request.\n")
ANCHOR = "## Mirroring pass, August 19, 2026\n"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--archive", default="."); ap.add_argument("--commit", action="store_true")
    a = ap.parse_args(); root = Path(a.archive).resolve(); fl = root / "FLORIDA"
    src = fl / "SOURCES.md"; s = src.read_text(encoding="utf-8")
    rows = list(csv.DictReader(open(fl / "sources/mirrors/MIRROR-CAPTURES-MANIFEST_v3.csv", encoding="utf-8")))
    out, done, missing = s, 0, []
    for r in rows:
        p = re.escape(r["intended_mirror_path"])
        pat = re.compile(r" — mirrored: \[`" + p + r"`\]\(" + p + r"\)")
        new = f" — retention capture [{r['mirror_id']}](sources/mirrors/MIRROR-REGISTER.md) (private copy)"
        out, n = pat.subn(new, out)
        if n == 0: missing.append(r["mirror_id"])
        done += n
    if ANCHOR not in out or "Update, December 21, 2026." in out:
        sys.exit("anchor missing or note already present; nothing written")
    out = out.replace(ANCHOR, ANCHOR + NOTE, 1)
    print(f"links repointed: {done} (manifest rows {len(rows)}); not found: {missing or 'none'}")
    print(f"lines before/after: {s.count(chr(10))} / {out.count(chr(10))}")
    if not a.commit: print("DRY-RUN only; add --commit to write."); return
    bk = root.parent / "Perplexity_Only/backups" / f"SOURCES.md.bak_repoint_{datetime.datetime.utcnow():%Y%m%dT%H%M%SZ}"
    shutil.copy2(src, bk); src.write_text(out, encoding="utf-8"); print("wrote", src, "backup", bk)

if __name__ == "__main__": main()
