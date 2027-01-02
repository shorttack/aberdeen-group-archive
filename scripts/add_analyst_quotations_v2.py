#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces add_analyst_quotations_v1.py, which is kept unchanged.
"""add_analyst_quotations_v2.py - add press quotations found in Internet Archive magazine scans to the two quotation tables.

Peter S. Kastner's go to kastner-author/quotations/kastner_quotes_clean.csv; other Aberdeen analysts' go to aberdeen-group-inc/quotations/aberdeen_analyst_quotes.csv.
--input is quotes_new.json: quotations already matched word for word to the scan, dated, and joined where two scans carry the same issue.
Nothing is scored: score, outcome and verdict fields stay blank. Only the quotation and one sentence of context are written; the magazine text stays private.
Dry-run by default; --commit backs up first. Refuses rows whose quotation is already in the table.
"""
import argparse, collections as C, csv, datetime as dt, io, json, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
from study_files_sync_v1 import table, out
HERE = Path(__file__).resolve().parent.parent
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
BASIS = {"issue": "", "page header": " Issue date read from a page header nearby.", "month": " Dated to the month.", "year only": " Dated to the year only."}
def main():
    p = argparse.ArgumentParser(); p.add_argument("--input", required=True); p.add_argument("--root", default=str(HERE)); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = Path(a.root); Q = json.load(open(a.input))
    F = {"kastner_quotation": R / "kastner-author/quotations/kastner_quotes_clean.csv", "quotation": R / "aberdeen-group-inc/quotations/aberdeen_analyst_quotes.csv"}; new = {}
    for col, f in F.items():
        rows, fmt, ok = table(f.read_bytes()); h = rows[0]; ix = h.index
        if not ok: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        have = {n(r[ix(col)]) for r in rows[1:]}; num = [int(re.sub(r"\D", "", r[ix("row_id")])) for r in rows[1:]]; top = max(num, default=0); seq = max([int(r[ix("article_seq")]) for r in rows[1:] if r[ix("article_seq")].isdigit()], default=0); art = {}; add = []; skip = 0
        for q in Q:
            k = q["a"] == "Peter S. Kastner"
            if k != (col == "kastner_quotation"): continue
            if n(q["q"]) in have: skip += 1; continue
            have.add(n(q["q"])); m = q["m"]; pub = re.sub(r"\s+(Vol\.? .*|\d{4}-\d\d.*|- (January|February|March|April|May|June|July|August|September|October|November|December).*)$", "", q["publication"]).strip()
            if pub.startswith("Microfilm newspaper"): pub = "Newspaper on microfilm"
            u = q.get("url") or f"https://archive.org/details/{q["identifier"]}"; top += 1; g = (q["identifier"], q["date"], m.get("headline") or "")
            if g not in art: seq += 1; art[g] = seq
            yrs = re.search(r"\d+", str(m.get("years") or "")); pred = bool(m.get("predictive"))
            v = {"row_id": str(top) if k else f"AQ-{top:05d}", "article_seq": str(art[g]), "date": q["date"], "headline": re.sub(r"\s+", " ", m.get("headline") or "").strip(), "publication": pub, "author": re.sub(r"\s+", " ", m.get("reporter") or "").strip(), "content_type": q.get("content_type", "press-article"), col: q["q"],
                 "immediate_context": f"{re.sub(chr(92) + 's+', ' ', m.get('about') or '').strip()} [{"" if q.get("url") and not q.get("scan") else "Machine-read scan: check the page image before printing."}{BASIS[q['basis']]}{' Source: ' + u if k else ''}]", "is_predictive": "yes" if pred else "no", "forecast_horizon_years": "" if pred else "0", "theme": m.get("theme") or "", "decade": q["date"][:3] + "0s", "analyst": q["a"], "analyst_title": re.sub(r"^(an?|the)\s+", "", re.sub(r"\s+", " ", m.get("title") or "").strip(" ,"), flags=re.I), "source_url": u}
            v["immediate_context"] = v["immediate_context"].replace("[ ", "[").replace(" []", "").strip()
            add.append([v.get(c, "") for c in h])
        print(f"{f.relative_to(R)}: {len(rows) - 1:,} -> {len(rows) - 1 + len(add):,} (already there {skip})"); new[f] = (out(rows + add, fmt), add, h)
    if not a.commit:
        d = Path(a.input).resolve().parent / "dryrun"; d.mkdir(exist_ok=True)
        for f, (b, add, h) in new.items():
            s = io.StringIO(newline=""); w = csv.writer(s, quoting=csv.QUOTE_ALL); w.writerow(h); w.writerows(add); (d / f"new_{f.name}").write_text(s.getvalue(), encoding="utf-8")
        print("DRY-RUN; proposed rows in", d); return
    b = R.parent / "Claude-Only/backups" / f"add_analyst_quotations_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
    for f, (z, _, _) in new.items(): shutil.copy2(f, b / f.name); f.write_bytes(z)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
