#!/usr/bin/env python3
"""
Demo Analysis Script
Study: Microsoft Windows NT 5.0: A Planning Guide
Archive-22 Batch 1 | Archival Ingest Skill v13
"""

import os
import csv
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(rel_path):
    path = os.path.join(BASE, rel_path)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 65)
    print("DEMO ANALYSIS: Microsoft Windows NT 5.0: A Planning Guide")
    print("=" * 65)

    studies = load_csv('data/studies.csv')
    entities = load_csv('data/entities.csv')
    technologies = load_csv('data/technologies.csv')
    observations = load_csv('data/observations.csv')
    codes = load_csv('data/codes.csv')

    # 1. Study summary
    s = studies[0]
    print(f"\n--- Study Summary ---")
    print(f"Title:       {s['title']}")
    print(f"Author:      {s['author']}")
    print(f"Date:        {s['date']}")
    print(f"Domain:      {s['subject_domain']}")
    print(f"Importance:  {s['importance']}")
    print(f"Relevance:   {s['relevance']}")
    print(f"Prescience:  {s['prescience']}")

    # 2. Table counts
    print(f"\n--- Table Counts ---")
    print(f"Entities:      {len(entities)}")
    print(f"Technologies:  {len(technologies)}")
    print(f"Observations:  {len(observations)}")
    print(f"Codes:         {len(codes)}")

    # 3. Observation type breakdown
    print(f"\n--- Observations by Type ---")
    type_counts = {}
    for o in observations:
        t = o['observation_type']
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, c in sorted(type_counts.items()):
        print(f"  {t}: {c}")

    # 4. Framework factors (the 9-dimension planning guide)
    print(f"\n--- NT 5.0 Planning Dimensions ---")
    factors = [o for o in observations if o['observation_type'] == 'framework-factor']
    for f in factors:
        print(f"  {f['metric_name']}")

    # 5. Referential integrity
    print(f"\n--- Referential Integrity ---")
    errors = 0
    entity_ids = {e['entity_id'] for e in entities} | {''}
    tech_ids = {t['tech_id'] for t in technologies} | {''}
    code_ids = {c['code_id'] for c in codes}

    for o in observations:
        if o['entity_id'] not in entity_ids:
            print(f"  [ERROR] Unknown entity_id '{o['entity_id']}' in {o['obs_id']}")
            errors += 1
        if o['tech_id'] not in tech_ids:
            print(f"  [ERROR] Unknown tech_id '{o['tech_id']}' in {o['obs_id']}")
            errors += 1
        if o['observation_type'] not in code_ids:
            print(f"  [ERROR] Unknown observation_type '{o['observation_type']}' in {o['obs_id']}")
            errors += 1
        if o['methodology_code'] not in code_ids:
            print(f"  [ERROR] Unknown methodology_code '{o['methodology_code']}' in {o['obs_id']}")
            errors += 1

    if errors == 0:
        print("  PASS — All referential integrity checks passed.")

    # 6. Prediction accuracy
    print(f"\n--- Prediction Accuracy ---")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [o for o in outcomes if o['confidence'] == 'verified']
    print(f"  Predictions made:        {len(predictions)}")
    print(f"  Actual outcomes on file: {len(outcomes)}")
    print(f"  Verified outcomes:       {len(verified)}")
    print(f"  Prescience rating:       {s['prescience']}")
    print(f"  Rationale: {s['prescience_rationale']}")

    print(f"\n{'=' * 65}")
    print("Analysis complete.")
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
