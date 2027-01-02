#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces import_florida_originals_v1.py, which is kept unchanged.
"""import_florida_originals_v2.py — copy outside-only FLORIDA originals into the archive, off GitHub.

Kastner direction, 2026-12-20: "Bring the outside-only Auditor General and presentment originals
into the archive off GitHub."

Copies (never moves) from ~/Downloads/FLORIDA:
  * the Auditor General office's original scans (Sept. 5, 2026 delivery) for 11178, 11619, 12061,
    13256 SSAF / vol. 1 / vol. 2  ->  FLORIDA/PDFs/auditor-general/originals/AG-<n>.pdf
  * the Aug. 11, 2026 delivery held only outside the archive (12583, 12656, 12886, 13287):
    searchable PDF -> FLORIDA/PDFs/auditor-general/AG-<n>_ocr.pdf
    OCR text       -> FLORIDA/sources/auditor-general/<n>.md
  * the Leon County Clerk's original presentment scan (PaperStream fi-8170, 63 pp.)
    -> FLORIDA/PDFs/courts/Leon-County-Grand-Jury-Presentment-1993-08-18-original-scan.pdf

Every destination is git-ignored (off GitHub); --commit adds the .gitignore lines needed (backup first).
Dry-run by default. Refuses to overwrite. Verifies sha256 of each copy against its source.
Prints file and byte counts before/after. Deterministic.
"""
from __future__ import annotations
import argparse, hashlib, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

HOME = Path.home()
REPO = HOME / "Desktop/Archive/aberdeen-group-archive"
FL = REPO / "FLORIDA"
DL = HOME / "Downloads/FLORIDA"
AGR = DL / "Auditor General reports"
BACKUPS = HOME / "Desktop/Archive/Claude-Only/backups"

PLAN = [  # (source, destination relative to FLORIDA/)
    (DL / "11178.pdf", "PDFs/auditor-general/originals/AG-11178.pdf"),
    (DL / "11619.pdf", "PDFs/auditor-general/originals/AG-11619.pdf"),
    (DL / "12061.pdf", "PDFs/auditor-general/originals/AG-12061.pdf"),
    (DL / "13256 SSAF.pdf", "PDFs/auditor-general/originals/AG-13256.pdf"),
    (DL / "13256 vol 1 of 2.pdf", "PDFs/auditor-general/originals/AG-13256-vol1.pdf"),
    (DL / "13256 vol 2 of 2.pdf", "PDFs/auditor-general/originals/AG-13256-vol2.pdf"),
    (AGR / "sources/12583_ocr.pdf", "PDFs/auditor-general/AG-12583_ocr.pdf"),
    (AGR / "sources/12656_ocr.pdf", "PDFs/auditor-general/AG-12656_ocr.pdf"),
    (AGR / "sources/12886_ocr.pdf", "PDFs/auditor-general/AG-12886_ocr.pdf"),
    (AGR / "sources/13287_ocr.pdf", "PDFs/auditor-general/AG-13287_ocr.pdf"),
    (AGR / "OCR/12583.md", "sources/auditor-general/12583.md"),
    (AGR / "OCR/12656.md", "sources/auditor-general/12656.md"),
    (AGR / "OCR/12886.md", "sources/auditor-general/12886.md"),
    (AGR / "OCR/13287.md", "sources/auditor-general/13287.md"),
    (DL / "Presentment_-_08-18-1993.pdf", "PDFs/courts/Leon-County-Grand-Jury-Presentment-1993-08-18-original-scan.pdf"),
]
GITIGNORE_BLOCK = [
    "",
    "# Added 2026-12-20 (import_florida_originals_v1): outside-only originals, kept off GitHub",
    "FLORIDA/PDFs/auditor-general/originals/",
    "FLORIDA/sources/auditor-general/",
]

def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()

def ignored(rel: str) -> bool:
    r = subprocess.run(["git", "-C", str(REPO), "check-ignore", "-q", f"FLORIDA/{rel}"])
    return r.returncode == 0

def count(root: Path) -> tuple[int, int]:
    fs = [p for p in root.rglob("*") if p.is_file()]
    return len(fs), sum(p.stat().st_size for p in fs)

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true", help="copy files and edit .gitignore (default: dry run)")
    a = ap.parse_args()
    n0, b0 = count(FL)
    print(f"FLORIDA/ before: {n0} files, {b0:,} bytes")
    problems = 0
    for src, rel in PLAN:
        dst = FL / rel
        state = "ok"
        if not src.is_file():
            state = "MISSING SOURCE"; problems += 1
        elif dst.exists():
            state = "DEST EXISTS (refuse)"; problems += 1
        print(f"  [{state}] {src.stat().st_size if src.is_file() else 0:>12,}  {src.relative_to(HOME)}  ->  FLORIDA/{rel}")
    gi = REPO / ".gitignore"
    gi_text = gi.read_text()
    need_gi = [l for l in GITIGNORE_BLOCK[2:] if l not in gi_text.splitlines()]
    print(f".gitignore lines to add: {need_gi or 'none'}")
    if problems:
        print(f"ABORT: {problems} problem(s); nothing written."); return 1
    if not a.commit:
        print("DRY RUN — re-run with --commit to copy."); return 0
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if need_gi:
        bdir = BACKUPS / f"import_florida_originals_{ts}"; bdir.mkdir(parents=True, exist_ok=False)
        shutil.copy2(gi, bdir / "gitignore.bak")
        with gi.open("a") as f:
            f.write("\n".join(GITIGNORE_BLOCK[:2] + need_gi) + "\n")
        print(f".gitignore backed up to {bdir} and updated")
    for src, rel in PLAN:
        dst = FL / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        s1, s2 = sha(src), sha(dst)
        ok = s1 == s2
        ig = ignored(rel)
        print(f"  {'VERIFIED' if ok else 'HASH MISMATCH'}  {'off-GitHub' if ig else 'NOT IGNORED'}  {s2[:16]}  FLORIDA/{rel}")
        if not ok or not ig:
            problems += 1
    n1, b1 = count(FL)
    print(f"FLORIDA/ after: {n1} files (+{n1-n0}), {b1:,} bytes (+{b1-b0:,})")
    print("RESULT:", "PASS" if not problems else f"FAIL ({problems})")
    return 0 if not problems else 2

if __name__ == "__main__":
    sys.exit(main())
