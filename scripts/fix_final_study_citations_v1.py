#!/usr/local/bin/python3
"""fix_final_study_citations_v1.py - write new versions of three Volume 3 finals with the retired or mistyped study ids corrected.

Uses the same four corrections already made in the public copies, and stops unless each result equals its public copy.
Old versions are left alone. Dry run by default; --commit writes."""
import csv, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
F = R.parent / "Kastner_Only/Memoirs, Volume 2/final"
FIX = {"study-1997-hewlett-packard's-strategy-to-surpa-905013": "study-1997-hewlett-packard’s-strategy-to-surpa-905013",
       "study-linuxcare-ab95f6": "study-linuxcare-profile-1999",
       "study-2001-hp-compaq-kastner-insight1-d6dc38": "study-hp-compaq-kastner-insight1-a5a4e0",
       "study-dec-primer-comparing-debit-credit-tests-c30cfa": "study-dec-primer-comparing-debit-credit-tests--c30cfa"}
JOBS = [("COMPAQ_DELL_NARRATIVE_KASTNER_v7-final.md", "COMPAQ_DELL_NARRATIVE_KASTNER_v8-final.md", "compaq-dell-pc-clones-split", 2),
        ("COMPAQ_DEMISE_NARRATIVE_KASTNER_v4-final.md", "COMPAQ_DEMISE_NARRATIVE_KASTNER_v5-final.md", "compaq-long-fall-demise", 2),
        ("the_fault_tolerant_wars_v3_edited.md", "the_fault_tolerant_wars_v4_edited.md", "fault-tolerant-wars", 1)]
csv.field_size_limit(10**9)
S = {r["study_id"] for r in csv.DictReader(open(R / "_master_studies.csv", encoding="utf-8-sig", newline=""))}
assert all(v[6:] in S for v in FIX.values())
out = []
for old, new, pkg, want in JOBS:
    t = (F / old).read_text(encoding="utf-8"); n = 0
    for a, b in FIX.items():
        n += t.count(a); t = t.replace(a, b)
    assert n == want, (old, n)
    assert t == (R / f"kastner-author/2026-kastner-{pkg}/source/original_text.md").read_text(encoding="utf-8"), f"{new} differs from public copy"
    assert not (F / new).exists(), new
    out.append((F / new, t)); print(f"{new}: {n} ids corrected, matches public copy")
if "--commit" in sys.argv:
    for p, t in out: p.write_text(t, encoding="utf-8")
print("COMMITTED" if "--commit" in sys.argv else "DRY RUN")
