#!/usr/bin/env python3
"""
Demo Analysis Script
Study: Microsoft NT/Windows 2000 Multi-User Computing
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
    print("=" * 60)
    print("DEMO ANALYSIS: Microsoft NT/Windows 2000 Multi-User Computing")
    print("=" * 60)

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
    print(f"Importance:  {s['importance']} — {s['importance_rationale']}")
    print(f"Relevance:   {s['relevance']} — {s['relevance_rationale']}")
    print(f"Prescience:  {s['prescience']} — {s['prescience_rationale']}")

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

    # 4. Referential integrity check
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
    else:
        print(f"  FAIL — {errors} integrity error(s) found.")

    # 5. Prediction accuracy
    print(f"\n--- Prediction Accuracy ---")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"  Predictions made: {len(predictions)}")
    print(f"  Actual outcomes recorded: {len(outcomes)}")
    verified = [o for o in outcomes if o['confidence'] == 'verified']
    if predictions:
        pct = len(verified) / len(predictions) * 100
        print(f"  Verified outcomes: {len(verified)} / {len(predictions)} = {pct:.0f}% prediction coverage")
        print(f"  Prescience rating in studies.csv: {s['prescience']}")

    print(f"\n{'=' * 60}")
    print("Analysis complete.")
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
