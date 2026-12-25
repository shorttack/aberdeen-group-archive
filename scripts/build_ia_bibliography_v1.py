#!/usr/bin/env python3
"""build_ia_bibliography_v1.py -- publish the Internet Archive restricted-items log as a bibliography.

Input : /Users/scott/Archive/Kastner_Only/internet-archive/_restricted_items.csv
        (written by scripts/ia_aberdeen_bot_v1.py: archive.org items that mention
         "Aberdeen Group" but could not be downloaded -- lending-only, restricted, no OCR text)
Output: aberdeen-group-inc/references/ia_restricted_mentions.csv   (QUOTE_ALL)
        aberdeen-group-inc/references/ia_restricted_mentions.md    (readable list)
Dry-run default; --commit writes. Rerun any time; output is rebuilt from the log.
Dedupe on identifier. Relevance is a keyword heuristic for reader triage, not a judgment.
"""
import argparse, csv, re, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[1]
SRC = Path("/Users/scott/Archive/Kastner_Only/internet-archive/_restricted_items.csv")
OUTDIR = ARCHIVE / "aberdeen-group-inc" / "references"
COLS = ["identifier", "title", "year", "date", "mediatype", "relevance", "access", "archive_org_url", "found_via", "first_logged"]

NAMESAKE = re.compile(r"concrete|masonry|fireplace|basement|flashing|roofing|stucco|mortar|\bmri\b|magnetic resonance|"
                      r"obstetric|gynaec|world music|rough guide|latitudes|proving ground", re.I)
IT = re.compile(r"comput|software|\bsap\b|internet|e-?business|e-?commerce|information system|network|silicon|digital|"
                r"microsoft|help desk|call cent|data|technolog|privacy|\bit\b|web|electronic|telecom|enterprise|supply chain|"
                r"knowledge|strateg|manag|byte|infoworld|computerworld|forbes|business week|pc ", re.I)
DIRECTORY = re.compile(r"directory|jobbank|job bank|writer'?s market|yearbook|almanac|who'?s who|encyclopedia|handbook of", re.I)

def relevance(title, phase):
    if NAMESAKE.search(title): return "unrelated-namesake"
    if DIRECTORY.search(title): return "reference-directory"
    if IT.search(title): return "it-industry"
    return "unrelated-namesake" if phase == "P2" else "unclear"

def access(reason):
    r = reason.lower()
    if "tls" in r: return "restricted-server"
    if "no ocr" in r: return "no-text"
    if "401" in r or "403" in r: return "lending-only"
    return "unavailable"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); a = ap.parse_args()
    rows = {}
    for r in csv.DictReader(open(SRC, newline="", encoding="utf-8")):
        ident = r["identifier"]
        if ident in rows: continue
        rows[ident] = dict(identifier=ident, title=r["title"].strip() or ident, year=r["year"][:4], date=r["date"][:10],
                           mediatype=r["mediatype"], relevance=relevance(r["title"], r["phase"]), access=access(r["reason"]),
                           archive_org_url=r["details_url"], found_via=r["discovered_via"], first_logged=r["logged_at"][:10])
    out = sorted(rows.values(), key=lambda x: (x["relevance"], -(int(x["year"]) if x["year"].isdigit() else 0), x["title"].lower()))
    rel = Counter(x["relevance"] for x in out); acc = Counter(x["access"] for x in out)
    print(f"{len(out)} items  relevance={dict(rel)}  access={dict(acc)}")
    if not a.commit: print("DRY-RUN -- pass --commit to write"); return
    OUTDIR.mkdir(parents=True, exist_ok=True)
    with open(OUTDIR / "ia_restricted_mentions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(out)
    label = {"it-industry": "Information technology and business", "reference-directory": "Directories and reference works",
             "unclear": "Unclassified", "unrelated-namesake": "Probably unrelated (other organizations named Aberdeen)"}
    md = ["# Internet Archive works mentioning Aberdeen Group (not downloadable)", "",
          "These works on archive.org contain the phrase \"Aberdeen Group\" in their full text but could not be downloaded",
          "for the archive. Most are lending-library books that archive.org lends one copy at a time; a few are restricted",
          "or have no searchable text. They are listed as reference material for researchers, who can borrow or view them",
          "on archive.org.", "",
          f"- Items: {len(out)}", f"- Last rebuilt: {datetime.now(timezone.utc).strftime('%Y-%m-%d')}",
          "- Source: archive.org full-text and metadata search for \"Aberdeen Group\", 1980-2007, run by the archive's harvester.",
          "- Relevance labels are a keyword heuristic for triage only; check the work itself before citing it.",
          "- Machine-readable copy: `ia_restricted_mentions.csv`.", ""]
    for key in ["it-industry", "reference-directory", "unclear", "unrelated-namesake"]:
        grp = [x for x in out if x["relevance"] == key]
        if not grp: continue
        md += [f"## {label[key]} ({len(grp)})", "", "| Year | Title | Access |", "|---|---|---|"]
        for x in grp:
            t = x["title"].replace("|", "/")
            md.append(f"| {x['year'] or 'n.d.'} | [{t}]({x['archive_org_url']}) | {x['access']} |")
        md.append("")
    (OUTDIR / "ia_restricted_mentions.md").write_text("\n".join(md), encoding="utf-8")
    print(f"wrote {OUTDIR}/ia_restricted_mentions.csv and .md")

if __name__ == "__main__":
    sys.exit(main())
