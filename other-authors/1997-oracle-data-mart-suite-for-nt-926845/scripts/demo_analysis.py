#!/usr/bin/env python3
"""
Demo Analysis Script — Oracle Data Mart Suite for NT (1997)
Archival Ingest Skill v13
"""

import os
import csv
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(filename):
    path = os.path.join(BASE_DIR, 'data', filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("ARCHIVAL DATASET VALIDATION")
    print("Oracle Data Mart Suite for NT (1997)")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    print(f"\n[1] STUDY SUMMARY")
    for s in studies:
        print(f"  Title   : {s['title']}")
        print(f"  Author  : {s['author']}")
        print(f"  Date    : {s['date']}")
        print(f"  Domain  : {s['subject_domain']}")
        print(f"  Importance : {s['importance']} — {s['importance_rationale']}")
        print(f"  Relevance  : {s['relevance']} — {s['relevance_rationale']}")
        print(f"  Prescience : {s['prescience']} — {s['prescience_rationale']}")

    print(f"\n[2] TABLE COUNTS")
    print(f"  Entities      : {len(entities)}")
    print(f"  Technologies  : {len(technologies)}")
    print(f"  Observations  : {len(observations)}")
    print(f"  Codes         : {len(codes)}")

    print(f"\n[3] OBSERVATIONS BY TYPE")
    obs_types = {}
    for o in observations:
        t = o['observation_type']
        obs_types[t] = obs_types.get(t, 0) + 1
    for t, count in sorted(obs_types.items()):
        print(f"  {t:<30} : {count}")

    print(f"\n[4] REFERENTIAL INTEGRITY")
    errors = 0
    entity_ids = {e['entity_id'] for e in entities} | {''}
    tech_ids = {t['tech_id'] for t in technologies} | {''}
    code_ids = {c['code_id'] for c in codes}

    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            print(f"  [FAIL] entity_id not found: {o['entity_id']} in {o['obs_id']}")
            errors += 1
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            print(f"  [FAIL] tech_id not found: {o['tech_id']} in {o['obs_id']}")
            errors += 1
        if o['observation_type'] not in code_ids:
            print(f"  [FAIL] observation_type not in codes: {o['observation_type']} in {o['obs_id']}")
            errors += 1
        if o['methodology_code'] not in code_ids:
            print(f"  [FAIL] methodology_code not in codes: {o['methodology_code']} in {o['obs_id']}")
            errors += 1

    if errors == 0:
        print("  All referential integrity checks PASSED.")

    print(f"\n[5] PREDICTION ACCURACY")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"  Predictions  : {len(predictions)}")
    print(f"  Outcomes     : {len(outcomes)}")
    for p in predictions:
        matching = [o for o in outcomes if o['metric_name'] == p['metric_name'] or
                    o['entity_id'] == p['entity_id']]
        if matching:
            print(f"  Prediction: {p['metric_name']}")
            print(f"    Claimed : {p['metric_value'][:80]}")
            print(f"    Outcome : {matching[0]['metric_value'][:80]}")
            print(f"    Result  : {matching[0]['confidence']}")

    print(f"\n[6] ENTITY STATUS SUMMARY")
    for e in entities:
        print(f"  {e['entity_name']:<40} status={e['status']}")

    print("\n" + "=" * 60)
    print("Validation complete.")
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
