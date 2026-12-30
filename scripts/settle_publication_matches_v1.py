#!/usr/local/bin/python3
"""settle_publication_matches_v1.py - settle the 24 possible matches in the 1988-1998 publications list (Kastner, 2026-12-30).
Decided from the title, date, author and type of each row, its neighbours in the list, and the held text. Dry-run by default; --commit writes after a backup."""
import csv, collections, datetime as dt, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; F = R / "data_sources/aberdeen_publications_1988_1998.csv"
YES = {"106": "enterprise-continuity-management-ecm-whi-da7064", "138": "condor-technology-solutions-the-whole-is-545e7f", "149": "serviceware-inc-acdf14", "410": "intershop-9b2d80", "450": "saleslogix-corp-53fd19", "599": "novells-intranetware-look-what-youve-got-90e657"}
NO = {"39": "held FirePond profile is a different one, September 1999", "202": "held profile is list no. 156", "227": "held impact is list no. 458", "246": "held profile is list no. 370", "328": "held profile is a later edition, October 1999", "330": "held profile is list no. 409", "425": "held profile is list no. 508", "461": "held viewpoint is list no. 415", "565": "held profile is list no. 599; this is a separate impact", "646": "held profile is list no. 612", "658": "held profile is list no. 530", "670": "held page is the later guide for ERP implementations", "790": "held profile is list no. 816", "791": "held profile is list no. 816", "798": "held viewpoint is list no. 754", "833": "held report is the 1996 edition, list no. 681", "834": "held report is the 1996 edition, list no. 681", "961": "held document is a slide set of about 1995, not the viewpoint"}
raw = F.read_bytes(); nl = "\r\n" if b"\r\n" in raw else "\n"; L = list(csv.DictReader(raw.decode("utf-8-sig").splitlines(True))); S = {r["study_id"] for r in csv.DictReader(open(R / "_master_studies.csv", encoding="utf-8-sig"))}
assert {r["list_no"] for r in L if r["status"] == "possible match"} == set(YES) | set(NO) and set(YES.values()) <= S
b = collections.Counter(r["status"] for r in L)
for r in L:
    n = r["list_no"]
    if n in YES: r.update(status="in archive", in_archive="yes", study_id=YES[n], match_basis="checked 2026-12-30: same publication")
    elif n in NO: r.update(status="not found", in_archive=next(x["in_archive"] for x in L if x["status"] == "not found" and x["list_no"] not in NO), study_id="", copy="", harvest_item="", internet_archive_url="", match_basis="checked 2026-12-30: " + NO[n])
print("rows", len(L), "->", len(L), b, "->", collections.Counter(r["status"] for r in L))
if "--commit" in sys.argv:
    shutil.copy2(F, R.parent / f"Perplexity_Only/backups/aberdeen_publications_1988_1998_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}.csv")
    with open(F, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, fieldnames=list(L[0]), quoting=csv.QUOTE_ALL, lineterminator=nl); w.writeheader(); w.writerows(L)
    print("WROTE")
else: print("DRY RUN")
