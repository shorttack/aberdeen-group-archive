#!/usr/local/bin/python3
# v3 (2027-01-01): counts the status "abstract only, no further action" (Aberdeen's summary is held, inside a bulk "Abstracts" study; the full paper is not). Such a row still becomes "in archive" if the full paper is ingested. Replaces v2, which is kept unchanged.
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces check_publications_list_v1.py, which is kept unchanged.
"""check_publications_list_v3.py - tick which of Aberdeen's 1,065 listed publications (1988-1998) are in the archive.

Reads data_sources/aberdeen_publications_1988_1998.csv and _master_studies.csv. Run it after any ingest; it is safe to repeat.
  in_archive = yes when the row's study_id is in the masters, or a study has the same title (over 22 letters and digits) dated within 14 months.
  A row whose study_id has left the masters (merged or retired) is reported and loses its tick.
  Near matches are listed, never ticked: a new product version or a new year's edition often has almost the same title.
--ingest-map FILE   optional CSV with columns harvest_item, study_id, written by the ingest, to turn harvested rows into archive rows.
Dry-run by default; --commit writes, after a backup to ~/Archive/Claude-Only/backups/.
"""
import argparse, collections, csv, datetime as dt, re, shutil, sys
from difflib import SequenceMatcher
from pathlib import Path
R = Path(__file__).resolve().parents[1]; F = R / "data_sources/aberdeen_publications_1988_1998.csv"
def rows(p):
    with open(p, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))
def norm(s): return re.sub(r"[^a-z0-9]+", "", re.sub(r"['\u2019](s)\b", r"\1", s.lower()).replace("&", "and"))
def month(d):
    m = re.match(r"(\d{4})(?:-(\d\d))?", d or ""); return int(m[1]) * 12 + int(m[2] or 6) if m else None
def main():
    a = argparse.ArgumentParser(); a.add_argument("--ingest-map"); a.add_argument("--commit", action="store_true"); a = a.parse_args()
    L = rows(F); S = {s["study_id"]: s for s in rows(R / "_master_studies.csv")}; new = {}
    if a.ingest_map: new = {r["harvest_item"]: r["study_id"] for r in rows(a.ingest_map)}
    T = collections.defaultdict(list)
    for s in S.values(): T[norm(s["title"])].append(s)
    before = collections.Counter(r["status"] for r in L); near = []; lost = []; won = []
    for r in L:
        ids = [i for i in r["study_id"].split("; ") if i]; gone = [i for i in ids if i not in S]
        if gone: lost.append((r["list_no"], gone)); ids = [i for i in ids if i in S]
        if r["status"] != "possible match":
            ids += [new[h] for h in r["harvest_item"].split("; ") if new.get(h) in S and new[h] not in ids]
            t = norm(r["title"]); g = month(r["date"])
            if len(t) > 22: ids += [s["study_id"] for s in T.get(t, ()) if s["study_id"] not in ids and (month(s["date"]) is None or abs(month(s["date"]) - g) <= 14)]
            if ids:
                if r["status"] != "in archive": won.append((r["list_no"], r["title"], ids)); r["match_basis"] = r["match_basis"] or "same title"
                r["status"], r["in_archive"] = "in archive", "yes"
            else:
                r["in_archive"] = ""
                if r["status"] == "in archive": r["status"], r["match_basis"], r["copy"] = "not found", "", ""
                if r["status"] == "not found" and len(t) > 22:
                    for k, v in T.items():
                        if abs(len(k) - len(t)) < 12 and SequenceMatcher(None, k, t).quick_ratio() > .9 and SequenceMatcher(None, k, t).ratio() > .9: near.append((r["list_no"], r["date"], r["title"], v[0]["study_id"], v[0]["date"]))
        r["study_id"] = "; ".join(ids)
    after = collections.Counter(r["status"] for r in L); print(f"{len(L)} publications (rows before and after are the same)")
    for k in ("in archive", "harvested, not yet ingested", "abstract only, no further action", "possible match", "not found"): print(f"  {k}: {before[k]} -> {after[k]}")
    for h, X in (("Newly ticked", won), ("Study IDs no longer in the masters", lost), ("Near matches to check by eye (not ticked)", near)):
        print(f"{h}: {len(X)}"); [print("  ", *x, sep=" | ") for x in X]
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Claude-Only/backups" / f"publications_list_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True); shutil.copy2(F, b / F.name)
    with open(F, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, L[0].keys(), quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(L)
    print("WRITTEN; backup", b)
if __name__ == "__main__": main()
