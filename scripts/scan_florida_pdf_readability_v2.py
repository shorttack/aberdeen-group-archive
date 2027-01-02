#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): reports go to Claude-Only instead of Perplexity_Only. Replaces scan_florida_pdf_readability_v1.py, which is kept unchanged.
"""scan_florida_pdf_readability_v2.py — read-only check that every FLORIDA source PDF is machine-readable.

For each PDF under FLORIDA/ (skipping the DCS intake run folders, which hold staged copies of the
DCF originals) it records: opens?, encrypted?, page count, pages with a usable text layer
(>= MIN_CHARS characters), median characters per page, and whether a companion page-marked text
file exists (OCR .md / sidecar / OCR'd twin PDF). Verdict per file:
  text-layer      every page (or nearly) has text in the PDF itself
  companion-text  the PDF lacks text but a page-marked text file exists for it
  partial         some pages lack text and no companion covers them
  needs-ocr       no usable text and no companion
  error           cannot be opened
Writes ONLY to ~/Desktop/Archive/Claude-Only/audits/florida_pdf_readability_<UTC>/
(report.md + scan.csv, QUOTE_ALL). Deterministic.
"""
from __future__ import annotations
import csv, re, statistics, sys
from datetime import datetime, timezone
from pathlib import Path
import fitz  # PyMuPDF

REPO = Path.home() / "Desktop/Archive/aberdeen-group-archive"
FL = REPO / "FLORIDA"
MIN_CHARS = 50          # a page with fewer characters than this counts as "no text"
GOOD_SHARE = 0.95       # share of pages with text to call the PDF itself readable
SKIP_DIR = re.compile(r"/run_\d{8}t\d{6}z_[a-z]+/", re.I)

# companions that do not sit next to the PDF
MANUAL = {
    "PDFs/courts/EDS-v-HRS-1992CA003618-reel-2573.pdf": "sources/courts/eds-v-hrs-1992CA003618-reel-2573-ocr.md",
    "PDFs/courts/EDS-v-HRS-1992CA003618-reel-2573_ocr.pdf": "sources/courts/eds-v-hrs-1992CA003618-reel-2573-ocr.md",
    "PDFs/courts/EDS-v-HRS-1992CA003618-reel-2574.pdf": "sources/courts/eds-v-hrs-1992CA003618-reel-2574-ocr.md",
    "PDFs/courts/EDS-v-HRS-1992CA003618-reel-2574_ocr.pdf": "sources/courts/eds-v-hrs-1992CA003618-reel-2574-ocr.md",
    "PDFs/courts/EDS-v-HRS-1992CA003618-complaint-1992-08-21.pdf": "sources/courts/eds-v-hrs-1992CA003618-complaint-1992-08-21-ocr.md",
    "PDFs/courts/EDS-v-HRS-1992CA003618-complaint-1992-08-21_ocr.pdf": "sources/courts/eds-v-hrs-1992CA003618-complaint-1992-08-21-ocr.md",
    "PDFs/courts/Leon-County-Grand-Jury-Presentment-1993-08-18-original-scan.pdf": "sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md",
    "Leon-County-Grand-Jury-Presentment-1993-08-18.pdf": "sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md",
    "PDFs/records-requests/2026-FNS-07231-F-final-response.pdf": "sources/records-requests/2026-FNS-07231-F-final-response.txt",
    "PDFs/IBM-ENUS190-125-ES9000-announcement-1990-09-05.pdf": "sources/ibm-enus190-125-es9000-announcement-1990-09-05.txt",
    "PDFs/auditor-general/AG-12583_ocr.pdf": "sources/auditor-general/12583.md",
    "PDFs/auditor-general/AG-12656_ocr.pdf": "sources/auditor-general/12656.md",
    "PDFs/auditor-general/AG-12886_ocr.pdf": "sources/auditor-general/12886.md",
    "PDFs/auditor-general/AG-13287_ocr.pdf": "sources/auditor-general/13287.md",
}

