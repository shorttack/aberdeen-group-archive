#!/usr/bin/env python3
"""
Demo analysis script for:
The Business Value of Applications Hosting
Aberdeen Group, September 1997
Archival Ingest Skill v13
"""

import os
import csv
import sys
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data')


def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("DEMO ANALYSIS: Business Value of Applications Hosting (e92e09)")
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
    print(f"Domain: {s['subject_domain']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")

    print(f"\nTable summary:")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Observations: {len(observations)}")
    print(f"  Codes:        {len(codes)}")

    obs_types = Counter(o['observation_type'] for o in observations)
    print(f"\nObservations by type:")
    for otype, count in obs_types.most_common():
        print(f"  {otype}: {count}")

    print("\nReferential integrity checks:")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    errors = []
    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            errors.append(f"  MISSING entity_id: {o['entity_id']} in obs {o['obs_id']}")
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            errors.append(f"  MISSING tech_id: {o['tech_id']} in obs {o['obs_id']}")
        if o['observation_type'] not in code_ids:
            errors.append(f"  MISSING obs type: {o['observation_type']}")
        if o['methodology_code'] not in code_ids:
            errors.append(f"  MISSING methodology: {o['methodology_code']}")

    if errors:
        print("  FAILURES:")
        for e in errors:
            print(e)
    else:
        print("  All referential integrity checks PASSED.")

    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"\nPrediction analysis:")
    print(f"  Predictions made: {len(predictions)}")
    print(f"  Actual outcomes: {len(outcomes)}")
    print(f"  Prescience rating: {s['prescience']}")
    print(f"  Note: Category prediction (hosting outsourcing) was correct; specific company (Interliant) failed")

    print(f"\nEntity status summary:")
    for status, count in Counter(e['status'] for e in entities).most_common():
        print(f"  {status}: {count}")

    print(f"\nTech lifecycle (at study / current):")
    for t in technologies:
        print(f"  {t['tech_name'][:35]:35s}: {t['lifecycle_at_study']:12s} -> {t['lifecycle_current']}")

    print("\n" + "=" * 60)
    print("Analysis complete.")
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
