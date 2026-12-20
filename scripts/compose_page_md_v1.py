#!/usr/local/bin/python3
"""compose_page_md_v1.py — page-marked Markdown from a searchable PDF's full text layer.

ocr_pdf_v1.sh builds <base>.md from the Tesseract sidecar, so pages that ocrmypdf skipped
(born-digital pages) appear as "[OCR skipped ...]" with no text. This writes every page's text
layer (native text plus OCR text) under "## Page N" markers, in the same header format.

Usage: compose_page_md_v1.py IN_ocr.pdf OUT.md [--note "text"]   (refuses to overwrite OUT.md)
"""
import sys
from pathlib import Path
import fitz

def main() -> int:
    a = sys.argv[1:]
    note = ""
    if "--note" in a:
        i = a.index("--note"); note = a[i + 1]; del a[i:i + 2]
    src, out = Path(a[0]), Path(a[1])
    if out.exists():
        print(f"refuse: {out} exists"); return 1
    d = fitz.open(src)
    base = out.stem
    L = [f"# {base}", "",
         f"_Source: {src.name} · {d.page_count} pages · text layer per page (native text where the PDF has it; "
         f"Tesseract 5 OCR via ocrmypdf --redo-ocr --oversample 300 elsewhere) · local Mac_" + (f"  \n_{note}_" if note else ""), ""]
    for n, pg in enumerate(d, 1):
        t = pg.get_text("text").strip()
        L += ["---", "", f"## Page {n}", "", t if t else "[no text on this page]", ""]
    out.write_text("\n".join(L) + "\n")
    print(f"wrote {out} ({d.page_count} pages, {out.stat().st_size:,} bytes)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
