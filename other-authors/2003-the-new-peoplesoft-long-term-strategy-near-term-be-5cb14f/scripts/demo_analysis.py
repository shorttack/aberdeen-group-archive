#!/usr/bin/env python3
"""
demo_analysis.py — Validation script for:
  The New PeopleSoft: Long-Term Strategy, Near-Term Benefits
  Aberdeen Group, October 2, 2003
  Study ID: 2003-the-new-peoplesoft-long-term-strategy-near-term-be-5cb14f
"""

import os
import sys
import csv
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
DATA = os.path.join(ROOT, 'data')


def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("DEMO ANALYSIS — New PeopleSoft Strategy InSight (5cb14f)")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    s = studies[0]
    print(f"\nStudy: {s['title']}")
    print(f"Author: {s['author']}")
    print(f"Date: {s['date']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")

    print(f"\nEntities: {len(entities)}")
    for e in entities:
        succ = (' → ' + e['successor']) if e['successor'] else ''
        print(f"  - {e['entity_name']} ({e['status']}){succ}")

    print(f"\nTechnologies: {len(technologies)}")
    for t in technologies:
        print(f"  - {t['tech_name']} [{t['lifecycle_at_study']} → {t['lifecycle_current']}]")

    print(f"\nObservations: {len(observations)}")
    obs_types = Counter(o['observation_type'] for o in observations)
    for otype, count in obs_types.most_common():
        print(f"  {otype}: {count}")

    # Referential integrity
    print("\n--- Referential Integrity ---")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}
    errors = 0

    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            print(f"  [ERROR] {o['obs_id']}: entity_id '{o['entity_id']}' not in entities.csv")
            errors += 1
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            print(f"  [ERROR] {o['obs_id']}: tech_id '{o['tech_id']}' not in technologies.csv")
            errors += 1
        if o['observation_type'] not in code_ids:
            print(f"  [ERROR] {o['obs_id']}: observation_type '{o['observation_type']}' not in codes.csv")
            errors += 1
        if o['methodology_code'] and o['methodology_code'] not in code_ids:
            print(f"  [ERROR] {o['obs_id']}: methodology_code '{o['methodology_code']}' not in codes.csv")
            errors += 1

    if errors == 0:
        print("  All referential integrity checks PASSED.")

    # Prediction accuracy
    print("\n--- Prediction Accuracy ---")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    actuals = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [a for a in actuals if a['confidence'] == 'verified']
    print(f"  Viability predictions: {len(predictions)}")
    print(f"  Verified actual outcomes: {len(verified)}")
    print(f"\n  Prescience: {s['prescience'].upper()}")
    print(f"  {s['prescience_rationale']}")

    print("\n  Oracle acquisition context:")
    print("    Oracle completed hostile takeover of PeopleSoft: Dec 2004, $10.3B ($26.50/share)")
    print("    JDE EnterpriseOne: still actively sold by Oracle as of 2026 (near-term benefit CONFIRMED)")
    print("    PeopleSoft ERP: still supported by Oracle under PeopleSoft brand (near-term benefit CONFIRMED)")

    print("\n" + "=" * 60)
    print(f"Validation complete. Errors: {errors}")
    return errors


if __name__ == '__main__':
    sys.exit(main())
