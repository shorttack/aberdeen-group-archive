#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for:
  Solving the Needs of Integrated Contact Centers with HP Smart Contact (1997)
  Study ID: hp-smart-contact-b3c359
  Archival Ingest Skill v13
"""

import os
import csv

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
    print("DEMO ANALYSIS: hp-smart-contact-b3c359")
    print("=" * 60)

    studies      = load_csv('data/studies.csv')
    entities     = load_csv('data/entities.csv')
    technologies = load_csv('data/technologies.csv')
    observations = load_csv('data/observations.csv')
    codes        = load_csv('data/codes.csv')

    print("\n── Study Summary ──")
    for s in studies:
        print(f"  Title      : {s['title']}")
        print(f"  Author     : {s['author']}")
        print(f"  Date       : {s['date']}")
        print(f"  Domain     : {s['subject_domain']}")
        print(f"  Importance : {s['importance']}")
        print(f"  Relevance  : {s['relevance']}")
        print(f"  Prescience : {s['prescience']}")

    print("\n── Table Row Counts ──")
    print(f"  studies.csv      : {len(studies)} row(s)")
    print(f"  entities.csv     : {len(entities)} row(s)")
    print(f"  technologies.csv : {len(technologies)} row(s)")
    print(f"  observations.csv : {len(observations)} row(s)")
    print(f"  codes.csv        : {len(codes)} row(s)")

    print("\n── Observations by Type ──")
    type_counts = {}
    for o in observations:
        t = o.get('observation_type', 'unknown')
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, c in sorted(type_counts.items()):
        print(f"  {t:<30} {c}")

    print("\n── Referential Integrity ──")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids   = {t['tech_id'] for t in technologies}
    code_ids   = {c['code_id'] for c in codes}
    errors = 0

    for o in observations:
        eid   = o.get('entity_id', '').strip()
        tid   = o.get('tech_id', '').strip()
        otype = o.get('observation_type', '').strip()
        mcode = o.get('methodology_code', '').strip()
        if eid and eid not in entity_ids:
            print(f"  [FAIL] entity_id '{eid}' not in entities.csv"); errors += 1
        if tid and tid not in tech_ids:
            print(f"  [FAIL] tech_id '{tid}' not in technologies.csv"); errors += 1
        if otype and otype not in code_ids:
            print(f"  [FAIL] observation_type '{otype}' not in codes.csv"); errors += 1
        if mcode and mcode not in code_ids:
            print(f"  [FAIL] methodology_code '{mcode}' not in codes.csv"); errors += 1

    if errors == 0:
        print("  [PASS] All foreign keys resolve correctly.")

    print("\n── Prediction Accuracy ──")
    predictions = [o for o in observations if o.get('observation_type') == 'viability-prediction']
    outcomes    = [o for o in observations if o.get('observation_type') == 'actual-outcome']
    print(f"  Viability predictions : {len(predictions)}")
    print(f"  Actual outcomes       : {len(outcomes)}")
    verified_neg = [o for o in outcomes if 'exited' in o.get('metric_value','').lower()
                    or 'discontinued' in o.get('metric_value','').lower()]
    if verified_neg:
        print(f"  Note: HP Smart Contact prediction did NOT materialize — HP exited contact center software market.")

    print("\n── Validation Complete ──")
    print(f"  Status: {'PASS' if errors == 0 else 'FAIL'}")
    print("=" * 60)

if __name__ == '__main__':
    main()
