#!/usr/bin/env python3
"""
Demo analysis script for:
  SAP R/3 on Wintel Servers: To NT or Not to NT
  Aberdeen Group, March 1997
  Archival Ingest Skill v13
"""

import os
import csv
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(name):
    path = os.path.join(BASE, 'data', f'{name}.csv')
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("SAP R/3 on Wintel Servers — Analysis")
    print("=" * 60)

    studies = load_csv('studies')
    entities = load_csv('entities')
    technologies = load_csv('technologies')
    observations = load_csv('observations')
    codes = load_csv('codes')

    s = studies[0]
    print(f"\nStudy: {s['title']}")
    print(f"Author: {s['author']}, Date: {s['date']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")

    # Benchmark results
    print("\n--- SAP SD Benchmark Results ---")
    benchmarks = [o for o in observations if o['observation_type'] == 'benchmark-result']
    for b in benchmarks:
        print(f"  {b['metric_name']}")
        print(f"    -> {b['metric_value'][:80]}")

    print(f"\nEntities: {len(entities)}")
    acquired = [e for e in entities if e['status'] == 'acquired']
    print(f"  Acquired/dissolved since study: {len(acquired)}")
    for e in acquired:
        print(f"    {e['entity_name']} -> {e['successor']}")

    print(f"\nObservations: {len(observations)}")
    obs_types = {}
    for o in observations:
        obs_types[o['observation_type']] = obs_types.get(o['observation_type'], 0) + 1
    for ot, count in sorted(obs_types.items()):
        print(f"  {ot}: {count}")

    # Referential integrity
    print("\n--- Referential Integrity ---")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}
    errors = []
    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            errors.append(f"Missing entity_id: {o['entity_id']}")
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            errors.append(f"Missing tech_id: {o['tech_id']}")
        if o['observation_type'] not in code_ids:
            errors.append(f"Missing obs type: {o['observation_type']}")
        if o['methodology_code'] and o['methodology_code'] not in code_ids:
            errors.append(f"Missing methodology: {o['methodology_code']}")
    if errors:
        for e in errors:
            print(f"  [ERROR] {e}")
        sys.exit(1)
    else:
        print("  PASS — all references valid")

    # Prediction accuracy
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    actuals = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [a for a in actuals if a['confidence'] == 'verified']
    print(f"\n--- Prediction Accuracy ---")
    print(f"  Predictions made: {len(predictions)}")
    print(f"  Actual outcomes recorded: {len(actuals)}")
    print(f"  Verified: {len(verified)}")
    if predictions:
        acc = len(verified) / len(predictions) * 100
        print(f"  Prediction accuracy: {acc:.0f}%")
        print("  NOTE: NT dominance and SQL Server viability predictions both confirmed")

    print("\nValidation complete.")

if __name__ == '__main__':
    main()
