#!/usr/bin/env python3
"""
demo_analysis.py — Validation and summary analysis
Study: NCR: Bringing Highly-Available NT to Transaction-Intensive Production Environments
Aberdeen Group (James Gruener), October 1997
Archive-20 Batch 2 | study_id: ncr-bringing-highly-available-nt-ecb055
"""

import csv
import os
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("ARCHIVAL DATASET VALIDATION")
    print("NCR: Bringing Highly-Available NT to")
    print("Transaction-Intensive Production Environments")
    print("Aberdeen Group | October 1997 | Abstract (252 words)")
    print("=" * 60)

    studies = load_csv("studies.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    observations = load_csv("observations.csv")
    codes = load_csv("codes.csv")

    # ── 1. Study summary ──────────────────────────────────────────
    print("\n[1] STUDY SUMMARY")
    for s in studies:
        print(f"  Title:       {s['title']}")
        print(f"  Author:      {s['author']}")
        print(f"  Date:        {s['date']}")
        print(f"  Type:        {s['type']}")
        print(f"  Importance:  {s['importance']} — {s['importance_rationale'][:80]}...")
        print(f"  Relevance:   {s['relevance']} — {s['relevance_rationale'][:80]}...")
        print(f"  Prescience:  {s['prescience']}")
        print(f"               {s['prescience_rationale'][:90]}...")

    # ── 2. Table counts ───────────────────────────────────────────
    print("\n[2] TABLE COUNTS")
    print(f"  Studies:       {len(studies)}")
    print(f"  Entities:      {len(entities)}")
    print(f"  Technologies:  {len(technologies)}")
    print(f"  Observations:  {len(observations)}")
    print(f"  Codes:         {len(codes)}")

    # ── 3. Observation breakdown ──────────────────────────────────
    print("\n[3] OBSERVATIONS BY TYPE")
    type_counts = defaultdict(int)
    for obs in observations:
        type_counts[obs["observation_type"]] += 1
    for otype, count in sorted(type_counts.items()):
        print(f"  {otype:<35} {count}")

    # ── 4. Referential integrity ──────────────────────────────────
    print("\n[4] REFERENTIAL INTEGRITY CHECK")
    entity_ids = {e["entity_id"] for e in entities} | {""}
    tech_ids = {t["tech_id"] for t in technologies} | {""}
    code_ids = {c["code_id"] for c in codes}

    errors = []
    for obs in observations:
        if obs["entity_id"] not in entity_ids:
            errors.append(f"  [FAIL] entity_id='{obs['entity_id']}' not in entities.csv")
        if obs["tech_id"] not in tech_ids:
            errors.append(f"  [FAIL] tech_id='{obs['tech_id']}' not in technologies.csv")
        if obs["observation_type"] not in code_ids:
            errors.append(f"  [FAIL] observation_type='{obs['observation_type']}' not in codes.csv")
        if obs["methodology_code"] not in code_ids:
            errors.append(f"  [FAIL] methodology_code='{obs['methodology_code']}' not in codes.csv")

    if errors:
        for e in errors:
            print(e)
    else:
        print("  [PASS] All entity_id, tech_id, observation_type, methodology_code references valid")

    # ── 5. Studies completeness ───────────────────────────────────
    print("\n[5] STUDIES.CSV COMPLETENESS")
    required = ["study_id", "title", "author", "date", "type", "subject_domain",
                "methodology", "source_file", "abstract", "license",
                "importance", "importance_rationale", "relevance", "relevance_rationale",
                "prescience", "prescience_rationale"]
    for s in studies:
        missing = [f for f in required if not s.get(f, "").strip()]
        if missing:
            print(f"  [FAIL] Missing fields: {missing}")
        else:
            print("  [PASS] All 16 required fields populated")

    # ── 6. Prescience check ───────────────────────────────────────
    print("\n[6] PRESCIENCE ASSESSMENT")
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"  Viability predictions:  {len(predictions)}")
    print(f"  Actual outcomes:        {len(outcomes)}")
    if not predictions:
        print("  Note: No viability predictions found. Prescience rated 'not-applicable'.")
        print("        This is consistent with the abstract-only format of this document.")

    # ── 7. Entity status summary ──────────────────────────────────
    print("\n[7] ENTITY STATUS SUMMARY")
    for e in entities:
        if e['entity_type'] != 'person':
            status_str = f"{e['status']}"
            successor_str = f" -> {e['successor']}" if e['successor'] else ""
            print(f"  {e['entity_name']:<35} {status_str}{successor_str}")

    # ── 8. Technology lifecycle ───────────────────────────────────
    print("\n[8] TECHNOLOGY LIFECYCLE")
    for t in technologies:
        print(f"  {t['tech_name']:<40} {t['lifecycle_at_study']:<12} -> {t['lifecycle_current']}")

    print("\n" + "=" * 60)
    total_errors = len(errors)
    if total_errors == 0:
        print("VALIDATION RESULT: PASS — 0 integrity errors")
    else:
        print(f"VALIDATION RESULT: FAIL — {total_errors} integrity errors found")
    print("=" * 60)

if __name__ == "__main__":
    main()
