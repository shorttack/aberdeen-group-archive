#!/usr/local/bin/python3
"""replace_reel_ocr_text_v1.py - replace the OCR text of court reels 2573 and 2574 with the more accurate reel_ocr_v2 text (Kastner, 2026-12-30).
Same file names and same "## Page N" headings, so page citations still work. Page text is copied unchanged; the header lists the misreadings
found by scripts/check_reel_ocr_v1.py. Dry-run by default; --commit sends the old files to the Trash (git history also has them)."""
import csv, re, shutil, sys, datetime as dt
from pathlib import Path
A = Path.home() / "Archive"; S = A / "aberdeen-group-archive/FLORIDA/sources/courts"; O = A / "Perplexity_Only/ocr_runs"
real = {("2573", "959"), ("2574", "1705")}
for r, n in (("2573", 1968), ("2574", 2491)):
    new = (O / f"reel-{r}_v1/EDS-v-HRS-1992CA003618-reel-{r}.md").read_text(encoding="utf-8"); f = S / f"eds-v-hrs-1992CA003618-reel-{r}-ocr.md"; old = f.read_text(encoding="utf-8")
    pg = lambda t: [int(x) for x in re.findall(r"^## Page (\d+)", t, re.M)]
    assert pg(new) == pg(old) == list(range(1, n + 1)), "page headings differ"
    bad = [p for p in csv.DictReader(open(A / "Perplexity_Only/ocr_check_v1/problems.csv", encoding="utf-8-sig")) if p["reel"] == r and (p["check"] == "KEY" or (p["reel"], p["page"]) in real or "less than 1 second" in p["should_read"])]
    L = [f"- p. {p['page']}: should read \"{p['should_read']}\"; the text has \"{p['new_ocr_reads'].strip()}\"" for p in bad]
    head = (f"# Leon County Clerk microfilm Reel {r} (EDS Federal v. HRS, 1992 CA 003618) - OCR text\n\nSource: Leon County Clerk scan, {n:,} pages; not on GitHub. PDF page N is reel page N.\n\n"
            "Tool: reel_ocr_v2, full mode, run locally on December 22, 2026. It replaced the December 8-14 Tesseract text on December 30, 2026; the earlier text is in the git history. On 11 held-back test pages it scored 97.5 out of 100 for words, against 76.2 for the earlier text.\n\n"
            "Not citation-verified: check every quotation and figure against the page image. Ledger figures are the least reliable.\n\nKnown misreadings, left as they are in the text:\n\n" + "\n".join(L) + "\n\n")
    out = head + "\n" + new[re.search(r"^## Page 1$", new, re.M).start():]
    print(r, "pages", n, "| chars", len(old), "->", len(out), "| known misreadings", len(L)); print(head)
    if "--commit" in sys.argv:
        shutil.move(str(f), str(Path.home() / ".Trash" / f"{f.stem}_old_{dt.datetime.now():%Y%m%d%H%M%S}.md")); f.write_text(out, encoding="utf-8"); assert f.read_text(encoding="utf-8") == out; print("WROTE", f)
if "--commit" not in sys.argv: print("DRY RUN")
