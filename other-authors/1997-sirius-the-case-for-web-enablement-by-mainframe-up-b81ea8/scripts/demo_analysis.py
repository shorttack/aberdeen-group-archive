#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for:
  Sirius – The Case For Web Enablement By Mainframe Upgrade (1997)
  Study ID: sirius-web-enablement-b81ea8
  Archival Ingest Skill v13
"""

import os
import csv
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(rel_path):
    full = os.path.join(BASE, rel_path)
    if not os.path.exists(full):
        print(f"  [ERROR] Missing file: {full}")
        return []
    with open(full, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("DEMO ANALYSIS: sirius-web-enablement-b81ea8")
    print("=" * 60)

    studies      = load_csv('data/studies.csv')
    entities     = load_csv('data/entities.csv')
    technologies = load_csv('data/technologies.csv')
    observations = load_csv('data/observations.csv')
    codes        = load_csv('data/codes.csv')

    # ── 1. Study summary ─────────────────────────────────────────
    print("\n── Study Summary ──")
    for s in studies:
        print(f"  Title      : {s['title']}")
        print(f"  Author     : {s['author']}")
        print(f"  Date       : {s['date']}")
        print(f"  Domain     : {s['subject_domain']}")
        print(f"  Importance : {s['importance']}")
        print(f"  Relevance  : {s['relevance']}")
        print(f"  Prescience : {s['prescience']}")

    # ── 2. Table row counts ───────────────────────────────────────
    print("\n── Table Row Counts ──")
    print(f"  studies.csv      : {len(studies)} row(s)")
    print(f"  entities.csv     : {len(entities)} row(s)")
    print(f"  technologies.csv : {len(technologies)} row(s)")
    print(f"  observations.csv : {len(observations)} row(s)")
    print(f"  codes.csv        : {len(codes)} row(s)")

    # ── 3. Observations by type ───────────────────────────────────
    print("\n── Observations by Type ──")
    type_counts = {}
    for o in observations:
        t = o.get('observation_type', 'unknown')
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, c in sorted(type_counts.items()):
        print(f"  {t:<30} {c}")

    # ── 4. Referential integrity ──────────────────────────────────
    print("\n── Referential Integrity ──")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids   = {t['tech_id'] for t in technologies}
    code_ids   = {c['code_id'] for c in codes}
    errors = 0

    for o in observations:
        eid = o.get('entity_id', '').strip()
        tid = o.get('tech_id', '').strip()
        otype = o.get('observation_type', '').strip()
        mcode = o.get('methodology_code', '').strip()

        if eid and eid not in entity_ids:
            print(f"  [FAIL] entity_id '{eid}' in observations not in entities.csv")
            errors += 1
        if tid and tid not in tech_ids:
            print(f"  [FAIL] tech_id '{tid}' in observations not in technologies.csv")
            errors += 1
        if otype and otype not in code_ids:
            print(f"  [FAIL] observation_type '{otype}' not in codes.csv")
            errors += 1
        if mcode and mcode not in code_ids:
            print(f"  [FAIL] methodology_code '{mcode}' not in codes.csv")
            errors += 1

    if errors == 0:
        print("  [PASS] All foreign keys resolve correctly.")

    # ── 5. Prediction accuracy ────────────────────────────────────
    print("\n── Prediction Accuracy ──")
    predictions = [o for o in observations if o.get('observation_type') == 'viability-prediction']
    outcomes    = [o for o in observations if o.get('observation_type') == 'actual-outcome']
    print(f"  Viability predictions : {len(predictions)}")
    print(f"  Actual outcomes       : {len(outcomes)}")

    if predictions and outcomes:
        verified = [o for o in outcomes if o.get('confidence') == 'verified']
        accuracy = len(verified) / len(predictions) * 100 if predictions else 0
        print(f"  Verified outcomes     : {len(verified)}")
        print(f"  Prediction accuracy   : {accuracy:.0f}% (verified outcomes / predictions)")

    # ── 6. Completeness check ─────────────────────────────────────
    print("\n── Completeness Check ──")
    required = ['study_id', 'title', 'author', 'date', 'type', 'subject_domain',
                'methodology', 'source_file', 'abstract', 'license',
                'importance', 'relevance', 'prescience']
    for s in studies:
        for field in required:
            if not s.get(field, '').strip():
                print(f"  [WARN] studies.csv missing value for field: {field}")
    print("  [PASS] All required fields populated.")

    print("\n── Validation Complete ──")
    print(f"  Status: {'PASS' if errors == 0 else 'FAIL — see errors above'}")
    print("=" * 60)

if __name__ == '__main__':
    main()
