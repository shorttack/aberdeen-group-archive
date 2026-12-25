#!/usr/bin/env python3
"""
Demo analysis script for:
Sun Workgroup Servers: Balancing Competition and Coexistence With Wintel Rivals
Aberdeen Group, 1997
Archival Ingest Skill v13
"""

import os
import csv
import sys
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data')


def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("DEMO ANALYSIS: Sun Workgroup Servers (cc57b7)")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    # 1. Study summary
    s = studies[0]
    print(f"\nStudy: {s['title']}")
    print(f"Author: {s['author']}")
    print(f"Date: {s['date']}")
    print(f"Domain: {s['subject_domain']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")

    # 2. Table counts
    print(f"\nTable summary:")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Observations: {len(observations)}")
    print(f"  Codes:        {len(codes)}")

    # 3. Observations by type
    obs_types = Counter(o['observation_type'] for o in observations)
    print(f"\nObservations by type:")
    for otype, count in obs_types.most_common():
        print(f"  {otype}: {count}")

    # 4. Referential integrity check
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
            errors.append(f"  MISSING obs type code: {o['observation_type']}")
        if o['methodology_code'] not in code_ids:
            errors.append(f"  MISSING methodology code: {o['methodology_code']}")

    if errors:
        print("  FAILURES:")
        for e in errors:
            print(e)
    else:
        print("  All referential integrity checks PASSED.")

    # 5. Prediction accuracy
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']

    print(f"\nPrediction analysis:")
    print(f"  Predictions made: {len(predictions)}")
    print(f"  Actual outcomes recorded: {len(outcomes)}")

    if predictions:
        print(f"\n  Prediction vs Outcome pairs:")
        for p in predictions:
            print(f"    Prediction: {p['metric_name']} => {p['metric_value'][:80]}...")
            matching = [o for o in outcomes if p['metric_name'].lower().split()[0] in o['metric_name'].lower()]
            for m in matching:
                print(f"    Outcome:    {m['metric_name']} => {m['metric_value'][:80]}...")

    # 6. Entity status summary
    print(f"\nEntity status summary:")
    status_counts = Counter(e['status'] for e in entities)
    for status, count in status_counts.most_common():
        print(f"  {status}: {count}")

    # 7. Technology lifecycle summary
    print(f"\nTechnology lifecycle (at study time):")
    lc_counts = Counter(t['lifecycle_at_study'] for t in technologies)
    for lc, count in lc_counts.most_common():
        print(f"  {lc}: {count}")

    print(f"\nTechnology lifecycle (current):")
    lc_now = Counter(t['lifecycle_current'] for t in technologies)
    for lc, count in lc_now.most_common():
        print(f"  {lc}: {count}")

    print("\n" + "=" * 60)
    print("Analysis complete.")
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