def companion(rel: str, p: Path) -> str:
    if rel in MANUAL and (FL / MANUAL[rel]).exists():
        return MANUAL[rel]
    stem = p.stem.removesuffix("_ocr").removesuffix("_fixed")
    folder = p.parent.parent if p.parent.name == "originals" else p.parent
    for cand in (folder / f"{stem}.md", folder / f"{stem}.sidecar.txt", folder / f"{stem}_ocr.pdf"):
        if cand.exists() and cand != p:
            return str(cand.relative_to(FL))
    return ""

def scan(p: Path) -> dict:
    out = {"opens": "no", "encrypted": "", "pages": 0, "text_pages": 0, "median_chars": 0, "error": ""}
    try:
        with fitz.open(p) as d:
            out["opens"] = "yes"
            out["encrypted"] = "yes" if d.needs_pass else "no"
            if d.needs_pass:
                return out
            counts = [len(pg.get_text("text").strip()) for pg in d]
            out["pages"] = len(counts)
            out["text_pages"] = sum(c >= MIN_CHARS for c in counts)
            out["median_chars"] = int(statistics.median(counts)) if counts else 0
    except Exception as e:  # noqa: BLE001
        out["error"] = f"{type(e).__name__}: {e}"[:200]
    return out

def main() -> int:
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    od = Path.home() / f"Desktop/Archive/Claude-Only/audits/florida_pdf_readability_{ts}"
    od.mkdir(parents=True, exist_ok=False)
    pdfs = sorted(p for p in FL.rglob("*") if p.suffix.lower() == ".pdf" and p.is_file())
    skipped = [p for p in pdfs if SKIP_DIR.search(str(p))]
    pdfs = [p for p in pdfs if p not in skipped]
    rows = []
    for i, p in enumerate(pdfs, 1):
        rel = str(p.relative_to(FL))
        print(f"  [{i}/{len(pdfs)}] {rel}", flush=True)
        r = {"path": rel, "bytes": p.stat().st_size, **scan(p)}
        comp = companion(rel, p)
        r["companion_text"] = comp
        share = (r["text_pages"] / r["pages"]) if r["pages"] else 0
        r["text_share"] = f"{share:.3f}"
        if r["opens"] != "yes" or r["error"] or r["encrypted"] == "yes":
            v = "error"
        elif share >= GOOD_SHARE:
            v = "text-layer"
        elif comp:
            v = "companion-text"
        elif share > 0:
            v = "partial"
        else:
            v = "needs-ocr"
        r["verdict"] = v
        rows.append(r)
    cols = ["verdict", "path", "pages", "text_pages", "text_share", "median_chars", "companion_text",
            "opens", "encrypted", "bytes", "error"]
    with (od / "scan.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_ALL); w.writeheader()
        w.writerows({k: r[k] for k in cols} for r in rows)
    from collections import Counter
    c = Counter(r["verdict"] for r in rows)
    L = [f"# FLORIDA PDF readability scan — {ts}", "",
         f"PDFs scanned: {len(rows)} ({sum(r['pages'] for r in rows):,} pages). Skipped {len(skipped)} staged copies inside DCS intake run folders.",
         f"A page counts as text-bearing at ≥ {MIN_CHARS} characters; a PDF is 'text-layer' at ≥ {GOOD_SHARE:.0%} such pages.", "",
         "| Verdict | PDFs |", "|---|---:|"] + [f"| {k} | {c[k]} |" for k in ["text-layer", "companion-text", "partial", "needs-ocr", "error"]]
    L += ["", "## Files needing attention", "", "| Verdict | File | Pages | Text pages | Companion |", "|---|---|---:|---:|---|"]
    for r in rows:
        if r["verdict"] in ("partial", "needs-ocr", "error") or (r["verdict"] == "text-layer" and float(r["text_share"]) < 1):
            L.append(f"| {r['verdict']} | `{r['path']}` | {r['pages']} | {r['text_pages']} | `{r['companion_text']}` |")
    (od / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:12])); print(f"-> {od}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
