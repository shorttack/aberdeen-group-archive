#!/usr/bin/env python3
"""Correct the Safeway v. Consonus facts in the masters and study files (Pete approved 2026-12-23).

Source: the report's own text (source/original_text.md: February 6, 2002; Consonus Salt Lake City facility)
and the court's May 10, 2005 opinion (Inergen Fire Suppression System; jury verdict; contract case).
Was: FM-200, February 22 2002, Portland; "antitrust". Memoir text is NOT changed here.
Dry-run by default; --commit backs up to ../Perplexity_Only/backups and writes. Cell text only: no rows or columns change.
"""
import csv, datetime, io, shutil, sys
from pathlib import Path
csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parent.parent
S = "kastner-author/safeway-damages-report-draft-b502f4"
M = "kastner-memoir/volume-1-ch09-expert-witness-technology-on-trial-1992-2015"
OBS = ("FM-200 fire suppression system discharged on February 22 2002 at Consonus Portland data center",
       "Inergen fire suppression system discharged on February 6 2002 at Consonus Salt Lake City data center")
TECH = ("FM-200 Fire Suppression System", "Inergen Fire Suppression System")
CON = ("hosted Safeway's Teradata system in Portland OR", "hosted Safeway's Teradata system in Salt Lake City UT")
SAF = ("Plaintiff/party in major antitrust and breach-of-contract dispute centered on data-warehousing technology",
       "Plaintiff in Safeway v. Consonus (D. Utah, 2:02-cv-01216), a contract case over damage to its Teradata data warehouse")
CSVS = {"_master_observations.csv": [OBS], "_master_technologies.csv": [TECH], "_known_technologies.csv": [TECH],
        "_master_entities.csv": [CON, SAF], "_known_entities.csv": [CON], "_master_entity_field_conflicts.csv": [SAF],
        f"{S}/data/observations.csv": [OBS], f"{S}/data/technologies.csv": [TECH], f"{S}/data/entities.csv": [CON],
        f"{M}/data/entities.csv": [SAF]}
TEXT = {f"{S}/README.md": [("in Portland, Oregon on February 22, 2002", "in Salt Lake City, Utah on February 6, 2002")],
        f"{S}/schema/schema_org.json": [TECH, CON, ("Portland, Oregon", "Salt Lake City, Utah"), ("February 22, 2002", "February 6, 2002")]}

def main():
    commit = "--commit" in sys.argv
    out, bad = {}, 0
    for rel, subs in CSVS.items():
        raw = (ROOT / rel).read_bytes().decode("utf-8")
        nl = "\r\n" if "\r\n" in raw[:20000] else "\n"
        rows = list(csv.reader(io.StringIO(raw, newline="")))
        new, n = [], 0
        for r in rows:
            q = r
            for a, b in subs:
                q = [c.replace(a, b) for c in q]
            n += q != r
            new.append(q)
        buf = io.StringIO(newline="")
        csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator=nl).writerows(new)
        assert len(rows) == len(new) and [len(r) for r in rows] == [len(r) for r in new]
        print(f"{rel}: rows {len(rows)-1} -> {len(new)-1}, changed {n}")
        bad += n == 0
        if n: out[rel] = buf.getvalue().encode()
    for rel, subs in TEXT.items():
        t = (ROOT / rel).read_bytes().decode(); u = t
        for a, b in subs: u = u.replace(a, b)
        print(f"{rel}: changed {u != t}")
        bad += u == t
        if u != t: out[rel] = u.encode()
    if bad: print(f"NOTE {bad} file(s) had nothing to change")
    if not commit: print("DRY-RUN"); return
    bk = ROOT.parent / "Perplexity_Only/backups" / f"safeway_facts_{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}"
    for rel, data in out.items():
        d = bk / rel; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(ROOT / rel, d)
        (ROOT / rel).write_bytes(data)
    print("COMMITTED; backups", bk)
if __name__ == "__main__": main()
